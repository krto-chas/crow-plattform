"""PDF-rendering av OVK-protokoll och OVK-intyg (fpdf2 med inbäddad Unicode-font).

DejaVu Sans följer med paketet så att tecken utanför latin-1 — tankstreck,
bockar och namn som "Łukasz" från mobiltangentbord — inte kraschar exporten.
Skarpa intyg bär verifieringskod och QR-kod; utkast bär vattenstämpel på
varje sida och saknar verifieringsuppgifter.
"""

from __future__ import annotations

import re
from collections.abc import Sequence
from datetime import date
from importlib.resources import as_file, files
from typing import Any, Literal

import segno
from fpdf import FPDF
from fpdf.fonts import FontFace

from crow_ovk import CheckStatus, FindingSeverity, InspectionConclusion, OvkFinding
from crow_ovk_field.positions import position_by_id
from crow_ovk_intyg import IntygResult, OvkIntyg
from crow_ovk_workflow import AggregatStatus, FastighetsnivaStatus, OvkWorkflowRecord
from crow_ovk_workflow.field_bridge import unit_sort_key

from .header import ProtocolHeader, ProtocolInspector

_FONT_FAMILY = "CrowSans"
_FONT_FILES: dict[Literal["", "B", "I"], str] = {
    "": "DejaVuSans.ttf",
    "B": "DejaVuSans-Bold.ttf",
    "I": "DejaVuSans-Oblique.ttf",
}
_DRAFT_WATERMARK = "UTKAST – EJ GILTIGT INTYG"

_CHECK_LABELS = {
    CheckStatus.PASS: "Godkänd",
    CheckStatus.FAIL: "Underkänd",
    CheckStatus.NOT_CHECKED: "Ej kontrollerad",
    CheckStatus.NOT_APPLICABLE: "Ej tillämplig",
}

_CONCLUSION_LABELS = {
    InspectionConclusion.APPROVED: "GODKÄND",
    InspectionConclusion.DEFICIENCIES: "EJ GODKÄND - BRISTER",
    InspectionConclusion.PENDING: "EJ AVSLUTAD",
}

_AGGREGAT_LABELS = {
    AggregatStatus.BESIKTIGAD: "Besiktigad",
    AggregatStatus.EJ_BESIKTIGAD: "EJ BESIKTIGAD",
    AggregatStatus.EJ_TILLAMPLIG: "Ej tillämplig",
}

_FASTIGHETSNIVA_LABELS = {
    FastighetsnivaStatus.SAMTLIGA_BESIKTADE: "Samtliga system i fastigheten besiktigade",
    FastighetsnivaStatus.DELVIS_BESIKTADE: "DELVIS BESIKTIGADE - delbesiktning",
    FastighetsnivaStatus.SYSTEMFORTECKNING_EJ_BEKRAFTAD: ("Systemförteckningen ej bekräftad"),
}

_RESULT_LABELS = {
    IntygResult.GODKAND: "GODKÄND",
    IntygResult.EJ_GODKAND: "EJ GODKÄND",
}

_TYPE_LABELS = {
    "forstagang": "Förstagångsbesiktning",
    "aterkommande": "Återkommande besiktning",
}

# Mallens fråga "Samtliga ventilationssystem för byggnaden ingår i besiktning".
_SAMTLIGA_SYSTEM_LABELS = {
    FastighetsnivaStatus.SAMTLIGA_BESIKTADE: "Ja",
    FastighetsnivaStatus.DELVIS_BESIKTADE: "Nej",
    FastighetsnivaStatus.SYSTEMFORTECKNING_EJ_BEKRAFTAD: "Ej bekräftat",
}

# Mallens utfallskolumn (B3/D): "–" upplysning, 1 bör åtgärdas, 2 väsentlig brist.
_UTFALL_LABELS = {
    FindingSeverity.INFO: "–",
    FindingSeverity.MINOR: "1",
    FindingSeverity.MAJOR: "2",
}
_UTFALL_LEGEND = (
    "Utfall: 2 = väsentlig brist, ej godkänt · 1 = godkänt men bör åtgärdas snarast · "
    "– = upplysning."
)
# Protokollbryggan skriver positionen först i texten: "[2.7] Smutsigt don ...".
_POSITION_PREFIX = re.compile(r"^\[(\d{1,2}\.\d{1,2})\]\s+", re.ASCII)

