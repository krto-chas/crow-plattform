from __future__ import annotations

import io
import json
import re
import time
from dataclasses import replace
from datetime import date
from pathlib import Path

import pytest
from crow_ovk_export import (
    ExportSignatureError,
    intyg_pdf,
    protocol_pdf,
    sign_export_path,
    verify_export_signature,
)
from fastapi.testclient import TestClient
from pypdf import PdfReader
from pytest import MonkeyPatch

from crow_ovk import (
    CheckStatus,
    FindingSeverity,
    OvkCheckpoint,
    OvkFinding,
    OvkObject,
    VentilationSystemRef,
)
from crow_ovk_intyg import (
    Behorighet,
    Byggnadsagare,
    Funktionskontrollant,
    OvkIntyg,
    OvkIntygRepository,
    build_intyg,
)
from crow_ovk_pricing import BuildingCategory, InspectionType
from crow_ovk_workflow import (
    AggregatCoverage,
    AggregatStatus,
    BekraftelseRoll,
    InspectionCoverage,
    OvkReviewDecision,
    OvkWorkflowRecord,
    OvkWorkflowRepository,
    ReviewStatus,
    SystemForteckningBekraftelse,
    build_record,
)
from crow_workbench.shell import create_app

_SECRET = "test-signing-secret"


def _record(
    *,
    approved: bool = True,
    review_status: ReviewStatus = ReviewStatus.ACCEPTED,
) -> OvkWorkflowRecord:
    findings: tuple[OvkFinding, ...] = ()
    if not approved:
        findings = (
            OvkFinding(
                finding_id="f1",
                description="Otillräckligt frånluftsflöde i kök",
                severity=FindingSeverity.MAJOR,
                system_id="FTX01",
            ),
        )
    return build_record(
        inspection_id="ovk-001",
        ovk_object=OvkObject(
            object_id="object-1",
            project_id="p1",
            building_id="building-1",
            name="Testobjekt",
            address="Bergvägen 1",
        ),
        systems=(VentilationSystemRef("FTX01", "FTX", "System FTX01"),),
        checkpoints=(
            OvkCheckpoint(
                checkpoint_id="cp1",
                label="Drift och funktion",
                status=CheckStatus.PASS if approved else CheckStatus.FAIL,
                system_id="FTX01",
            ),
        ),
        findings=findings,
        review=(
            OvkReviewDecision(
                observation_id="o1",
                source_text="B1 FTX01 34 l/s 40 l/s",
                evidence_ref="doc#page=1",
                reason="unlabelled_airflow_value",
                status=review_status,
                reviewer="tester",
            ),
        ),
        coverage=InspectionCoverage(
            inspection_id="ovk-001",
            aggregat=(
                AggregatCoverage(
                    aggregat_id="agg-1", label="FTX01", status=AggregatStatus.BESIKTIGAD
                ),
            ),
            system_list_confirmation=SystemForteckningBekraftelse(
                confirmed_by="Test Besiktningsman", role=BekraftelseRoll.BESIKTNINGSMAN
            ),
        ),
    )


def _intyg() -> OvkIntyg:
    return build_intyg(
        intyg_id="intyg-001",
        record=_record(),
        fastighetsbeteckning="Berghällen 1:2",
        byggnadsagare=Byggnadsagare(name="Brf Berghällen"),
        funktionskontrollant=Funktionskontrollant(
            name="Stina Kontrollant",
            behorighet=Behorighet.K,
            certification_body="RISE",
            certificate_number="K-12345",
        ),
        inspection_type=InspectionType.ATERKOMMANDE,
        inspection_date=date(2026, 8, 1),
        building_category=BuildingCategory.FLERBOSTADSHUS,
    )


def _pdf_text(content: bytes) -> str:
    reader = PdfReader(io.BytesIO(content))
    text = "\n".join(page.extract_text() or "" for page in reader.pages)
    # Radbrytning och mellanrum beror på fontmetriken; normalisera så att
    # fraskontrollerna inte gör det.
    return re.sub(r"\s+", " ", text)


