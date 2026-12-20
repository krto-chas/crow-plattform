# Provtryckning av ventilationskanaler

Avstämd 2026-12-21. Använd för kravgranskning, provplan, kalkyl, fältprotokoll och kontroll av CROW:s beräkning. Avgränsa till luftläckage i ventilationskanaler. Håll hållfasthetsprov, klimatskal, aggregathöljen och brandklassning separata.

## 1. Läs ut projektkraven

Läs kontraktets handlingar i avtalad rangordning. Kontrollera teknisk beskrivning, åberopad AMA-utgåva, kravtabeller, ritningar, ändrings-PM och kontrollplan. Spara kod, sida, revision och ordalydelse för varje styrande krav.

| Uppgift | Fråga som ska besvaras före prov |
|---|---|
| Provobjekt | Vilket hus, trapphus, system, medium, schakt, plan och vilken sträcka? |
| Kravgrupp | Cirkulär, rektangulär, imkanal, platsbyggd del eller annan avgränsning? Vilka komponenter ingår? |
| Täthetsklass | Vilken klass gäller för just denna del? Är den angiven som A–D eller ATC? |
| Provtryck | Vilket differenstryck i Pa, vilken riktning, vilka trycksteg och vilken tolerans? |
| Omfattning | Hur stort urval, av vilken totalmängd, per vilken grupp och vem väljer provdelarna? |
| Metod | Vilken standardutgåva, stabilisering, avläsningstid, korrigering, mätosäkerhet och beslutsregel gäller? |
| Avvikelse | Vad krävs vid underkänt resultat beträffande åtgärd, omprov och utökat urval? |

**Konflikter.** Visa båda källorna. Utred rangordning och begär dokumenterat besked om frågan kvarstår. Använd varken högsta klass eller 400 Pa som automatisk standardinställning. Märk en eventuell alternativkalkyl med förutsättning.

**Berghällen som testfall.** I CROW:s referensdata anger QL klass B för rektangulära kanaler medan kravtabellen anger C. Testet förväntar C och bevarad konflikt. Schakt och platsbyggda delar har 100 % omfattning, cirkulära och rektangulära 10 %. Håll aggregathöljets L2 separat. För över dessa uppgifter till andra projekt endast om deras egna handlingar ger stöd.

## 2. Avgränsa och beräkna mantelyta

1. Ge varje provdel ett ID. Markera gränser på ritning med anslutningspunkt, tätningar, förgreningar och inkluderade komponenter. Ange om donlådor, spjäll, rensluckor, ljuddämpare och flexibla anslutningar ingår.
2. Dela upp delen i spårbara delsträckor. Följ stigare mellan verkliga anslutningshöjder. Kontrollera avstick och horisontella förskjutningar. Undvik att räkna samma stam på flera plan.
3. Räkna på kanalens mantelyta enligt åberopad metod. Räkna om mm till m. Använd för raka kanaler med konstant dimension följande geometri.

| Kanal | Mantelyta S i m² | Exempel |
|---|---|---|
| Cirkulär | π × D × L | Ø315 mm, 10 m → 9,896 m² |
| Rektangulär | 2 × (B + H) × L | 600 × 400 mm, 10 m → 20,000 m² |

4. Hämta regler för böjar, T-stycken, övergångar, komponenter och eventuell avräkning från tillämplig mätstandard. Lista saknade areor och uppskattningar. Använd aldrig golvarea eller kanalens fria tvärsnittsarea som mantelyta.
5. Räkna hela kanalens omkrets för en sluten rektangulär plåtkanal även när bara tre sidor brandisoleras. Utred separat om byggnadsdelen själv utgör kanalvägg.
6. Håll isär delsträckor med olika krav. Ett gemensamt läckflöde avslöjar inte hur mycket respektive gren läcker. Dela provet eller begär en fastställd metod för blandade klasser.

## 3. Planera urval och kostnad

Beräkna täckning per kravgrupp som 100 × unik giltigt provad mängd / total mängd. Använd samma enhet i båda leden. Redovisa godkänd mängd separat. Räkna en omprovad sträcka en gång i täckningen och varje faktiskt prov i kostnaden.

**Exempel.** Om kravet är 10 % av 240 m² ska minst 24 m² provas. En godkänd provdel om 20 m² täcker 8,33 %. Minst 4 m² återstår. Välj en praktiskt avgränsningsbar del som når kravet. Om kravet gäller antal strängar behöver urvalet i stället baseras på antal.

Kalkylera etablering, ritningsarbete, åtkomst, proppning, storlek och antal öppningar, inkopplingar, trycksteg, väntetid, mätning, återställning, resor samt protokoll. Specificera separat vem som tätar läckor, möjliggör åtkomst och bekostar omprov. En sträng kan kräva flera uppställningar.

## 4. Fältkontroll

- **Före start.** Samordna driftstopp och återstart. Kontrollera riskbedömning, säkring mot oavsiktlig start, svagaste komponentens tillåtna över- och undertryck samt att tätningar är säkrade. Avbryt vid oklar tryckgräns, rörelse eller deformation.
- **Utrustning.** Registrera fabrikat, modell, serienummer, kalibrering, mätområde och vald mätinsats. Kontrollera nollpunkt, slangar, provriggens egen täthet och att förväntat läckflöde ligger inom mätområdet. Följ instrumentets manual.
- **Avgränsning.** Kontrollera öppna avstick, mätuttag, proppar och luckor. Dokumentera tillfälliga tätningar. Täta inte bort ett läckage som ska ingå i provet. Kontrollera trycket i själva provdelen.
- **Mätning.** Följ fastställd metod för trycksättning, stabilisering och avläsning. Logga börtryck och faktiskt tryck med tecken, tid, flöde, enheter och relevanta omgivningsdata. Spara råvärde och eventuell korrigering med orsak. Kontrollera om instrumentet redan korrigerat värdet.
- **Ogiltigt prov.** Om trycket inte kan hållas, mätområdet överskrids eller provgränsen är oklar, registrera orsaken. Sätt aldrig ett värde under mätgränsen till noll. Särskilj mätproblem från konstaterad otäthet.
- **Avslut.** Tryckavlasta innan avstängningar tas bort. Stäm av samtliga proppar, återställ spjäll, mätuttag, luckor och driftläge. Dokumentera återställningen.