_EMPTY = "–"
_HEAD_STYLE = FontFace(emphasis="BOLD", fill_color=(238, 242, 245))
_LABEL_STYLE = FontFace(emphasis="BOLD", fill_color=(244, 246, 248))


class _CrowPdf(FPDF):
    def __init__(self, footer_text: str, *, draft: bool = False) -> None:
        super().__init__(format="A4")
        self._footer_text = footer_text
        self._draft = draft
        self.set_auto_page_break(auto=True, margin=18)
        font_root = files("crow_ovk_export") / "fonts"
        for style, filename in _FONT_FILES.items():
            with as_file(font_root / filename) as path:
                self.add_font(_FONT_FAMILY, style=style, fname=str(path))

    def footer(self) -> None:
        if self._draft:
            self._draw_draft_watermark()
        self.set_y(-14)
        self.set_font(_FONT_FAMILY, size=8)
        self.set_text_color(96, 106, 116)
        self.cell(0, 6, self._footer_text, align="C")

    def _draw_draft_watermark(self) -> None:
        self.set_font(_FONT_FAMILY, style="B", size=30)
        self.set_text_color(205, 92, 92)
        width = self.get_string_width(_DRAFT_WATERMARK)
        with self.rotation(38, self.w / 2, self.h / 2):
            self.text((self.w - width) / 2, self.h / 2, _DRAFT_WATERMARK)
        self.set_text_color(24, 33, 43)


def _title(pdf: FPDF, text: str) -> None:
    pdf.set_font(_FONT_FAMILY, style="B", size=20)
    pdf.set_text_color(24, 33, 43)
    pdf.cell(0, 12, text, new_x="LMARGIN", new_y="NEXT")
    pdf.ln(2)


def _heading(pdf: FPDF, text: str) -> None:
    pdf.ln(3)
    pdf.set_font(_FONT_FAMILY, style="B", size=12)
    pdf.set_text_color(24, 33, 43)
    pdf.cell(0, 8, text, new_x="LMARGIN", new_y="NEXT")


def _section(pdf: FPDF, text: str) -> None:
    """Rubrik som inte lämnas ensam sist på sidan."""
    if pdf.get_y() + 32 > pdf.h - 18:
        pdf.add_page()
    _heading(pdf, text)


def _kv(pdf: FPDF, key: str, value: str) -> None:
    pdf.set_font(_FONT_FAMILY, style="B", size=10)
    pdf.cell(58, 7, key, border=1)
    pdf.set_font(_FONT_FAMILY, size=10)
    pdf.multi_cell(0, 7, value, border=1, new_x="LMARGIN", new_y="NEXT")


def _text(value: str | int | date | None) -> str:
    """Skriv en uppgift, eller ett streck när den saknas."""
    if value is None:
        return _EMPTY
    if isinstance(value, date):
        return value.isoformat()
    return str(value).strip() or _EMPTY


def _grid(pdf: FPDF, rows: Sequence[tuple[str, str, str, str]]) -> None:
    """Uppgifter i två spalter: rubrik, värde, rubrik, värde. Långa värden radbryts."""
    pdf.set_font(_FONT_FAMILY, size=9)
    # Celler utan egen stil fylls med aktuell fyllnadsfärg; nollställ den så att
    # resultatbannerns färg inte följer med in i tabellen.
    pdf.set_fill_color(255, 255, 255)
    with pdf.table(
        col_widths=(42, 53, 42, 53),
        first_row_as_headings=False,
        line_height=5,
        text_align="LEFT",
        v_align="TOP",
        padding=1,
    ) as table:
        for left_label, left_value, right_label, right_value in rows:
            row = table.row()
            row.cell(left_label, style=_LABEL_STYLE)
            row.cell(left_value)
            row.cell(right_label, style=_LABEL_STYLE)
            row.cell(right_value)


def _table(
    pdf: FPDF,
    columns: Sequence[tuple[str, int]],
    rows: Sequence[Sequence[str]],
    *,
    centered: Sequence[int] = (),
) -> None:
    """Tabell med radbrytning i cellerna och rubrikraden upprepad vid sidbyte."""
    pdf.set_font(_FONT_FAMILY, size=9)
    pdf.set_fill_color(255, 255, 255)
    with pdf.table(
        col_widths=tuple(width for _, width in columns),
        headings_style=_HEAD_STYLE,
        line_height=5,
        text_align="LEFT",
        v_align="TOP",
        padding=1,
    ) as table:
        head = table.row()
        for index, (label, _) in enumerate(columns):
            head.cell(label, align="C" if index in centered else None)
        for cells in rows:
            row = table.row()
            for index, text in enumerate(cells):
                row.cell(text, align="C" if index in centered else None)


