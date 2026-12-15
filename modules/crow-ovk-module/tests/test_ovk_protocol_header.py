from __future__ import annotations

import json
from dataclasses import replace
from datetime import date
from decimal import Decimal
from pathlib import Path

from crow_ovk_export import ProtocolHeader, ProtocolInspector, protocol_pdf
from crow_ovk_fastighet import (
    Adress,
    Behorighet,
    Besiktningsman,
    BesiktningsmanRepository,
    Byggnad,
    Fastighet,
    FastighetRepository,
    Forvaltare,
)
from pytest import MonkeyPatch
from test_ovk_export import _client, _pdf_text, _record

from crow_ovk_module.ovk_protocol_header import protocol_header
from crow_ovk_workflow import OvkWorkflowRecord, OvkWorkflowRepository
from crow_ovk_workflow.models import InspectionPlanning


def _planned() -> OvkWorkflowRecord:
    return replace(
        _record(), planning=InspectionPlanning("inspector-1", date(2026, 12, 9), "aterkommande")
    )


def _register(root: Path) -> None:
    FastighetRepository(root).save(
        Fastighet(
            fastighet_id="object-1",
            project_id="p1",
            fastighetsbeteckning="Register 1:2",
            referensnr="R-17",
            byggnadens_adress=Adress("Registervägen 1", "123 45", "Vaxholm"),
            byggnadsagare_namn="Registrerad ägare",
            byggnadsagare_adress=Adress("Ägarvägen 2", "111 11", "Stockholm"),
            forvaltare=Forvaltare("Förvaltaren AB", "08-123", "forvaltare@example.se"),
            byggnader=(
                Byggnad(
                    "building-1",
                    "Hus A",
                    internt_nr="7",
                    verksamhet="Bostäder",
                    bra_m2=Decimal("1840.5"),
                    antal_lagenheter=24,
                ),
            ),
        )
    )
    BesiktningsmanRepository(root).save(
        Besiktningsman(
            "inspector-1",
            "Registrerad kontrollant",
            Behorighet.K,
            "RISE",
            "K-123",
            date(2028, 5, 31),
            telefon="070-1",
            foretag="Kontroll AB",
        )
    )


def test_header_is_read_from_registers(tmp_path: Path) -> None:
    _register(tmp_path)
    header = protocol_header(tmp_path, "p1", _planned())
    assert header is not None
    assert header.fastighetsbeteckning == "Register 1:2"
    assert header.building_name == "Hus A"
    assert header.building_address == "Registervägen 1, 123 45 Vaxholm"
    assert header.bra_m2 == "1840.5"
    assert header.apartments == 24
    assert header.premises is None
    assert header.owner_address == "Ägarvägen 2, 111 11 Stockholm"
    assert header.billing_address == ""
    assert header.inspection_type == "aterkommande"
    assert header.planned_date == date(2026, 12, 9)
    assert header.inspector is not None
    assert header.inspector.certificate_number == "K-123"
    # Utan intyg och utan klarmarkering finns inget besiktningsdatum att skriva.
    assert header.inspection_date is None
    assert header.next_inspection_date is None


def test_inspection_date_comes_from_completed_field_work(tmp_path: Path) -> None:
    _register(tmp_path)
    root = tmp_path / "projects" / "p1" / "ovk-field" / "ovk-001"
    root.mkdir(parents=True)
    (root / "snapshot.json").write_text(
        json.dumps({"field_work_completed_at": "2026-12-10T14:03:00+01:00"}), encoding="utf-8"
    )
    header = protocol_header(tmp_path, "p1", _planned())
    assert header is not None
    assert header.inspection_date == date(2026, 12, 10)


def test_header_is_omitted_without_registered_property(tmp_path: Path) -> None:
    assert protocol_header(tmp_path, "p1", _planned()) is None


def test_missing_inspector_leaves_the_rest_of_the_header(tmp_path: Path) -> None:
    _register(tmp_path)
    record = replace(
        _record(), planning=InspectionPlanning("saknas", date(2026, 12, 9), "forstagang")
    )
    header = protocol_header(tmp_path, "p1", record)
    assert header is not None
    assert header.inspector is None
    assert header.owner_name == "Registrerad ägare"


def test_protocol_pdf_writes_header_and_signing_block() -> None:
    header = ProtocolHeader(
        fastighetsbeteckning="Register 1:2",
        building_name="Hus A",
        bra_m2="1840.5",
        owner_name="Registrerad ägare",
        inspection_type="aterkommande",
        inspection_date=date(2026, 12, 10),
        inspector=ProtocolInspector(
            "Registrerad kontrollant", "K", "RISE", "K-123", date(2028, 5, 31)
        ),
    )
    text = _pdf_text(protocol_pdf(_record(), header=header))
    for marker in (
        "Register 1:2",
        "1840,5 m²",
        "Registrerad ägare",
        "Återkommande besiktning",
        "2026-12-10",
        "Anges i intyget",
        "Besiktningsman och underskrift",
        "K-123",
        "2028-05-31",
        "Samtliga system ingår",
        "Underskrift, Registrerad kontrollant",
    ):
        assert marker in text
    # Det interna projekt-id:t hör inte hemma i ett protokoll med registrerat huvud.
    assert "Projekt" not in text


def test_protocol_pdf_without_header_keeps_the_plain_head() -> None:
    text = _pdf_text(protocol_pdf(_record()))
    assert "Testobjekt" in text
    assert "Besiktningsman och underskrift" not in text


def test_downloaded_protocol_carries_the_registered_header(
    tmp_path: Path, monkeypatch: MonkeyPatch
) -> None:
    _register(tmp_path)
    OvkWorkflowRepository(tmp_path).save(_planned())
    client = _client(tmp_path, monkeypatch)
    signed = client.post("/api/ovk/projects/p1/export/protokoll/ovk-001/sign")
    assert signed.status_code == 200, signed.text
    response = client.get(signed.json()["url"])
    assert response.status_code == 200
    text = _pdf_text(response.content)
    assert "Register 1:2" in text
    assert "Registrerad kontrollant" in text