## 5. Räkna och bedöm läckflödet

Använd följande modell för CROW:s A–D-klasser när projektets metod stöder den. Välj beräkningstryck enligt provmetoden och spara både föreskrivet och uppmätt tryck. Jämför bara värden som avser samma tryck och provdel.

| Klass | CROW:s motsvarighet | Faktor c för Pa, m² och l/s |
|---|---|---|
| A | ATC 6 | 0,027 |
| B | ATC 5 | 0,009 |
| C | ATC 4 | 0,003 |
| D | ATC 3 | 0,001 |

Tabellen är en avskrift av `tathetsprovning_lexikon.json`. Ändra JSON-filen först och uppdatera sedan avskriften.

- Specifikt tillåtet läckflöde i l/(s·m²) är `f_max = c × abs(p)^0,65`.
- Totalt tillåtet läckflöde i l/s är `q_max = f_max × S`. Uppmätt specifikt läckflöde är `q_mätt / S`.
- Omvandla m³/h till l/s genom division med 3,6. Multiplicera m³/s med 1 000 för l/s. Kontrollera att instrumentvärdet inte redan är dividerat med arean.
- Behåll tecknet på differenstrycket. Använd absolutbelopp i potensberäkningen. Ett prov i ena riktningen ersätter inte ett föreskrivet prov i den andra.
- Kräv positiv area, tryck skilt från noll, känd klass och giltigt flödesvärde. Ersätt aldrig en okänd ATC-klass med närmaste A–D-klass.
- Vid enkel gränsjämförelse ligger provet inom gränsen om `q_mätt ≤ q_max`. Tillämpa föreskriven beslutsregel för mätosäkerhet. Visa osäkra gränsfall för granskning. Gör inga egna toleranstillägg.

### Kontrollfall för CROW

För 20 m², klass C och −400 Pa blir f_max cirka 0,147387 l/(s·m²) och q_max 2,947747 l/s. Vid +400 Pa blir beräkningsgränsen densamma. Trycket är ett räkneexempel.

| Mätning | Bedömning med enkel gränsjämförelse |
|---|---|
| 9,72 m³/h | 2,70 l/s. Inom gränsen, 91,6 % av tillåtet läckflöde. |
| 2,95 l/s | Över gränsen trots att gränsvärdet också visas som 2,95 med två decimaler. |
| 0 Pa eller 0 m² | Ogiltiga beräkningsdata. Inget utlåtande. |

## 6. Leverera protokoll och avvikelser

Skapa en rad per provdel, trycksteg och försök. Länka ritningsmarkering, areaunderlag, kravkälla, instrument, datum och utförare. Redovisa klass, provtryck, faktiskt tryck, mantelyta, uppmätt och tillåtet flöde, beslutsregel samt resultat.

Redovisa separat **provresultat** (inom gräns, över gräns, ej bedömbart), **omfattning** (uppfylld, återstår, okänd) och **återställning** (bekräftad eller öppen). Vid läckage, kontrollera först provgränser och rigg. Dokumentera därefter lokaliserat fel, åtgärd och omprov med nytt försöks-ID länkat till originalet. Behåll även underkända försök.

## Källor och kod

- [SIS, SS-EN 12237](https://www.sis.se/produkter/byggnadsmaterial-och-byggnader/bygginstallationer/ventilation-och-luftkonditionering/ssen12237/) för cirkulär plåt och [SS-EN 1507](https://www.sis.se/produkter/byggnadsmaterial-och-byggnader/bygginstallationer/ventilation-och-luftkonditionering/ssen15072006/) för rektangulär plåt.
- [SIS, SS-EN 14239](https://www.sis.se/produkter/byggnadsmaterial-och-byggnader/bygginstallationer/ventilation-och-luftkonditionering/ssen142392004/) för mantelyta. Kontrollera kontraktets utgåvor och fulltext för exakta metodkrav. SIS-länkarna avser katalogposter.
- [AIVC, Ductwork airtightness](https://www.aivc.org/sites/default/files/members_area/medias/pdf/VIP/VIP01.Ductwork.pdf) för läckagemodellen och [TSI PANDA, bilaga C](https://tsi.com/getmedia/87ae1737-17d4-46de-ad28-69daa30633c9/PANDA_Light_PAN341_Mnl_6006694%3Fext%3D.pdf#page=35) för exempel på provuppställning.
- Läs `modules/crow-pressure-test-module/src/crow_pressure_test/knowledge.py` och `tathetsprovning_lexikon.json` i samma mapp. Funktionen `allowed_leakage_flow` returnerar totalt l/s avrundat till sex decimaler. Undvik ytterligare avrundning före jämförelse.
- Kontrollera `modules/crow-pressure-test-module/tests/test_pressure_test_knowledge.py` vid kodändring och `evidence/reference_datasets/berghallen/expected_findings.json` vid regressionstest av Berghällen.
