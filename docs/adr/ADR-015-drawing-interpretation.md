# ADR-015: Drawing interpretation — 3D from CAD drawings, and text reading for scanned sheets

## Status

Proposed. Becomes Accepted when merged. Nothing here is implemented. It must not
affect the OVK 1.0 release gates, and it does not change the product order in
the roadmap proposal (PR #274): pressure testing remains the next product.

ADR-014 is reserved by PR #276.

## Context

One floor of an existing office building was turned into a 3D model outside the
platform on 2026-12-31, from a 2003–2008 as-built package with both DWG and PDF.
The product owner wants Crow to be able to do this. The exercise showed what the
platform has and what it lacks.

Available on `main` (`bcfb8f2`): DWG to DXF conversion, a geometry framework with
layers, tracing and topology, a ventilation lexicon in the Vent module, the
building graph, and a page status `ocr_required` in document intelligence.

Missing:

- Heights. `Point2D` and `BoundingBox2D` are the only coordinates, and no
  adapter reads geometry above the floor plane.
- Any reader for pages marked `ocr_required`. The page is flagged and stops.
- A way to say how a dimension became known.

### Measurements

Throwaway scripts, not platform code. Ten ventilation sheets, 1-bit raster at
400 dpi without a text layer, each with a corresponding DWG.

**Registration.** For the ventilation geometry on one half-floor sheet, 98 % of
sampled points lay within 2 pixels (about 6 mm in the building) of ink. Random
offsets gave 15 %. The DWG can therefore label the scanned sheet automatically.

**Reading.** 346 labels on floors 4–5. The position of each label was taken from
the DWG, so the figures measure reading only, not finding the text.

| Reader | Exactly right |
|---|---|
| Tesseract, tight crop, no cleaning | 116 of 346 (34 %) |
| Tesseract after drawing lines were removed | 231 of 346 (67 %) |
| Small character classifier trained on floors 1–3 | 261 of 346 (75 %) |
| Classifier, only labels whose text was absent from training | 55 of 75 |
| Classifier and Tesseract gave the same valid designation | 197, of which 194 right (98.5 %) |

A blind sample of 40 labels from floor 5 was read by a multimodal language model
in a chat session: 40 right, against 30 each for the classifier and Tesseract.

Limits: one project, one consultant, one plotted font. The cleaning step was
adjusted after looking at floor 4, so the figures are optimistic. The model test
is one small run, not made through an API. None of this is evidence for other
consultants' drawings.

Two lessons shape the decision:

1. Removing drawing lines from the text gave the largest single gain.
2. In an early version a cropping fault removed the leading character. Both local
   readers then agreed on `TD51` for `2xTD51`, and 35 of 208 agreed answers were
   wrong. Snapping a reading to the nearest known designation hid the fault.
   Agreement between readers that share the same input is not independent proof.

## Decision

### 1. DWG first

CAD geometry is interpreted before scanned sheets. Where both exist, CAD is the
source and the PDF is used for checking and as test material.

### 2. Core owns geometry, Vent owns meaning

- Core (`crow_geometry_framework`) gains optional elevation and extrusion for
  objects, sheet registration, and neutral 3D export (DXF, IFC).
- The Vent module (`crow_vent_drawing`) owns layer conventions, designations,
  duct and pipe interpretation and default heights.
- Reading text from a page image is a Core port in `crow_document_intelligence`.
  The ventilation grammar is supplied by the module through a protocol, as the
  takeoff lexicon already is.

No new Core package is created.

### 3. Every value states its basis

Interpretation only writes `proposed` to the building graph (ADR-012, section 6).
Each dimension and height also carries a basis:

- `read` — printed in the drawing or present in the CAD object,
- `derived` — calculated by a named rule from read values, for example a height
  from a section or a pipe size carried along a run,
- `assumed` — a default, with the rule that chose it.

`assumed` values are listed for review and never enter a priced quantity without
being accepted by a person.

### 4. Text reading is a chain, not one engine

1. Clean the crop: remove drawing lines, repair the gaps, keep a margin.
2. Read locally with two readers.
3. Check against the designation grammar. The grammar may reject a reading. It
   must not silently replace digits, and there is no nearest-match correction.
4. Accept as a proposal when both local readers agree and the grammar passes.
5. Send the remaining crops to a multimodal API, if enabled.
6. Whatever is still uncertain goes to a person.

The original crop, every reader's answer, the reader version and the outcome are
stored as evidence. A confirmed correction can become training material, but only
through a reviewed release of the local reader. Nothing learns silently in
production.

### 5. We train a small reader, not a general OCR engine

A reader for technical lettering is a narrow, testable task, and paired CAD and
PDF sheets give labels without manual work. A general OCR engine is out of scope.
Replacing the local classifier later must not change the port.

### 6. The external API is optional and off by default

- Enabled per customer, after the customer agreement allows it.
- Only the crop is sent, never the whole sheet, title block, project name or
  address.
- Answers are cached by crop checksum, with a budget limit per document.
- Without the API the chain still works; more items go to a person.

### 7. Accuracy is measured per project

Whole projects are held out for testing, never random labels from a project that
was also used for training. Reported figures are share accepted automatically,
errors among those accepted, and share sent to a person. Errors among accepted
values is the governing figure.

Customer drawings stay outside the repository. Only checksums and aggregate
results are committed.

## Consequences

### Positive

- The expensive reader is used only where the cheap ones are uncertain.
- A wrong dimension can be traced to a crop and a reader version.
- Existing projects with both formats become test material.

### Negative

- A second reader, a training step and stored crops must be maintained.
- Stored crops are customer data and fall under backup, deletion and tenant
  isolation.
- Showing assumptions makes the first results look less finished.

## Alternatives considered

- **API only.** Best reading in the small sample, but cost, customer consent and
  availability would then decide whether the function works at all.
- **Tesseract only.** Not accurate enough even after cleaning.
- **Our own general OCR engine.** Large effort for problems already solved
  elsewhere.
- **A separate drawing module.** Would sit between Core and Vent without a user
  of its own.

## Open questions

- Whether interpreted objects are written directly to the graph as `proposed`
  or reviewed first (also open in ADR-012).
- Which API provider and which data terms.
- Licences for libraries that read or render PDF and DWG, before anything is
  distributed.

## Related documents

- ADR-003, ADR-011, ADR-012
- `docs/modules/crow-vent/RITNINGSTOLKNING_PLAN_0_1.md`