def test_sign_and_verify_roundtrip() -> None:
    path = "/api/ovk/export/p1/intyg/intyg-001.pdf"
    expires = 2_000_000_000
    signature = sign_export_path(_SECRET, path, expires)
    verify_export_signature(_SECRET, path, expires, signature, now_epoch=expires - 10)


def test_verify_rejects_tampered_path_signature_and_expiry() -> None:
    path = "/api/ovk/export/p1/intyg/intyg-001.pdf"
    expires = 2_000_000_000
    signature = sign_export_path(_SECRET, path, expires)
    with pytest.raises(ExportSignatureError, match="invalid"):
        verify_export_signature(
            _SECRET,
            "/api/ovk/export/p1/intyg/intyg-002.pdf",
            expires,
            signature,
            now_epoch=expires - 10,
        )
    with pytest.raises(ExportSignatureError, match="invalid"):
        verify_export_signature(
            _SECRET, path, expires, signature[:-1] + "0", now_epoch=expires - 10
        )
    with pytest.raises(ExportSignatureError, match="expired"):
        verify_export_signature(_SECRET, path, expires, signature, now_epoch=expires + 1)
    with pytest.raises(ExportSignatureError, match="invalid"):
        verify_export_signature("annan-nyckel", path, expires, signature, now_epoch=expires - 10)


def test_protocol_pdf_contains_core_content() -> None:
    content = protocol_pdf(_record(approved=False))
    assert content.startswith(b"%PDF")
    text = _pdf_text(content)
    assert "OVK-PROTOKOLL" in text
    assert "Testobjekt" in text
    assert "Drift och funktion" in text
    assert "Otillräckligt frånluftsflöde i kök" in text
    assert "EJ GODKÄND" in text


def test_protocol_pdf_lists_findings_by_position_and_outcome() -> None:
    record = _record(approved=False)
    findings = (
        OvkFinding("r1", "[3.7] För lågt frånluftsflöde – Badrum: 54-1101", FindingSeverity.MAJOR),
        OvkFinding(
            "r2", "[2.7] Smutsigt frånluftsdon – Kök: 54-1101, 54-1102", FindingSeverity.MINOR
        ),
        OvkFinding("r3", "[9.9] Okänd position", FindingSeverity.MINOR),
        OvkFinding("r4", "Friskluftsventil stängd", FindingSeverity.INFO, action_required=False),
    )
    inspection = replace(record.inspection, findings=findings)
    text = _pdf_text(protocol_pdf(replace(record, inspection=inspection)))
    remarks, _, notes = text.partition("Upplysningar")
    assert "3.7 Luftflöden För lågt frånluftsflöde – Badrum: 54-1101 2" in remarks
    assert "2.7 Don Smutsigt frånluftsdon – Kök: 54-1101, 54-1102 1" in remarks
    assert "9.9 Okänd position 1" in remarks
    assert "– Friskluftsventil stängd –" in notes
    # Positionen står i egen kolumn, inte kvar som hakparentes i texten.
    assert "[3.7]" not in text
    assert "Utfall: 2 = väsentlig brist" in text
    assert "Allvar" not in text


def test_protocol_pdf_without_findings_has_no_outcome_legend() -> None:
    text = _pdf_text(protocol_pdf(_record()))
    assert "Inga anmärkningar." in text
    assert "Upplysningar" not in text
    assert "Utfall: 2" not in text


def test_intyg_pdf_contains_core_content_and_basis() -> None:
    content = intyg_pdf(_intyg())
    assert content.startswith(b"%PDF")
    text = _pdf_text(content)
    assert "OVK-INTYG" in text
    assert "Berghällen 1:2" in text
    assert "Stina Kontrollant" in text
    assert "GODKÄND" in text
    assert "2029-08-01" in text
    assert "BFS 2011:16" in text


def _write_entitlements(root: Path) -> None:
    target = root / "config" / "customers" / "acme"
    target.mkdir(parents=True, exist_ok=True)
    (target / "entitlements.json").write_text(
        json.dumps(
            {
                "customer_id": "acme",
                "modules": [{"id": "ovk", "active": True}],
            }
        ),
        encoding="utf-8",
    )


