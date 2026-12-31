# Ritningstolkning – plan 0.1

**Datum:** 2026-12-31
**Status:** förslag, inget är byggt
**Beslut som planen vilar på:** `docs/adr/ADR-015-drawing-interpretation.md`

Målet är att Crow ska kunna läsa äldre relationsritningar och bygga en 3D-modell
där varje mått visar om det är läst, härlett eller antaget.

## Plats i färdplanen

Arbetet hör till vent-kalkylen som internt verktyg (steg 5 i förslaget i PR #274).
Provtryckning är fortfarande nästa produkt. Steg 1 kan göras vid sidan av.
Steg 4 är ett eget projekt och kräver ett eget beslut.

## Steg 1 – DWG till 3D

Testfall: ett våningsplan ur ett relationsritningspaket från 2003–2008.

| PR | Innehåll | Klart när |
|---|---|---|
| 1a | Höjd och utbredning i höjdled i geometriramverket, valfria fält | Dagens tester är gröna och gamla dokument läses oförändrade |
| 1b | Uppgift om grund (`read`, `derived`, `assumed`) med regelnamn | Ett mått utan angiven grund avvisas |
| 1c | Väggar, bjälklag, dörrar och fönster ur A-plan, höjder ur sektion | Rumshöjd och fönsterhöjd stämmer med sektionen |
| 1d | Kanaler, don, bafflar, radiatorer och rör ur V-plan | Antal don, bafflar och radiatorer stämmer med en manuell räkning |
| 1e | Export till DXF och IFC | IFC validerar utan fel, filerna är öppnade i AutoCAD och MagiCAD |
| 1f | Granskningslista över antagna värden | Inget antaget värde når kalkylen utan godkännande |

Kanalernas sträckning lades delvis in för hand i försöket. 1d är därför det
osäkraste steget och bör tidsättas först när 1a–1c är klara.

1a och 1b påverkar gemensamma kontrakt och granskas mot ADR-012. Konvertering av
uppladdade filer kräver extra säkerhetsgranskning.

## Steg 2 – Facit

- Passa in varje PDF-blad mot sin DWG och spara träffsäkerheten per blad.
- Klipp ut texterna med rätt svar från DWG:n.
- Lagra materialet utanför repot. Bara kontrollsummor och resultat checkas in.

**Klart när:** alla parvisa V-blad i paketet är inpassade eller har en noterad
orsak till att de inte gick.

## Steg 3 – Vektor-PDF

Linjer läses direkt ur filen. Saknas text går texterna till läskedjan i steg 4.

**Klart när:** samma plan ur DWG och PDF ger samma väggar inom en angiven tolerans.

## Steg 4 – Bild-PDF

Läskedjan enligt ADR-015: städa, läs lokalt med två läsare, pröva mot
beteckningsregler, skicka osäkra urklipp till API om kunden tillåter det, resten
till en människa.

Ordning: städning och regler, egen teckenläsare, API-koppling, granskningsvy.
Att hitta texterna i bilden är inte provat alls och görs först, eftersom resten
bygger på det.

**Klart när:** felen bland automatiskt godkända värden är kända för minst tre
projekt från olika konsulter. Förslag till gräns: högst 1 procent. Försöket gav
1,5 procent på ett enda projekt.

## Det som behövs av produktägaren

- Fler projekt med både DWG och PDF, helst från andra konsulter.
- Besked om vilka kunders ritningar som får användas som testmaterial.
- Beslut om extern API-tjänst innan steg 4 börjar.