def _finding_row(finding: OvkFinding) -> tuple[str, str, str]:
    """Position, text och utfall för en anmärkning enligt mallens B3/D."""
    match = _POSITION_PREFIX.match(finding.description)
    if match is None:
        return (_EMPTY, finding.description, _UTFALL_LABELS[finding.severity])
    position_id = match.group(1)
    try:
        position = f"{position_id} {position_by_id(position_id).label}"
    except KeyError:
        position = position_id
    return (position, finding.description[match.end() :], _UTFALL_LABELS[finding.severity])


def _findings_section(pdf: FPDF, findings: Sequence[OvkFinding]) -> None:
    columns = (("Pos", 40), ("Anmärkning", 132), ("Utfall", 18))
    remarks = [item for item in findings if item.severity is not FindingSeverity.INFO]
    notes = [item for item in findings if item.severity is FindingSeverity.INFO]
    _section(pdf, "Anmärkningar")
    if remarks:
        _table(pdf, columns, [_finding_row(item) for item in remarks], centered=(2,))
    else:
        pdf.set_font(_FONT_FAMILY, size=10)
        pdf.cell(0, 7, "Inga anmärkningar.", new_x="LMARGIN", new_y="NEXT")
    if notes:
        _section(pdf, "Upplysningar")
        _table(pdf, columns, [_finding_row(item) for item in notes], centered=(2,))
    if findings:
        pdf.ln(1)
        pdf.set_font(_FONT_FAMILY, style="I", size=8)
        pdf.set_text_color(82, 97, 111)
        pdf.multi_cell(0, 4, _UTFALL_LEGEND, new_x="LMARGIN", new_y="NEXT")
        pdf.set_text_color(24, 33, 43)


def _protocol_head(pdf: FPDF, header: ProtocolHeader, inspection_id: str) -> None:
    building = header.building_name.strip()
    if building and header.building_number.strip():
        building = f"{building} ({header.building_number.strip()})"
    _section(pdf, "Fastighet och byggnad")
    _grid(
        pdf,
        (
            (
                "Fastighetsbeteckning",
                _text(header.fastighetsbeteckning),
                "Referensnr",
                _text(header.referensnr),
            ),
            ("Byggnad", _text(building), "Verksamhet", _text(header.activity)),
            (
                "Byggnadens adress",
                _text(header.building_address),
                "BRA",
                f"{header.bra_m2.replace('.', ',')} m²" if header.bra_m2.strip() else _EMPTY,
            ),
            (
                "Antal lägenheter",
                _text(header.apartments),
                "Antal lokaler",
                _text(header.premises),
            ),
        ),
    )
    _section(pdf, "Byggnadsägare och förvaltare")
    _grid(
        pdf,
        (
            ("Byggnadsägare", _text(header.owner_name), "Förvaltare", _text(header.manager_name)),
            ("Postadress", _text(header.owner_address), "Telefon", _text(header.manager_phone)),
            (
                "Faktureringsadress",
                _text(header.billing_address),
                "E-post",
                _text(header.manager_email),
            ),
        ),
    )
    _section(pdf, "Besiktning")
    _grid(
        pdf,
        (
            (
                "Besiktnings-ID",
                inspection_id,
                "Besiktningstyp",
                _TYPE_LABELS.get(header.inspection_type, _text(header.inspection_type)),
            ),
            (
                "Besiktningsdatum",
                _text(header.inspection_date),
                "Planerat datum",
                _text(header.planned_date),
            ),
            (
                "Föregående besiktning",
                _text(header.previous_inspection_date),
                "Nästa besiktning",
                _text(header.next_inspection_date)
                if header.next_inspection_date is not None
                else "Anges i intyget",
            ),
            (
                "Besiktningsman",
                _text(header.inspector.name if header.inspector else None),
                "Behörighet",
                _text(header.inspector.behorighet if header.inspector else None),
            ),
        ),
    )