def _client(tmp_path: Path, monkeypatch: MonkeyPatch, *, with_key: bool = True) -> TestClient:
    monkeypatch.setenv("CROW_MODE", "local")
    monkeypatch.setenv("CROW_CUSTOMER_ID", "acme")
    if with_key:
        monkeypatch.setenv("CROW_EXPORT_SIGNING_KEY", _SECRET)
    else:
        monkeypatch.delenv("CROW_EXPORT_SIGNING_KEY", raising=False)
    _write_entitlements(tmp_path)
    return TestClient(create_app(tmp_path))


def test_surface_sign_then_download_both_kinds(tmp_path: Path, monkeypatch: MonkeyPatch) -> None:
    OvkWorkflowRepository(tmp_path).save(_record())
    OvkIntygRepository(tmp_path).save(_intyg())
    client = _client(tmp_path, monkeypatch)

    for kind, document_id, marker in (
        ("protokoll", "ovk-001", "OVK-PROTOKOLL"),
        ("intyg", "intyg-001", "OVK-INTYG"),
    ):
        signed = client.post(f"/api/ovk/projects/p1/export/{kind}/{document_id}/sign")
        assert signed.status_code == 200, signed.text
        payload = signed.json()
        assert payload["algorithm"] == "hmac-sha256"
        download = client.get(payload["url"])
        assert download.status_code == 200
        assert download.headers["content-type"] == "application/pdf"
        assert download.content.startswith(b"%PDF")
        assert marker in _pdf_text(download.content)


def test_surface_rejects_unsigned_tampered_and_expired_links(
    tmp_path: Path, monkeypatch: MonkeyPatch
) -> None:
    OvkIntygRepository(tmp_path).save(_intyg())
    client = _client(tmp_path, monkeypatch)

    signed = client.post("/api/ovk/projects/p1/export/intyg/intyg-001/sign")
    url = signed.json()["url"]

    tampered = client.get(url.replace("intyg-001", "intyg-999"))
    assert tampered.status_code == 403

    bad_sig = client.get(url[:-4] + "0000")
    assert bad_sig.status_code == 403
    assert bad_sig.json()["detail"]["code"] == "OVK_EXPORT_SIGNATURE_REJECTED"

    expired_epoch = int(time.time()) - 100
    expired_sig = sign_export_path(_SECRET, "/api/ovk/export/p1/intyg/intyg-001.pdf", expired_epoch)
    expired = client.get(
        f"/api/ovk/export/p1/intyg/intyg-001.pdf?expires={expired_epoch}&sig={expired_sig}"
    )
    assert expired.status_code == 403
    assert "expired" in expired.json()["detail"]["message"]


def test_surface_requires_signing_key(tmp_path: Path, monkeypatch: MonkeyPatch) -> None:
    OvkIntygRepository(tmp_path).save(_intyg())
    client = _client(tmp_path, monkeypatch, with_key=False)
    response = client.post("/api/ovk/projects/p1/export/intyg/intyg-001/sign")
    assert response.status_code == 503
    assert response.json()["detail"]["code"] == "OVK_EXPORT_SIGNING_KEY_MISSING"


def test_surface_blocks_protocol_export_when_not_ready(
    tmp_path: Path, monkeypatch: MonkeyPatch
) -> None:
    OvkWorkflowRepository(tmp_path).save(_record(review_status=ReviewStatus.PENDING))
    client = _client(tmp_path, monkeypatch)
    response = client.post("/api/ovk/projects/p1/export/protokoll/ovk-001/sign")
    assert response.status_code == 409
    assert response.json()["detail"]["code"] == "OVK_PROTOCOL_NOT_READY"


def test_surface_validates_kind_ttl_and_missing_document(
    tmp_path: Path, monkeypatch: MonkeyPatch
) -> None:
    OvkIntygRepository(tmp_path).save(_intyg())
    client = _client(tmp_path, monkeypatch)

    unknown_kind = client.post("/api/ovk/projects/p1/export/ritning/intyg-001/sign")
    assert unknown_kind.status_code == 422

    bad_ttl = client.post(
        "/api/ovk/projects/p1/export/intyg/intyg-001/sign",
        json={"ttl_seconds": 999999},
    )
    assert bad_ttl.status_code == 422

    missing = client.post("/api/ovk/projects/p1/export/intyg/saknas/sign")
    assert missing.status_code == 404
    assert missing.json()["detail"]["code"] == "OVK_EXPORT_DOCUMENT_NOT_FOUND"


