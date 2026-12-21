# ADR-014: Operating and maintenance instructions (D&U) as a module with two audience layers

## Status

Proposed. Nothing in this ADR is implemented; everything is target. It must not
affect the OVK 1.0 release gates. Build start is a separate decision.

## Context

Drift- och underhållsinstruktioner (D&U) are a contractual deliverable in every
installation project and a legal expectation on property owners, yet the state
of practice is a binder of unsorted paper in the fan room. A concrete case: the
Åre 720 rebuild (aggregat LA01) is documented by a binder in which the relevant
document cannot be found when something fails. Existing digital D&U services
are written for technicians only.

The audience problem is structural. A building has two kinds of readers:

- **The professional** (service technician, OVK inspector, entreprenör) needs
  the fackmässig handling: AMA-structured documentation, apparatlistor,
  injusteringsprotokoll, flödesscheman, relationshandlingar.
- **The layman** (brf board member, caretaker, tenant representative) needs to
  know how to shut off heating, water and ventilation, how to recognize
  whether a fault is an emergency or can wait for a technician tomorrow, and
  which number to call. Real brf boards — including one observed first-hand —
  have essentially no usable answer to "what do we do if something happens in
  the building tonight".

One document cannot serve both. Today the layman layer simply does not exist
as a product, which is the gap.

Platform forces that make this a Crow module rather than a standalone app or a
Projektkoll feature:

- ADR-012 establishes the building graph as the shared building model:
  buildings, spaces, technical systems and components with identity. D&U
  instructions attach to exactly those objects. A standalone app would create
  yet another description of the same building — the problem ADR-012 removes.
- The OVK module already owns the adjacent domain objects (fastighet, byggnad,
  aggregat, measurement points) and an established QR/checksum pattern for
  field artifacts. The same physical QR decal at an undercentral or aggregat
  is the natural entry point to its instructions.
- Projektkoll (separate product, `krto-chas/Projektkoll`) owns the business:
  the customer, the project that delivers the D&U handling, the invoicing and
  the renewal subscription. It must not own the content.

## Decision

D&U becomes a Crow module, **`crow.du`** (working repo name
`crow-du-module`), under the standard Module SDK contract. The decision has
four load-bearing parts:

**1. One content model, two renderings.** An instruction is structured data
attached to a building-graph object (building, space, system or component),
never a standalone document. Each instruction carries two layers:

- `professional`: the fackmässig content — references to handlingar,
  apparatdata, injusteringsvärden, service intervals.
- `layman`: steg-för-steg actions with photographs, explicit
  gör-detta / gör-INTE-detta / ring-nu / ring-imorgon branches, and the
  contact ladder (jour, förvaltare, entreprenör).

The layman layer is a *rendering requirement*, not an optional field: a module
conformance check refuses to publish an instruction set for a facility whose
safety-critical actions (stäng av värme, vatten, ventilation, el) lack a
layman layer.

**2. QR entry, authorization split.** Each facility object can carry a QR
decal (reusing the OVK module's QR/checksum pattern). Scanning resolves to the
layman view without login — a board member at a failing aggregat at 02:00 must
not face a password — while the professional layer sits behind backbone
authorization (ADR-011). The unauthenticated surface is read-only, scoped to
the facility, and contains nothing sensitive (no tenant data, no alarm codes).

**3. Print is a first-class output.** Both layers export to PDF: the layman
version as a trapphus/pannrum poster and a thin binder, the professional
version as the complete D&U handling. The binder in the fan room is not the
enemy — the unsearchable binder is. Generated PDFs carry the facility QR so
paper leads back to the living version.

**4. AI drafts, humans publish.** The layman layer may be AI-drafted from the
professional content, following the established proposal principle (as in
Projektkoll and the OVK protocol analysis): AI output lands as a draft that a
professional reviews and publishes. A failed or absent AI draft never blocks
manual authoring.

**Projektkoll boundary.** Integration is one-way and thin: a published D&U
handling is exported to the delivering Projektkoll project as a document
(PDF + link), where invoicing — upprättande plus the annual update
subscription — lives. Projektkoll never writes D&U content; `crow.du` never
handles money.

## Consequences

- The building graph gains its first *consumer-facing* module, which tests
  ADR-012's claim that modules can attach domain knowledge to shared objects.
  Weaknesses in the graph contract will surface here first; that is a feature.
- An unauthenticated public read surface is new to the platform and needs its
  own threat model (enumeration resistance in QR tokens, rate limiting, no
  PII) before anything ships.
- Two renderings double the authoring cost per instruction. The AI-draft step
  exists to pay that cost down; if it underdelivers, the layman layer becomes
  the bottleneck and the conformance check above will make that visible
  rather than silently shippable.
- A new recurring deliverable (annual D&U review) enters the business. That
  recurrence is revenue, but it is also an obligation: stale published
  instructions at a QR decal are worse than paper, so instruction sets carry
  a review-by date and the module must surface overdue sets.
- Standalone-app and Projektkoll-feature alternatives are rejected: the first
  duplicates auth, customer registry and the building model; the second mixes
  a customer-facing product into an internal business system with a different
  user population and threat model.

## Out of scope

- Felanmälan/ärendehantering, ronderingsplanering and full
  fastighetsförvaltning (DeDU/Planima territory) — `crow.du` documents how to
  act, it does not dispatch work.
- Sensor integration, alarms or BMS/DUC connectivity.
- Build order, sprint placement and MVP cut — recorded separately in
  `docs/modules/crow-du/PRODUKTSKISS_0_1.md`; this ADR only fixes the
  architectural shape.
- Any change to OVK 1.0 gates or to the ADR-012 migration plan.
