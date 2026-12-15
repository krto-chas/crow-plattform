"""Protokollhuvudets uppgifter (mallens A-del, B1-datum och signeringsblock).

Renderingen känner inte till registren. Den som anropar ``protocol_pdf``
hämtar fastighet, byggnad och besiktningsman och lämnar dem här. Allt är
STATED i registren eller i ett utfärdat intyg; tomma uppgifter skrivs ut som
streck och fylls aldrig i med antaganden.
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import date


@dataclass(frozen=True, slots=True)
class ProtocolInspector:
    """Besiktningsmannen som skriver under protokollet."""

    name: str
    behorighet: str
    certification_body: str
    certificate_number: str
    certificate_valid_to: date | None = None
    phone: str = ""
    email: str = ""
    company: str = ""
    address: str = ""


@dataclass(frozen=True, slots=True)
class ProtocolHeader:
    fastighetsbeteckning: str
    referensnr: str = ""
    building_name: str = ""
    building_number: str = ""
    building_address: str = ""
    activity: str = ""
    bra_m2: str = ""
    apartments: int | None = None
    premises: int | None = None
    owner_name: str = ""
    owner_address: str = ""
    billing_address: str = ""
    manager_name: str = ""
    manager_phone: str = ""
    manager_email: str = ""
    inspection_type: str = ""
    planned_date: date | None = None
    # Besiktningsdatum ur utfärdat intyg, annars dagen fältarbetet klarmarkerades.
    inspection_date: date | None = None
    previous_inspection_date: date | None = None
    # Nästa besiktning finns först när intyget är utfärdat; fristen härleds där.
    next_inspection_date: date | None = None
    inspector: ProtocolInspector | None = None