def _signing_block(pdf: FPDF, inspector: ProtocolInspector, samtliga_system: str) -> None:
    """Besiktningsmannens uppgifter och plats för underskrift, hållna på samma sida."""
    if pdf.get_y() + 78 > pdf.h - 18:
        pdf.add_page()
    _section(pdf, "Besiktningsman och underskrift")
    _grid(
        pdf,
        (
            ("Namn", _text(inspector.name), "Företag", _text(inspector.company)),
            ("Telefon", _text(inspector.phone), "E-post", _text(inspector.email)),
            ("Postadress", _text(inspector.address), "Behörighet", _text(inspector.behorighet)),
            (
                "Certifieringsorgan",
                _text(inspector.certification_body),
                "Certifikatnummer",
                _text(inspector.certificate_number),
            ),
            (
                "Giltigt t.o.m.",
                _text(inspector.certificate_valid_to),
                "Samtliga system ingår",
                samtliga_system,
            ),
        ),
    )
    pdf.ln(16)
    top = pdf.get_y()
    left = pdf.l_margin
    pdf.set_draw_color(24, 33, 43)
    pdf.line(left, top, left + 80, top)
    pdf.line(left + 95, top, left + 190, top)
    pdf.set_font(_FONT_FAMILY, size=8)
    pdf.set_text_color(82, 97, 111)
    pdf.set_xy(left, top + 1)
    pdf.cell(95, 5, "Ort och datum")
    pdf.cell(95, 5, f"Underskrift, {inspector.name}", new_x="LMARGIN", new_y="NEXT")
    pdf.set_text_color(24, 33, 43)


def _table_header(pdf: FPDF, columns: tuple[tuple[str, int], ...]) -> None:
    pdf.set_font(_FONT_FAMILY, style="B", size=9)
    pdf.set_fill_color(238, 242, 245)
    for label, width in columns:
        pdf.cell(width, 7, label, border=1, fill=True)
    pdf.ln()


def _table_row(pdf: FPDF, cells: tuple[tuple[str, int], ...]) -> None:
    pdf.set_font(_FONT_FAMILY, size=9)
    for text, width in cells:
        pdf.cell(width, 7, text, border=1)
    pdf.ln()


def _result_banner(pdf: FPDF, label: str, *, positive: bool) -> None:
    pdf.ln(4)
    pdf.set_font(_FONT_FAMILY, style="B", size=18)
    if positive:
        pdf.set_fill_color(229, 246, 234)
        pdf.set_text_color(28, 107, 52)
    else:
        pdf.set_fill_color(251, 233, 233)
        pdf.set_text_color(143, 32, 32)
    pdf.cell(0, 14, label, border=1, align="C", fill=True, new_x="LMARGIN", new_y="NEXT")
    pdf.set_text_color(24, 33, 43)


_FLOW_DIRECTIONS = {
    "tilluftsdon": "Tilluft",
    "franluftsdon": "Frånluft",
    "overluftsdon": "Överluft",
}
_FLOW_STATUSES = {
    "pending": "Ej mätt",
    "measured": "",
    "not_measurable": "Ej mätbar",
}
_SUM_STYLE = FontFace(emphasis="BOLD", fill_color=(244, 246, 248))


def _number(item: Any) -> str:
    """Tal med decimalkomma, eller streck när värdet saknas."""
    return _EMPTY if item is None else str(item).replace(".", ",")


def _flow_point_note(point: dict[str, Any]) -> str:
    parts = [_FLOW_STATUSES.get(point["status"], str(point["status"]))]
    if point["reason"]:
        parts.append(str(point["reason"]))
    if point["finding_id"]:
        parts.append("Se anmärkning")
    return " · ".join(part for part in parts if part)


def _flow_table(pdf: FPDF, unit: str, groups: Sequence[dict[str, Any]]) -> None:
    """Mätpunkter för ett system och en luftriktning: en rad per don, summa per utrymme."""
    pdf.set_font(_FONT_FAMILY, size=9)
    pdf.set_fill_color(255, 255, 255)
    with pdf.table(
        col_widths=(26, 38, 28, 20, 20, 20, 38),
        headings_style=_HEAD_STYLE,
        line_height=5,
        text_align="LEFT",
        v_align="TOP",
        padding=1,
    ) as table:
        head = table.row()
        for label, align in (
            ("Utrymme", None),
            ("Rum", None),
            ("Don", None),
            (f"Proj. {unit}", "R"),
            (f"Uppm. {unit}", "R"),
            (f"Avvik. {unit}", "R"),
            ("Notering", None),
        ):
            head.cell(label, align=align)
        for group in groups:
            number = str(group["unit_number"])
            for point in group["points"]:
                row = table.row()
                row.cell(number)
                row.cell(str(point["room_name"] or point["room_id"] or _EMPTY))
                row.cell(str(point["point_label"]))
                row.cell(_number(point["designed_value"]), align="R")
                row.cell(_number(point["measured_value"]), align="R")
                row.cell(_number(point["deviation"]), align="R")
                row.cell(_flow_point_note(point))
            percent = group["deviation_percent"]
            total = table.row(style=_SUM_STYLE)
            total.cell(f"Summa {number}", colspan=3)
            total.cell(_number(group["designed_sum"]), align="R")
            total.cell(_number(group["measured_sum"]), align="R")
            total.cell(f"{_number(percent)} %" if percent is not None else _EMPTY, align="R")
            total.cell(
                f"{group['measured_count']}/{group['point_count']} don"
                + ("" if group["comparison_complete"] else " · Ofullständig")
            )


