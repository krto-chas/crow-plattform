# CROW OVK — Produktvision 2.0

Status: beslutad avgränsning efter PR #174; vision, inte implementerad funktion.
Förutsättning: OVK 1.0 har passerat R1–R6 och fungerar i verklig besiktning.

## Mål

Återanvänd verifierad installationsinventering från OVK för teknisk dokumentation, utan separat CAD-inmatning. Driftkort är ett separat levererbart dokument, inte ett automatiskt bevis på att alla erforderliga handlingar finns.

## Informationsmodell

- Byggnad, våningsplan, trapphus, lägenhet, lokal, rum och beständiga don.
- Fysiskt schakt/skorstensstock skiljs från enskilda luftvägar. Flera separata kanaler kan finnas i samma schakt.
- Don ansluts till kanal, inte en hel lägenhet till ett schakt. Kök och WC kan dela kanal medan bad har separat kanal. Individuella självdragskanaler och gemensamma samlingskanaler stöds.
- Kanalnät med förgreningar, anslutningar, fläktar, aggregat och avluft/uteluft. Tilluft och frånluft skiljs åt.
- Grafisk placering och teknisk topologi hålls separata. Flytt av ett lägenhetsblock ändrar inte kanalanslutningen.
- Mallar kan föreslå anslutningar, inklusive individuella kanaler per lägenhet. Förslag är inte verifierade observationer. Dokumentera källa, verifieringsstatus och revision.

## Utvecklingsordning

1. Våningsplan, schakt, separata kanaler och beständiga referenser.
2. CAD Light: automatisk schematisk elevation från lägenhetsnummer, drag-and-drop, storleksändring, snap-to-grid, zoom, panorering, lager, ångra/gör om. Avvikande entréplan, lokaler och förskjutna schakt ska kunna modelleras. Inte skalenlig CAD som standard.
3. Donanslutningar, förgreningar, brytpunkter, systemfilter och verifiering av nätet. Separera grafiska korsningar från faktiska förbindelser.
4. Systemflödesschema med fläkt/aggregat, betjäningsområde och summerade projekterade/uppmätta flöden. Redovisa omfattning, saknade värden och mätmetod; summan av don är inte automatiskt lika med uppmätt fläktflöde.
5. Installations- och styrkomponenter: frekvensomvandlare, tryckgivare före/efter fläkt, utetemperaturgivare, flödesgivare, larm, tidkanal, brandfunktion, filter, värmeväxlare, batterier, spjäll och frysskydd. Ange reglerprincip, signalrelationer och verifierade inställningar.
6. Automatiska styr- och reglerprincipscheman. Komponentval skapar förslag; faktiska signaler och funktioner måste verifieras.
7. Driftkort: återanvänd fastighet, system, märkskylt, bilder, checklistor, mätdata, börvärden och tekniska data. Fritext för funktion, drift och underhåll. Skilj projekterat, börvärde och uppmätt. PDF/SVG, granskning, revision och spårbar källa. Ingen automatisk avskrivning av OVK-anmärkning.

## Avgränsning

Ingen CAD-editor, schaktmodell eller driftkortsgenerator i 1.0. Lägenhetsmallar, nummerregler, beständiga don och korrekt fältdata ingår i 1.0 eftersom de direkt minskar besiktningsarbetet. React Flow eller annan editor utvärderas först i 2.0; inget ramverksbeslut nu. Generell plattformsutveckling för dessa funktioner skjuts också upp.

## Benchmark: Ventverket (ventverket.se, sedd 2026-12-31 via Meta-annons)

Ventverket (JENSTAD GROUP AB) är digitala verktyg för ventilationsbranschen:
styckning av ventilation direkt från PDF-ritning eller IFC-modell till färdig
materiallista (Lindab-/Bevego-underlag) med montagetid, BOM-konvertering från
MagiCAD, kanal-/isolerings-/K-faktorkalkylatorer samt en AI-assistent för
teknisk ventilationskunskap. Målgrupp: montörer, ledande montörer,
projektledare och ventilationsföretag. Affärsmodell: öppna kalkylatorer som
freemium-tratt, styckning/projekt bakom Premium/Företag; PDF-styckningen är
i beta för utvalda konton.

Relevans för CROW:

1. **Överlapp mot kalkylkedjan, inte mot OVK/besiktning.** Ventverket stannar
   vid underlaget (ritning → material → tid) och saknar allt efter kalkylen:
   besiktning, protokoll, intyg, ekonomi, efterkalkyl. CROW:s differentiering
   ligger i hela kedjan från verifierad fältdata till levererat intyg och
   betald faktura — den positionen hotas inte.
2. **Avlastar teknisk risk i CAD Light-spåret.** Att en liten aktör skeppar
   deterministisk IFC-mängdning och PDF-tolkning av ventritningar i
   webbläsaren visar att kedjan är byggbar utan CAD-motor. CROW:s CAD Light
   har dock motsatt riktning: schematisk modell FRÅN verifierad inventering,
   inte mängdning från ritning — ritningen är hos oss källa att jämföra mot,
   inte sanning.
3. **Kanalvalidering nummer åtta, första i egen nisch.** Branschspecifika
   ventverktyg annonseras via Meta direkt mot montörer/projektledare — samma
   kanal fungerar för OVK-appen och framtida ventmodul.
4. **Bevakningspunkt:** om Ventverket adderar besiktning/OVK närmar de sig
   vårt kärnflöde; omvänt är deras styckningsmotor en möjlig framtida
   underleverantör/integration för offertdelen snarare än något att bygga om.

Bolagsfakta (allabolag 2026-12-31): Jenstad Group AB, org.nr 559614-6471,
registrerat 2026-11-23 — fem veckor gammalt vid annonskampanjen. 0 anställda,
25 tkr aktiekapital, säte Säffle, VD Jan Olof Patrik Forsling. Verksamhet:
ventilationsinstallation + programvaruutveckling + IT-konsult. F-skatt men
ännu ej momsregistrerat. Alltså en ensam montör-utvecklare som gick från
bolagsregistrering till betald marknadsföring på en månad — bekräftar både
hur snabbt nischen kan byggas av en person med branschkunskap och att
Ventverket är ett embryo, inte en etablerad konkurrent.

Källa: ventverket.se (startsida, /verktyg, /guider, /villkor); allabolag.se.

## Acceptans

Testa äldre självdragshus med flera kanaler per skorstensstock, delad kök/WC-kanal, avvikande bottenplan, central F-fläkt och FTX. Flytt av grafiska objekt får inte ändra tekniska kopplingar. Export ska vara reproducerbar, läsbar och tydligt märka antaganden. Kontrollant verifierar driftkort och bedömer om ytterligare handlingar krävs.
