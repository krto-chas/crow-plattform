"""Protokollhuvudet hämtat ur registren.

Fastighet, byggnad och besiktningsman läses ur sina register, datum ur
utfärdat intyg och fältarbetets klarmarkering. Inget härleds här: saknas en
uppgift blir den tom och skrivs som streck i protokollet. Saknas själva
fastigheten (äldre poster utan register) lämnas inget huvud alls, och
protokollet renderas som förut.
"""

from __future__ import annotations

import json
from datetime import date, datetime
from pathlib import Path

from crow_ovk_export import ProtocolHeader, ProtocolInspector
from crow_ovk_fastighet import Adress, BesiktningsmanRepository, FastighetRepository

from crow_ovk_intyg import OvkIntyg, OvkIntygRepository
from crow_ovk_workflow import OvkWorkflowRecord


def _adress(adress: Adress) -> str:
    postort = " ".join(part.strip() for part in (adress.postnr, adress.ort) if part.strip())
    return ", ".join(part for part in (adress.gata.strip(), postort) if part)


def _issued_intyg(data_root: Path, project_id: str, inspection_id: str) -> OvkIntyg | None:
    """Senast utfärdade intyg för besiktningen, eller None."""
    try:
        issued = [
            item
            for item in OvkIntygRepository(data_root).list(project_id)
            if item.inspection_id == inspection_id
        ]
    except (OSError, ValueError, KeyError, TypeError):
        return None
    return max(issued, key=lambda item: (item.issued_date, item.intyg_id), default=None)


def _field_work_completed(data_root: Path, project_id: str, inspection_id: str) -> date | None:
    """Dagen fältarbetet klarmarkerades, som den står i fältunderlaget."""
    path = data_root / "projects" / project_id / "ovk-field" / inspection_id / "snapshot.json"
    try:
        payload = json.loads(path.read_bytes())
        return datetime.fromisoformat(payload["field_work_completed_at"]).date()
    except (OSError, ValueError, KeyError, TypeError):
        return None


def protocol_header(
    data_root: Path, project_id: str, record: OvkWorkflowRecord
) -> ProtocolHeader | None:
    inspection = record.inspection
    obj = inspection.ovk_object
    try:
        fastighet = FastighetRepository(data_root).load(project_id, obj.object_id)
    except (OSError, ValueError, KeyError, TypeError):
        return None
    if fastighet.project_id != project_id or fastighet.fastighet_id != obj.object_id:
        return None
    byggnad = next(
        (item for item in fastighet.byggnader if item.byggnad_id == obj.building_id), None
    )

    planning = record.planning
    inspector: ProtocolInspector | None = None
    previous_date: date | None = None
    if planning is not None:
        try:
            person = BesiktningsmanRepository(data_root).load(planning.inspector_id)
        except (OSError, ValueError, KeyError, TypeError):
            person = None
        if person is not None:
            inspector = ProtocolInspector(
                name=person.namn,
                behorighet=person.behorighet.value,
                certification_body=person.certifieringsorgan,
                certificate_number=person.certnummer,
                certificate_valid_to=person.giltig_till,
                phone=person.telefon,
                email=person.epost,
                company=person.foretag,
                address=_adress(person.adress),
            )
        if planning.previous_inspection_id is not None:
            previous = _issued_intyg(data_root, project_id, planning.previous_inspection_id)
            previous_date = previous.inspection_date if previous is not None else None

    intyg = _issued_intyg(data_root, project_id, inspection.inspection_id)
    return ProtocolHeader(
        fastighetsbeteckning=fastighet.fastighetsbeteckning,
        referensnr=fastighet.referensnr,
        building_name=byggnad.internt_namn if byggnad is not None else "",
        building_number=byggnad.internt_nr if byggnad is not None else "",
        building_address=_adress(fastighet.byggnadens_adress),
        activity=byggnad.verksamhet if byggnad is not None else "",
        bra_m2=str(byggnad.bra_m2) if byggnad is not None and byggnad.bra_m2 is not None else "",
        apartments=byggnad.antal_lagenheter if byggnad is not None else None,
        premises=byggnad.antal_lokaler if byggnad is not None else None,
        owner_name=fastighet.byggnadsagare_namn,
        owner_address=_adress(fastighet.byggnadsagare_adress),
        billing_address=_adress(fastighet.faktureringsadress),
        manager_name=fastighet.forvaltare.namn,
        manager_phone=fastighet.forvaltare.telefon,
        manager_email=fastighet.forvaltare.epost,
        inspection_type=planning.inspection_type if planning is not None else "",
        planned_date=planning.planned_date if planning is not None else None,
        inspection_date=(
            intyg.inspection_date
            if intyg is not None
            else _field_work_completed(data_root, project_id, inspection.inspection_id)
        ),
        previous_inspection_date=previous_date,
        next_inspection_date=intyg.next_inspection.due_date if intyg is not None else None,
        inspector=inspector,
    )