def test_flow_pdf_renders_incomplete_projection() -> None:
    summary = {
        "system_id": "FTX01",
        "direction": "franluftsdon",
        "unit_of_measure": "l/s",
        "designed_sum": "20",
        "measured_sum": "8.5",
        "measured_count": 1,
        "point_count": 2,
        "comparison_complete": False,
        "deviation_percent": None,
    }
    group = {
        **summary,
        "unit_number": "1201",
        "points": [
            {
                "room_name": "Kök",
                "room_id": "room-1",
                "point_label": "FD1",
                "status": "measured",
                "designed_value": "10",
                "measured_value": "8.5",
                "deviation": "-1.5",
                "reason": None,
                "finding_id": "f1",
            },
            {
                "room_name": "Bad",
                "room_id": "room-2",
                "point_label": "FD2",
                "status": "not_measurable",
                "designed_value": "10",
                "measured_value": None,
                "deviation": None,
                "reason": "Blockerat don",
                "finding_id": None,
            },
        ],
    }
    flow = {"system_totals": [summary], "groups": [group]}
    text = _pdf_text(protocol_pdf(_record(), flow_protocol=flow))
    for marker in (
        "Flödesprotokoll",
        "Ofullständig",
        "8,5 l/s",
        "Mätpunkter · FTX01 · Frånluft",
        "Proj. l/s",
        "1201 Kök FD1 10 8,5 -1,5 Se anmärkning",
        "1201 Bad FD2 10 – – Ej mätbar · Blockerat don",
        "Summa 1201 20 8,5 – 1/2 don · Ofullständig",
    ):
        assert marker in text
    # Fältappens interna anmärknings-id skrivs inte ut i protokollet.
    assert "f1" not in text


def test_flow_pdf_orders_units_port_by_port() -> None:
    def group(number: str) -> dict[str, object]:
        return {
            "system_id": "FF1",
            "direction": "franluftsdon",
            "unit_of_measure": "l/s",
            "unit_number": number,
            "designed_sum": "10",
            "measured_sum": "10",
            "measured_count": 1,
            "point_count": 1,
            "comparison_complete": True,
            "deviation_percent": "0",
            "points": [
                {
                    "room_name": "Kök",
                    "room_id": "r",
                    "point_label": "FD1",
                    "status": "measured",
                    "designed_value": "10",
                    "measured_value": "10",
                    "deviation": "0",
                    "reason": None,
                    "finding_id": None,
                }
            ],
        }

    numbers = ("10-1001", "9-1101", "9-1001")
    flow = {
        "system_totals": [{key: value for key, value in group("x").items() if key != "points"}],
        "groups": [group(number) for number in numbers],
    }
    text = _pdf_text(protocol_pdf(_record(), flow_protocol=flow))
    positions = [text.index(f"Summa {number}") for number in ("9-1001", "9-1101", "10-1001")]
    assert positions == sorted(positions)
    assert "Summa 9-1001 10 10 0 % 1/1 don" in text


def test_protocol_export_rejects_missing_field_source(
    tmp_path: Path, monkeypatch: MonkeyPatch
) -> None:
    OvkWorkflowRepository(tmp_path).save(_record())
    client = _client(tmp_path, monkeypatch)
    sign_url = "/api/ovk/projects/p1/export/protokoll/ovk-001/sign"
    signed = client.post(sign_url)
    assert signed.status_code == 200
    root = tmp_path / "projects" / "p1" / "ovk-field" / "ovk-001"
    root.mkdir(parents=True)
    (root / "snapshot.json").write_text("{}", encoding="utf-8")
    for response in (client.post(sign_url), client.get(signed.json()["url"])):
        assert response.status_code == 409
        assert response.json()["detail"]["code"] == "OVK_PROTOCOL_SOURCE_STALE"
