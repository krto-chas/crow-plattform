# Crow Plattform – färdplan

**Datum:** 2026-12-20
**Status:** förslag; gäller som aktuell prioritering när PR:en är mergad
**Underlag:** `main` på `bcfb8f2` (struktur och omfång genomgånget; grindarna
är inte körda som del av genomgången), `docs/CROW_CAPABILITY_RECOVERY_AND_ROADMAP_2026-11-21.md`,
`docs/adr/ADR-012-building-graph-as-shared-model.md`.
**Avgränsning:** OVK 1.0 styrs av `docs/OVK_PRODUCT_ROADMAP_1_0.md` och ingår
inte här. Inget i den här färdplanen får röra OVK:s release-grindar.

Det här dokumentet anger i vilken ordning plattformen byggs vidare vid sidan av
OVK. Det ersätter ordningen i avsnitt 6–7 i novemberfärdplanen för fas 4 och
framåt. Granskningen, statusvokabulären och besluten D-01–D-08 i det dokumentet
gäller fortfarande.

## Utgångsläge

| Del | Omfång (rader Python, ungefär) | Läge |
|---|---|---|
| OVK-modulen | 13 300 kod, 15 500 tester, plus frontend | Produkt på väg mot pilot |
| Vent-modulen | 3 900 kod | Mängdavstämning, prisbok och offert finns; fältprovad på ett projekt |
| Provtryckningsmodulen | 1 300 kod | Tidigt skelett |
| Kärnan (`src/`) | 27 000 fördelat på 51 paket | Workbench, modul-SDK, behörigheter, geometri, byggnadsgraf och dokumenttolkning har substans; 16 paket är under 200 rader |
| Injustering | – | Finns inte som kod |
| Databas | – | ADR-012 steg 2 är inte påbörjat; lagringen är JSON-filer |

Slutsats: arkitekturen är större än produkten. Kärnan har ramverk för
spårbarhet, evidens och granskning, men bara en modul använder det fullt ut.

## Princip

Kärnan växer bara när en modul behöver det. En modul i taget tas till verklig
användning innan nästa påbörjas.

## Ordning

### 1. Frys kärnan

Inga nya kärnpaket utan att en namngiven modul kräver dem. Gör förmågeregistret
från novemberfärdplanens fas 0 (`CAPABILITY_REGISTER.md`), så att det framgår
vad som är verifierat och vad som är skal.

**Klart när:** registret finns och varje paket i `src/` har en status ur
statusvokabulären med kodväg och test.

### 2. ADR-012 steg 1–3

`ModuleContext` i SDK och skal, byggnadsgrafen på PostgreSQL via SQLAlchemy och
Alembic, och fastighet på kundnivå med projektreferenser. Det är den
kärninvestering som resten hänger på: gemensam byggnadsidentitet, CAD Light,
injustering och koppling till andra system. Stegen rör enligt ADR-012 inte
OVK:s fältdata eller release-grindar och kan därför göras parallellt med OVK.

**Klart när:** en modul kan hämta grafen för en fastighet genom kontexten,
grafen ligger i PostgreSQL med databasen i CI, Compose och backup/restore, och
samma fastighet kan refereras från två projekt.

### 3. Provtryckning som andra produkt

Minsta modulen och närmast OVK: samma kunder, fältbesök och protokollform.
Återanvänd fältapp, export och prissättning. Berghällen är golden project.
ADR-012 steg 6 (stammodell och provkandidater läser ur grafen) görs här.

**Klart när:** ett verkligt uppdrag har gått från omfattning och krav till
signerat protokoll, med omstart och återställning provade.

### 4. Injustering som tredje produkt

Bygger på topologin från steg 2 och mätpunkterna från OVK. Beräkningen är
deterministisk; värdet ligger i fältflödet och protokollet. Kräver ADR-012
steg 4 (`crow.ventilation`).

**Klart när:** ett verkligt system har injusterats med modulen och protokollet
har lämnats till beställare.

### 5. Vent-kalkylen som internt verktyg

Ritningstolkning är det svåraste i projektet. Kalkylkedjan körs på egna
förfrågningar och får mogna per verkligt anbud. Den paketeras inte som produkt
förrän den har klarat 5–10 projekt med avstämning mot verklig mängd.

**Klart när:** avvikelsen mot facit är känd per projekt och dokumenterad i
`docs/verification/`.

### 6. Koppling till projektekonomi

Gemensamt projekt-ID och en liten sammanfattning per projekt (uppdragstyp,
fastighetstyp, nyckeltal) som ett externt system kan läsa. Envägs, skrivskyddat.
Görs efter steg 2.

**Klart när:** sammanfattningen kan hämtas för ett projekt via ett versionerat
API bakom behörighetskontrollen.

## Parkerat

Följande påbörjas inte förrän två moduler har verkliga användare:

- GRC-modulen (`docs/modules/crow-grc`). Beslut 2026-12-20: provtryckning går
  före GRC. Säkerhetsbedömningar görs tills vidare i SecAssess utanför
  plattformen.
- Security och Edge (`docs/modules/crow-security`).
- CDL och CKL (ADR-008, ADR-009).
- Recon, styr och regler samt andra fack än ventilation.

Underlagen bevaras som de är. Parkeringen är en prioritering, inte ett avslag.

## Grind före första externa kund

Kundisoleringen enligt novemberfärdplanens fas 2 ska vara verifierad med
negativa behörighetstester för varje API-väg innan någon utanför den egna
organisationen får inloggning. Grinden gäller oavsett vilken modul som är
först ut.

## Ändringar mot novemberfärdplanen

- Fas 0–3 behålls, med ADR-012 steg 1–3 utpekat som den enda kärninvesteringen.
- Provtryckning och injustering läggs in som nästa produkter.
- Fas 4 (GRC) och fas 5 (Security och Edge) parkeras.
- Kopplingen till projektekonomi är ny.
