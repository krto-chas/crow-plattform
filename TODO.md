# Crow Roadmap

> Aktuell prioritering finns i `docs/ROADMAP.md`. Listorna nedan är historik
> från Sprint A och B och är inte avstämda mot koden; flera Sprint B-punkter
> har paket i `src/` trots att de står som ogjorda.

## Sprint A — Foundation Release 0.5.0

- [x] Constitution, Philosophy och Domain Handbook
- [x] Claim-centric Module SDK
- [x] Conflict, Authority och Human Review
- [x] Technical Delta, Commercial Impact och ÄTA-flöde
- [x] Decision Graph och Evidence-integritet
- [x] Idempotens, invalidation och persistenskontrakt
- [x] CLI, SemVer, importskydd, snapshots och CI
- [x] Modulregister och plugin discovery
- [x] Batch pipeline
- [x] CrowProject aggregatrot
- [x] Transaktioner, audit trail och dokumentrevision
- [x] Signerade modulmanifest och trust policy
- [x] Migreringspolicy och migrationsregister
- [x] ADR-paket och architecture review
- [x] Ruff, Mypy strict och Pytest gröna
- [x] Första riktiga domänmodulen: Crow Vent Reference Module
- [x] Kontraktstest mot separat modulrepository
- [x] Isolerad wheel-installation och end-to-end-verifiering
- [x] Taggningsbar Foundation Release `0.5.0`

## Sprint B — Document Intelligence

- [ ] Document intake och dokumentklassificering
- [ ] PDF-text och metadata
- [ ] revisions- och checksummeflöden
- [ ] Claim extraction med provenance
- [ ] Human Review för extraherade Claims
- [ ] Knowledge Fusion över flera handlingar

## Framtida moduler

- [ ] `crow.cdl` — Crow Decision Language
- [ ] `crow.ckl` — Crow Knowledge Language
- [ ] Starta språkdesign först när entry criteria i ADR-008/009 är uppfyllda
- [ ] Behåll Backbone oberoende av båda språkens runtime