def _flow_section(pdf: FPDF, flow: dict[str, Any]) -> None:
    def note(text: str) -> None:
        pdf.set_font(_FONT_FAMILY, style="I", size=8)
        pdf.set_text_color(82, 97, 111)
        pdf.multi_cell(0, 4, text, new_x="LMARGIN", new_y="NEXT")
        pdf.set_text_color(24, 33, 43)

    _section(pdf, "Flödesprotokoll")
    if not flow["groups"]:
        pdf.set_font(_FONT_FAMILY, size=10)
        pdf.cell(0, 7, "Inga registrerade mätpunkter.", new_x="LMARGIN", new_y="NEXT")
        return
    _table(
        pdf,
        (
            ("System", 34),
            ("Luft", 22),
            ("Projekterat", 28),
            ("Uppmätt", 28),
            ("Avvikelse", 24),
            ("Mätta don", 22),
            ("Underlag", 32),
        ),
        [
            (
                str(row["system_id"] or "Ej angivet"),
                _FLOW_DIRECTIONS.get(row["direction"], str(row["direction"])),
                f"{_number(row['designed_sum'])} {row['unit_of_measure']}",
                f"{_number(row['measured_sum'])} {row['unit_of_measure']}",
                f"{_number(row['deviation_percent'])} %"
                if row["deviation_percent"] is not None
                else _EMPTY,
                f"{row['measured_count']}/{row['point_count']}",
                "Komplett" if row["comparison_complete"] else "Ofullständig",
            )
            for row in flow["system_totals"]
        ],
    )
    pdf.ln(1)
    note(
        "Summorna avser de don som mätts i besiktningen och är inte fullständiga "
        "systemflöden. Avvikelsen i procent anges bara när alla don har både "
        "projekterat och uppmätt värde."
    )

    tables: dict[tuple[str, str, str], list[dict[str, Any]]] = {}
    for group in flow["groups"]:
        key = (
            str(group["system_id"] or ""),
            str(group["direction"]),
            str(group["unit_of_measure"]),
        )
        tables.setdefault(key, []).append(group)
    for (system_id, direction, unit), groups in sorted(tables.items()):
        label = _FLOW_DIRECTIONS.get(direction, direction)
        _section(pdf, f"Mätpunkter · {system_id or 'System ej angivet'} · {label}")
        _flow_table(
            pdf, unit, sorted(groups, key=lambda item: unit_sort_key(str(item["unit_number"])))
        )


