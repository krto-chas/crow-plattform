---
name: ventilation
description: >-
  Tolka svenska ventilationshandlingar i CROW Platform och granska kod för CAD-lager, kanalsträngar, mängdning, luftflöden, OVK, brandisolering och täthetsprovning. Läs före ändringar i modules/crow-vent-module/, modules/crow-pressure-test-module/ och modules/crow-ovk-module/ samt vid arbete med V-ritningar, DWG, don, aggregat, schakt, mantelyta, täthetsklass, ATC, provomfattning, brandskyddsbeskrivning, EI 60, brandtätning, OVK-intervall, injustering, provtryckning eller läckflöden.
---

# Ventilation i CROW Platform

Egen redigerbar fil. Avstämd mot CROW:s kod, tester och referensdata 2026-12-21.
Lägg bara till generella regler när de är verifierade. Märk projektexempel med projektnamn.

## Grundprinciper

- **Behåll spårbarheten.** Spara originaltext, tolkning och källa tillsammans. Ange handling, revision, sida eller CAD-lager och objekt-ID där det finns.
- **Skilj projektkrav från programbeteende.** Läs projektets teckenförklaring och kravhandlingar för uppdraget. Läs koden för att se vad CROW faktiskt gör. Redovisa skillnader.
- **Ändra på ett ställe.** Underhåll beteckningar i `modules/crow-vent-module/src/crow_vent/vent_beteckningar_lexikon.json`. Kontrollera även hur `lexicon.py` använder värdena. Täthetsklasser och formel underhålls i `modules/crow-pressure-test-module/src/crow_pressure_test/tathetsprovning_lexikon.json`. Tabellen under Regler och gränsvärden är en avskrift: ändra JSON-filen först och uppdatera sedan avskriften.
- **Behåll enheterna.** Använd l/s för flöde, Pa för tryck, mm för dimension, m för längd och m² för area. Spara ursprungsenheten vid omräkning.
- **Lämna okända värden öppna.** Skilj på saknat don, ej mätt, oläsligt värde och uppmätt 0 l/s. Ange vilken uppgift som behövs för att gå vidare.

## Beteckningar

Använd tabellen som uppslag i CROW:s lexikon. Kontrollera alltid vilken typ av objekt texten hör till.

| Beteckning | Tolkning | Kontroll |
|---|---|---|
| `5701`, `5701-LBA1` | Allmänventilation, respektive system med kombiaggregat | Behåll system-ID och komponent-ID separat. |
| `TA01`, `FA01` | Tilluft respektive frånluft | Kan avse system eller aggregat. Läs rubrik och objekttyp. |
| `U`, `T`, `F`, `A` | Uteluft, tilluft, frånluft, avluft | Tolka som medium i kanalsträngar. |
| `Ö`, `C`, `Å` | Överluft, cirkulationsluft, återluft | Kontrollera sammanhanget för C vid täthetsprovning. |
| `TD`, `FD`, `ÖD` | Tillufts-, frånlufts- och överluftsdon | Koppla don till rum och system före summering. |
| `TF`, `FF` | Tillufts- och frånluftsfläkt | Håll isär fläkt och aggregat. |
| `AF` | Avluftsfläkt eller avfuktare | Använd lager eller systemkontext. Behåll tvetydigheten om stöd saknas. |

## Lagerstandard (CAD)

Följ `LayerProfileEngine.resolve` i `modules/crow-vent-module/src/crow_vent/lexicon.py`.
Slå upp i ordningen projekt → kund → SB11 → konfigurerade CoClass-mönster → frihand.
Kundsteget finns i koden men saknas i JSON-filens korta beskrivning.

| Lager eller mönster | Innehåll | Hantering vid mängdning |
|---|---|---|
| `V-57*`, `V57*` | Ventilation enligt SB11-profilen | Bestäm objekttyp från geometri, block och text före räkning. |
| `KANAL`, `KANAL_ISO` | Oisolerad respektive isolerad kanal i frihandsprofilen | Kontrollera om linjer visar centrum, kontur eller isolering. Räkna varje sträcka en gång. |
| `DON` | Luftdon | Räkna verifierade objekt. Koppla tillhörande text till samma objekt. |
| `TFT`, `TFA`, `FFT` | Tilluftstext, tilluftsaggregat, frånluft i frihandsprofilen | Kontrollera avsändarens lagerlista innan tolkningen används. |
| `TEXT`, `MÅTT` | Text och måttsättning | Använd som underlag. Uteslut ur fysisk mängd. |

## Regler och gränsvärden

Använd följande för att kontrollera CROW:s beräkning. Verifiera avtalad klass, provtryck, provomfattning och tillämplig standardutgåva innan du bedömer ett verkligt prov.

| Storhet | Beräkning eller värde | Källa |
|---|---|---|
| Läckagefaktor c | A = 0,027 · B = 0,009 · C = 0,003 · D = 0,001 | `tathetsprovning_lexikon.json`, `tightness_classes` |
| Högsta specifika läckflöde | `f_max = c × abs(p)^0,65` i l/(s·m²), p i Pa | Samma lexikon, `formula` |
| Högsta totala läckflöde | `q_max = f_max × S` i l/s, S är provdelens omslutande kanalyta i m² | Härlett från lexikonets enhet för f_max |