def protocol_pdf(
    record: OvkWorkflowRecord,
    *,
    flow_protocol: dict[str, Any] | None = None,
    header: ProtocolHeader | None = None,
) -> bytes:
    """Renderar protokollet. Med ``header`` skrivs mallens A-del, datum och
    signeringsblock; utan den (poster utan registrerad fastighet) skrivs bara
    det som står i själva besiktningsposten."""
    inspection = record.inspection
    pdf = _CrowPdf(f"OVK-protokoll · Besiktnings-ID {inspection.inspection_id} · Crow-plattformen")
    pdf.add_page()
    _title(pdf, "OVK-PROTOKOLL")
    if header is not None:
        _protocol_head(pdf, header, inspection.inspection_id)
    else:
        _kv(pdf, "Byggnad", f"{inspection.ovk_object.name} ({inspection.ovk_object.building_id})")
        _kv(pdf, "Adress", inspection.ovk_object.address or "-")
        _kv(pdf, "Projekt", inspection.ovk_object.project_id)
        _kv(pdf, "Besiktnings-ID", inspection.inspection_id)

    _section(pdf, "Ventilationssystem")
    _table(
        pdf,
        (("System", 35), ("Typ", 25), ("Benämning", 130)),
        [(system.system_id, system.system_type, system.label) for system in inspection.systems],
    )

    _section(pdf, "Kontrollpunkter")
    _table(
        pdf,
        (("Punkt", 62), ("System", 24), ("Status", 32), ("Notering", 72)),
        [
            (
                checkpoint.label,
                checkpoint.system_id or _EMPTY,
                _CHECK_LABELS[checkpoint.status],
                checkpoint.note or _EMPTY,
            )
            for checkpoint in inspection.checkpoints
        ],
    )

    _findings_section(pdf, inspection.findings)

    if flow_protocol is not None:
        _flow_section(pdf, flow_protocol)

    _section(pdf, "Besiktningstäckning - fläktar/aggregat")
    if record.coverage is not None and record.coverage.aggregat:
        _table(
            pdf,
            (("Aggregat", 45), ("Status", 35), ("Motivering (STATED)", 110)),
            [
                (
                    item.label,
                    _AGGREGAT_LABELS[item.status],
                    f"{item.justification} - {item.stated_by}"
                    if item.status is AggregatStatus.EJ_BESIKTIGAD
                    else _EMPTY,
                )
                for item in record.coverage.aggregat
            ],
        )
        _kv(pdf, "Fastighetsnivå", _FASTIGHETSNIVA_LABELS[record.coverage.fastighetsniva])
    else:
        pdf.set_font(_FONT_FAMILY, size=10)
        pdf.cell(
            0,
            7,
            "Täckning saknas - protokollet kan inte färdigställas.",
            new_x="LMARGIN",
            new_y="NEXT",
        )

    _result_banner(
        pdf,
        _CONCLUSION_LABELS[inspection.conclusion],
        positive=inspection.conclusion is InspectionConclusion.APPROVED,
    )
    if header is not None and header.inspector is not None:
        samtliga = (
            _SAMTLIGA_SYSTEM_LABELS[record.coverage.fastighetsniva]
            if record.coverage is not None
            else _EMPTY
        )
        _signing_block(pdf, header.inspector, samtliga)
    return bytes(pdf.output())


def _draw_qr(pdf: FPDF, content: str, *, x: float, y: float, size: float) -> None:
    """Ritar QR-koden som rektanglar direkt ur segno-matrisen (ingen bildpipeline)."""
    matrix = [list(row) for row in segno.make(content, error="m").matrix]
    module_size = size / len(matrix)
    pdf.set_fill_color(24, 33, 43)
    for row_index, row in enumerate(matrix):
        for col_index, value in enumerate(row):
            if value:
                pdf.rect(
                    x + col_index * module_size,
                    y + row_index * module_size,
                    module_size,
                    module_size,
                    style="F",
                )