Behåll tryckets tecken i protokollet. Använd absolutbelopp i potensberäkningen.
Jämför uppmätt totalflöde med q_max för samma provdel och tryck. Avrunda först vid presentation.
Om provyta, klass eller giltigt provtryck saknas, ange att resultatet inte kan bedömas.

## Fällor

- **Motstridiga krav.** I Berghällen anger QL klass B för rektangulära kanaler och kravtabellen C. Referensdata förväntar C och en konfliktmarkering. Visa båda källorna och begär klarläggande om handlingarnas rangordning inte avgör frågan.
- **Projektkrav som standard.** Hämta provomfattningen ur varje projekts handlingar. I Berghällen provas schakt och platsbyggt till 100 % och rektangulärt och cirkulärt till 10 % (`expected_findings.json`, `test_scope_percent`). Använd inte de talen i andra projekt.
- **Fel provobjekt.** Håll aggregathöljets klass L2 i Berghällen skild från kanalernas täthetsklass. Använd aldrig golvarea som provyta.
- **Dubbelräknade stammar.** Följ samma sträng mellan plan med hus, trapphus, system och anslutningspunkter. Kontrollera om en stigare redan ingår i en redovisad längd.
- **Ofullständig balans.** Redovisa summan av tilluft minus frånluft för angivet område och driftfall. Dra ingen slutsats om hela aggregatet eller uppmätt tryckskillnad från ett urval rum.
- **Överskrivna mätningar.** Behåll ursprungsvärden och ommätningar per don. Summera bara en vald mätomgång åt gången. Markera kvarstående äldre värden.

## Arbetssätt

1. Fastställ uppgift, handlingarnas revision, byggnad, plan, system och avgränsning. Kontrollera skala och ritningsenhet mot ett känt mått före längdmätning.
2. Inventera lager och beteckningar. Prova tolkningen på ett känt objekt. Lista omatchade texter separat.
3. Vid mängdning, dela upp per system, kanalform, dimension och isolering. Redovisa raka längder i m och komponenter i st. Separera befintligt, rivning och nytt enligt ritningens teckenförklaring.
4. Vid injustering eller OVK, håll visuell kontroll och flödesmätning isär. Koppla båda till samma rums- och don-ID. Redovisa projekterat, uppmätt, differens och mätstatus. Beräkna procentuell avvikelse bara vid positivt referensflöde.
5. Vid provtryckning, dokumentera provgräns, kanalfamilj, klass, area, tryck, mätvärde och kravkälla per provdel. Redovisa provomfattning separat från provresultat.
6. Leverera resultat, öppna avvikelser och underlag för kontroll. Vid kodändring, lägg till ett test som reproducerar fallet, kör berörda tester och ange vad som faktiskt verifierats.

## Exempel

### Kanalsträng på lager V-57--

Tolka `T13-250x400-V1` som tilluft, materialgrupp 1 med undergrupp 3, rektangulär kanal 250 × 400 mm och värmeisolering med undergrupp 1.
Behåll måttens ordning. Sätt varken systemnummer eller längd utifrån strängen. Siffrorna 13 hör till materialkoden.

### Kort kanalsträng och fritext

Tolka `F-315` som cirkulär frånluftskanal med diameter 315 mm. Lämna material och isolering okända.
Låt `KANAL 250` vara omatchad i kanalparsern. Sök stöd i ritningen innan du anger form eller medium.

## Fördjupning

Läs relevanta referenser före bedömning. Sökvägarna nedan utgår från den här filens mapp.

- [OVK-regelverk](references/ovk-regelverk.md) — vid frågor om omfattning, behörighet, återkommande besiktning, tidsfrister, protokoll och intyg.
- [Provtryckning och täthetsprovning](references/tathetsprovning.md) — vid provplan, mängdning, kalkyl, läckflödesberäkning, fältprotokoll och omprov.
- [Brandisolering](references/brandisolering.md) — vid kravtolkning, EI-klass, tresidigt montage, genomföringar, kalkyl och egenkontroll.

Läs följande filer från projektroten vid behov.

- `modules/crow-vent-module/tests/test_vent_lexicon.py` — kontrollera kanalsträngar, AF-kollisionen och lagerprioritet vid parserändringar.
- `modules/crow-pressure-test-module/src/crow_pressure_test/tathetsprovning_lexikon.json` — slå upp faktorer, ATC-kopplingar och standardhänvisningar vid provtryckning.
- `modules/crow-pressure-test-module/src/crow_pressure_test/extraction.py` — följ hur programmet extraherar krav ur handlingar.
- `evidence/reference_datasets/berghallen/expected_findings.json` — kontrollera förväntade konflikter, provomfattning och schaktsträngar för Berghällen.
- `docs/10_Passes/PASS_101_FALTFLODE_RONDERING.md` — läs vid ändringar av OVK-appens fältflöde.