def intyg_pdf(
    intyg: OvkIntyg,
    *,
    draft: bool = False,
    verify_url: str | None = None,
    verification_code: str | None = None,
) -> bytes:
    """Renderar intyget. ``draft=True`` ger vattenstämplat utkast utan
    verifieringsuppgifter — ett utkast kan aldrig verifieras."""
    footer = (
        "UTKAST · EJ GILTIGT INTYG · Crow-plattformen"
        if draft
        else f"OVK-intyg · Intygs-ID {intyg.intyg_id} · Crow-plattformen"
    )
    pdf = _CrowPdf(footer, draft=draft)
    pdf.add_page()
    _title(pdf, "OVK-INTYG")
    pdf.set_font(_FONT_FAMILY, size=10)
    pdf.multi_cell(
        0,
        6,
        "Intyg över obligatorisk ventilationskontroll enligt plan- och bygglagstiftningen.",
        new_x="LMARGIN",
        new_y="NEXT",
    )
    pdf.ln(2)
    _kv(pdf, "Fastighetsbeteckning", intyg.fastighetsbeteckning)
    _kv(pdf, "Byggnad", f"{intyg.object_name} ({intyg.building_id})")
    _kv(pdf, "Adress", intyg.address or "-")
    _kv(pdf, "Byggnadens ägare", intyg.byggnadsagare.name)
    _kv(
        pdf,
        "Besiktningstyp",
        _TYPE_LABELS.get(intyg.inspection_type.value, intyg.inspection_type.value),
    )
    _kv(pdf, "Besiktningsdatum", intyg.inspection_date.isoformat())

    _heading(pdf, "Funktionskontrollant")
    kontrollant = intyg.funktionskontrollant
    _kv(pdf, "Namn", kontrollant.name)
    _kv(pdf, "Behörighet", kontrollant.behorighet.value)
    _kv(pdf, "Certifieringsorgan", kontrollant.certification_body)
    _kv(pdf, "Certifikatnummer", kontrollant.certificate_number)
    _kv(
        pdf,
        "Certifikat giltigt t.o.m.",
        kontrollant.certificate_valid_to.isoformat()
        if kontrollant.certificate_valid_to is not None
        else "-",
    )

    _heading(pdf, "Omfattade ventilationssystem")
    _table_header(pdf, (("System", 35), ("Typ", 25), ("Benämning", 90), ("Resultat", 40)))
    for system in intyg.systems:
        _table_row(
            pdf,
            (
                (system.system_id, 35),
                (system.system_type, 25),
                (system.label, 90),
                (_RESULT_LABELS[system.result], 40),
            ),
        )

    _result_banner(
        pdf,
        _RESULT_LABELS[intyg.result],
        positive=intyg.result is IntygResult.GODKAND,
    )

    _heading(pdf, "Besiktningsomfattning")
    _kv(pdf, "Fastighetsnivå", _FASTIGHETSNIVA_LABELS[intyg.fastighetsniva])
    if intyg.delbesiktning:
        pdf.set_font(_FONT_FAMILY, style="B", size=10)
        pdf.set_text_color(146, 64, 14)
        pdf.cell(
            0,
            7,
            "DELBESIKTNING - delar av systemet har inte besiktigats.",
            new_x="LMARGIN",
            new_y="NEXT",
        )
        pdf.set_text_color(24, 33, 43)
        _table_header(pdf, (("Aggregat", 40), ("Motivering (STATED)", 110), ("Angiven av", 40)))
        for item in intyg.uninspected_aggregat:
            _table_row(
                pdf,
                ((item.label, 40), (item.justification, 110), (item.stated_by, 40)),
            )

    _heading(pdf, "Nästa besiktning")
    _kv(
        pdf,
        "Senast",
        intyg.next_inspection.due_date.isoformat()
        if intyg.next_inspection.due_date is not None
        else "-",
    )
    pdf.set_font(_FONT_FAMILY, style="I", size=9)
    pdf.set_text_color(82, 97, 111)
    pdf.multi_cell(
        0,
        5,
        f"{intyg.next_inspection.basis} (härledd uppgift)",
        new_x="LMARGIN",
        new_y="NEXT",
    )
    pdf.set_text_color(24, 33, 43)
    pdf.ln(4)
    pdf.set_font(_FONT_FAMILY, size=9)
    pdf.multi_cell(
        0,
        5,
        f"Utfärdat {intyg.issued_date.isoformat()} · Besiktnings-ID {intyg.inspection_id}. "
        "Byggnadens ägare ansvarar för att intyget anslås på väl synlig plats i byggnaden.",
        new_x="LMARGIN",
        new_y="NEXT",
    )
    if not draft and verify_url is not None and verification_code is not None:
        qr_size = 26.0
        if pdf.get_y() + 14 + qr_size > pdf.h - 20:
            pdf.add_page()
        _heading(pdf, "Verifiering")
        qr_x = pdf.l_margin
        qr_y = pdf.get_y() + 2
        _draw_qr(pdf, verify_url, x=qr_x, y=qr_y, size=qr_size)
        text_x = qr_x + qr_size + 6
        pdf.set_xy(text_x, qr_y)
        pdf.set_font(_FONT_FAMILY, style="B", size=11)
        pdf.cell(0, 6, f"Verifieringskod: {verification_code}", new_x="LMARGIN", new_y="NEXT")
        pdf.set_x(text_x)
        pdf.set_font(_FONT_FAMILY, size=8)
        pdf.set_text_color(82, 97, 111)
        pdf.multi_cell(
            pdf.w - pdf.r_margin - text_x,
            4,
            "Skanna QR-koden eller öppna adressen nedan och kontrollera att koden "
            f"stämmer mot det visade intyget.\n{verify_url}",
            new_x="LMARGIN",
            new_y="NEXT",
        )
        pdf.set_text_color(24, 33, 43)
        pdf.set_y(max(pdf.get_y(), qr_y + qr_size + 2))
    return bytes(pdf.output())
