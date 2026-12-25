# crow.du — Drift- och skötselinstruktioner i två skikt — produktskiss 0.1

Status: idéskiss som underlag för beslut. Arkitekturen är låst i
`docs/adr/ADR-014-du-module-two-layer-operating-instructions.md`; det här
dokumentet skissar produkt, datamodell och MVP-snitt. Inget är byggt.

## Problemet, konkret

- **Åre 720:** en pärm med osorterat papper — rätt dokument går inte att
  hitta när något händer.
- **Brf-styrelsen** (verklig observation): ingen i styrelsen vet hur man
  stänger av värmen, vattnet eller ventilationen, eller när ett fel kan vänta
  till imorgon respektive kräver jour nu.
- **Befintliga tjänster** är byggda för tekniker. Lekmannaskiktet — den som
  faktiskt står i pannrummet klockan 02 — saknas som produkt. Det är luckan.

## Regelverket driver efterfrågan

Kravet är inte påhittat: Boverket (PBL-kunskapsbanken, Brandskyddsreglerna →
Drift- och underhåll) slår fast att drift- och underhållsinstruktioner ska
upprättas så att byggnaden under drift uppfyller byggreglernas krav på
brandskydd — brandskyddsreglerna preciserar PBL:s tekniska egenskapskrav om
säkerhet vid brand. Därtill förväntas ägare och nyttjanderättshavare bedriva
systematiskt brandskyddsarbete (SBA) enligt lagen om skydd mot olyckor — och
i en brf är det STYRELSEN som bär det ansvaret, oftast utan något alls att
luta sig mot. Lekmannaskiktet är alltså inte bara bekvämt: det är precis det
underlag en styrelse behöver för att överhuvudtaget kunna ta sitt
SBA-/förvaltningsansvar. Brandskydd blir en egen instruktionskategori i
modellen (branddörrar, brandgasspjäll, rökluckor, utrymningsvägar) med
kontrollintervall som matar reviewBy-bevakningen.

## Marknaden: stor, obearbetad, och varför den är tunn

Marknaden är inte liten — den är obearbetad. SCB (fastighetstaxeringen
2025): bostadsrättsföreningar är den största ägarkategorin bland
hyreshusenheter med 1 970 mdkr i taxeringsvärde på **28 000
taxeringsenheter**, och brf:er äger 41 % av lägenheterna i flerbostadshus.
Bara HSB-sfären rymmer ca 4 100 föreningar med 35 000 förtroendevalda —
varenda styrelse bär SBA-ansvaret och äger en pärm ingen hittar i. Varje hus
har fått D&U levererat vid varje entreprenad: innehållet finns,
användbarheten har aldrig producerats.

Tre strukturella skäl till att segmentet ändå är obearbetat — tillika
riskerna:

1. **Fel säljare.** De som har innehållet (entreprenörerna) ser D&U som en
   kostnad att bli av med vid slutbesiktning. pbdab/SDF säljer verktyg för
   att producera pärmen billigare — ingen har incitament att göra den läsbar
   efteråt.
2. **Fel köparstorlek.** Stora ägare betjänas av förvaltningssystemen
   (DeDU, Planima m.fl.) med egen driftpersonal. Brf-segmentet är för
   småskaligt för de systemen och olönsamt för konsulter: 28 000 köpare med
   små biljetter bär inte traditionell försäljning.
3. **Produktionskostnaden.** Manuellt skrivna lekmannainstruktioner och
   handscannade pärmar har aldrig burit sitt pris. Det är variabeln AI just
   ändrade — och ingen har hunnit bygga om affären runt det.

Ärlig baksida: tunn marknad betyder obevisad betalningsvilja. Styrelser är
frivilliga, beslutar långsamt och byts ut — säljcykeln per förening är seg.
Svaret är distributionen: ingen kallförsäljning mot 28 000 föreningar, utan
försäljning till dem vi redan står i fläktrummet hos (OVK vart 3:e/6:e år +
SBA tvingar fram kontakten). Räkneexempel: 50 föreningar à 10 000 kr/år i
prenumeration = 0,5 Mkr återkommande med nära noll marginalkostnad — 0,2 %
penetration av 28 000 kandidater. Piloten hos LIA-handledarens brf testar
betalningsviljan gratis.

## Branschstandarden ger fackmannaskiktet gratis struktur

Svensk Byggtjänsts handbok om D&U-instruktioner sätter branschstandarden:
numrerad flikstruktur per disciplin (bygg, rör, luft, el, styr) med tre
grupper per disciplin — 1 Orientering (om instruktionen, översikter,
säkerhet, drift/funktion), 2 Förteckningar (kontakter, skötselrutiner,
utrustning, ventiler/spjäll), 3 Dokument (protokoll, produktblad,
ritningar/scheman). Leverans digitalt som låsta PDF:er med entydiga namn,
produktdokument under AMA-koder, ansvar enligt AB 04/ABT 06.

Två slutsatser för `crow.du`:

1. **Fackmannaskiktet renderar MOT denna struktur.** Då är handlingen
   upphandlingsbar och besiktningsbar som kontraktsleverabel — ingen kund ska
   behöva välja mellan "följer branschstandard" och "är användbar".
   Datamodellen (system → komponent → instruktion + dokumentreferenser)
   mappar rakt på flikgrupperna; strukturen är en exportvy, inte modellen.
2. **Standarden bekräftar luckan uttryckligen:** boken förutsätter utbildad
   driftpersonal och "behöver inte lära ut förvaltning". Dess enda eftergift
   åt akutläget är en "läsanvisning" — det personalen måste kunna i ett
   nödläge utan tillgång till dokumentet. Lekmannaskiktet är den
   läsanvisningen industrialiserad: strukturerad, bildsatt, QR-nåbar vid
   komponenten och skriven för någon som ALDRIG fått muntlig överlämning.

## Konkurrenslandskapet

Den tjänst branschen faktiskt använder (de som använder någon) är
Produktblad Direkt AB (pbdab.nu): ett program där ENTREPRENÖREN producerar
pärmen — driftkort, underhållsbeskrivningar, checklistor, komponent-
förteckningar, protokoll (provtryckning, injustering, luftflöden) — som
papper/PDF, med ett digitalt läge som i praktiken är en sökfunktion med
nedladdningsbar produktdokumentation. Målgruppen är installatören som ska
LÄMNA ÖVER en pärm, inte människan som ska ANVÄNDA den. Det bekräftar luckan
från två håll: dokumentcentrerat i stället för anläggningscentrerat (ADR-012
ger oss byggnadsobjekten), och inget lekmannaskikt alls. Samma mönster hos SDF
(sdfab.se, modul i deras branschaffärssystem för kyla/VVS/vent): pärmmetafor
med flikar och mallar (15/20 flikar), driftkort, komponent- och rutinlistor,
PDF-utskrift till pärm/USB — målgruppen är entreprenören som LEVERERAR
manualen; slutanvändaren (förvaltare, boende, styrelse) beskrivs inte alls,
och varken QR eller mobilanpassning nämns. Två etablerade aktörer, samma
blinda fläck. pbdab:s/SDF:s dokumentproduktion är dessutom det `crow.du`
INTE ska tävla med i första steget — fackhandlingen finns ofta redan; det
osålda är att göra den användbar vid komponenten och begriplig för styrelsen.

En tredje aktör ringar in luckan från förvaltarhållet: Vyer (Vyer
Technologies AB, vyer.com, hittad via Meta-annons dec 2026) bygger en
"digital tvilling" av fastigheten — ritningar, installationer, historik
kopplade till platser, officiell kartdata (3 miljoner fastighetsgränser,
9 miljoner byggnader) — med AI som svarar på frågor i klartext mot
byggnadens data, strukturerar foton/PDF/Excel till rum och installationer
(användaren bekräftar före sparande), tolkar gränsdragningslistor och
föreslår underhållsprioritering. Målgruppen är professionell förvaltning,
inte brf-styrelsen; Vyer ÄTER befintliga dokument men FÖRFATTAR ingen
D&U-handling vid entreprenadöverlämningen, och något lekmannaskikt finns
inte. Tre lärdomar: (1) luckan står kvar — författarpipelinen ur anbudet
och QR-lekmannavyn är obesatta även av den modernaste aktören; (2) Vyers
"inget ändras förrän användaren godkänner" visar att granskningsgrinden
blivit branschhygien, inte differentiator — skriv in den i säljmaterialet
men sälj inte på den; (3) Vyer marknadsför MCP-koppling (kundens egen AI
mot plattformen, med organisationens behörigheter) som produktegenskap —
första svenska proptech-exemplet, och ett spår för crow-plattformen.

## Produktidén i en mening

Samma anläggningsdata, två vyer: den fackmässiga D&U-handlingen för tekniker
bakom inloggning, och en lekmannavy — skanna QR-dekalen vid aggregatet och få
"gör så här, gör INTE så här, ring nu / ring imorgon" — utan inloggning, plus
tryckbara PDF:er av båda (pärmen dör aldrig; den osökbara pärmen ska dö).

## Datamodell (skiss)

Instruktioner hänger på byggnadsgrafens objekt (ADR-012), aldrig som lösa
dokument:

```
Fastighet (kundnivå, delas med OVK-modulen)
└── Byggnad
    └── TeknisktSystem  (värme, tappvatten, ventilation, el, avlopp …)
        └── Komponent   (aggregat LA01, UC-1, huvudavstängning vatten …)
            ├── Instruktion
            │   ├── professional   (fackmässigt innehåll: handlingsreferenser,
            │   │                   apparatdata, injusteringsvärden, intervall)
            │   └── layman         (steg-för-steg med foton, gör/gör-inte,
            │   │                   ring-nu/ring-imorgon, max läsnivå lekman)
            │   └── reviewBy       (bäst-före-datum: inaktuell publicerad
            │                       instruktion vid en QR är värre än papper)
            ├── QR-dekal           (token → lekmannavyn, OVK-modulens
            │                       QR/checksummemönster återanvänds)
            └── Dokumentreferenser (relationshandlingar, protokoll — arkivet
                                    som idag ligger i pärmen, nu sökbart)
Kontaktstege per fastighet: jour → förvaltare → entreprenör, med nummer och
"när ringer man vem" — lekmannavyns viktigaste enskilda innehåll.
```

## De två vyerna

| | Lekman | Fackman |
|---|---|---|
| Åtkomst | QR-skanning, ingen inloggning | Backbone-auth (ADR-011) |
| Innehåll | Steg-för-steg, foton, stora knappar, kontaktstege, enkel felsökning ("låter det så här → …") | Komplett D&U: AMA-struktur, apparatlistor, injusteringsprotokoll, relationshandlingar |
| Print | Trapphus-/pannrumsanslag + tunn pärm | Fullständig handling |
| Säkerhetskritiska moment (stäng värme/vatten/ventilation/el) | **Obligatoriska** — konformanskontroll vägrar publicera utan dem | Referens |

## Författarpipelinen: förfrågningsunderlaget är råvaran

Författarkostnaden är tvåskiktsmodellens största risk — och lösningen ligger
i att underlaget redan finns när projektet BÖRJAR. En förfrågan bär konsultens
föreskrivna handlingar: teknisk beskrivning i AMA-struktur, rambeskrivningar,
apparat- och funktionskrav. Pipelinen:

1. **Importera** förfrågningsunderlagets tekniska beskrivning (PDF).
2. **AI extraherar** det D&U-relevanta — system, komponenter, föreskrivna
   produkter, skötsel- och funktionskrav — och **klassar mot AMA-koderna**,
   som redan står i underlaget. Sorteringen är alltså deterministisk
   ("givna regler och strukturer"): AI:n plockar och klassar, strukturen
   (flikindelningen ur branschstandarden) följer av koden, inte av tycke.
3. Ut kommer ett **D&U-skelett som förslag** (etablerade principen: AI
   föreslår, fackman granskar) som sedan fylls på under entreprenaden —
   relationshandlingar, injusteringsprotokoll, verkliga produktval där
   beskrivningen angav "eller likvärdigt".

Effekten: D&U-handlingen börjar byggas vid ANBUDET ur det konsulten
föreskrivit, i stället för att panikproduceras veckan före slutbesiktning —
och avvikelser mot föreskrivet blir synliga på köpet (beskrivningen säger X,
relationen visar Y). Samma förslagsprincip för lekmannaskiktet: AI utkastar
det ur fackinnehållet, fackman granskar och publicerar. Misslyckad
AI-tolkning blockerar aldrig manuellt författande.

## Produktbiblioteket och retrofit-pipelinen

Två insikter som tillsammans är modulens vallgrav:

**Produktbiblioteket — fyll på en gång, återanvänd överallt.** Ett
produktblad för ett FTX-aggregat är identiskt i varje projekt det sitter i.
Biblioteket är därför ETT, delat över alla kunder och anläggningar, nycklat
på branschens befintliga identiteter — RSK-nummer (VVS), E-nummer (el) —
plus fabrikat/modell. AI extraherar skötselkrav, intervall och apparatdata
ur bladet EN gång; varje anläggning refererar biblioteksposten i stället för
att bära en egen kopia. Första handlingen är dyr, tionde är montering.
Krav som följer:

- **Versionering:** en levererad handling fryses som den levererades. När
  leverantören reviderar ett produktblad blir det ett uppdateringsförslag på
  berörda anläggningar, aldrig en tyst ändring av något som är utlämnat.
- **Självmatning:** förfrågningsimporten (avsnittet ovan) och protokoll-/
  mailpipelinerna nämner produkter — varje tolkning som identifierar en
  produkt berikar biblioteket utan extra arbete.

**Retrofit — konkurrenternas prisgolv, vår marginal.** Det dyra i befintliga
system är att scanna in gamla underlag vid onboarding. Men merparten av en
gammal pärm är produktblad som redan finns digitalt: pipelinen fotar sida
för sida, AI identifierar "detta är produktblad för X" och länkar
bibliotekets RENA exemplar i stället för att bevara den gula kopian. Det som
faktiskt bevaras som scan är minoriteten — injusteringsprotokoll,
relationshandlingar, intyg, det genuint unika. Samma dokumentpipeline-mönster
som redan är byggt tre gånger (kvitton, protokoll, projektmail).

Prissättningsdraget det öppnar: när digitaliseringen är konkurrentens
konsulttimmar men vår marginalkostnad kan retrofiten GES BORT vid tecknad
prenumeration ("vi digitaliserar er pärm utan kostnad när ni tecknar
årsavtalet") — omöjligt att matcha för den som scannar för hand. Och varje
uppäten pärm gör biblioteket fetare, så nästa retrofit blir ännu billigare:
vallgraven växer av användningen, som leverantörshistoriken i Projektkolls
ommatchning.

## Affären

- **Beställare:** brf:er och fastighetsägare — samma kundbas som OVK;
  OVK-besöket är säljtillfället.
- **Intäkt:** upprättande (projektleverabel) + årlig genomgång
  (prenumeration; reviewBy-datumen driver den naturligt).
- **Projektkoll-gränsen:** publicerad handling exporteras som dokument till
  det levererande projektet; fakturering och prenumeration bor i Projektkoll.
  Envägs, tunt.
- **Pilotkandidater:** LIA-handledarens brf (styrelseperspektivet på riktigt)
  och Åre 720/LA01 (pärmen som ska ersättas; ombyggnaden ger färskt underlag).

## MVP-snitt (förslag, i ordning)

1. **Datamodell + författarvy** för EN fastighet: system, komponenter,
   instruktioner i två skikt, kontaktstege. Ingen AI, ingen QR.
2. **Lekmanna-PDF:n** — anslaget och den tunna pärmen. Print före app:
   värdet går att sälja och testa hos piloten utan inloggningar.
3. **QR + publik lekmannavy** (läsbar utan inloggning; hotmodell för den
   publika ytan enligt ADR-014 först).
4. **Fackmannavyn + dokumentarkivet** (pärmen digitaliserad och sökbar).
5. **AI-import av förfrågningsunderlag** (extrahera + AMA-klassa →
   D&U-skelett som förslag) och **AI-utkast av lekmannaskiktet** ur
   fackinnehållet. Produktbiblioteket börjar som enkel tabell redan i
   steg 1 (RSK-/E-nummer, fabrikat, modell, länkat produktblad) — det är
   datamodell, inte AI, och allt senare bygger på att det finns.
6. **Retrofit-pipelinen** (fota pärmen → AI klassar → kända produktblad
   länkas ur biblioteket, unika dokument bevaras som scan) — säljdraget
   "gratis digitalisering vid prenumeration".
7. **Projektkoll-exporten** + reviewBy-bevakningen.

Steg 1–2 räcker för pilotfeedback från en styrelse. Allt efter 2 bygger på
verklig användning, inte antaganden.

## Öppna perspektiv inför byggbeslutet

Spånlista från idéfasen (2026-12-21) — inget av detta är beslutat, men varje
punkt ska ha ett medvetet svar innan byggstart. I fallande allvarlighetsgrad:

1. **Ansvarsfrågan.** Den som publicerar "stäng av vattnet så här" är
   instruktionsutgivare, inte entreprenör — ett annat ansvar än
   AB 04/ABT 06-världen, och entreprenadförsäkringen täcker knappast
   publikations-/rådgivningsfel (konsultansvarsförsäkring behöver utredas).
   Produktkonsekvenser: en **farlighetsgräns** i lekmannaskiktet (moment en
   lekman aldrig instrueras till — gas, el bortom huvudbrytaren — där
   instruktionen är "rör inte, ring"); avtalsvillkor att instruktionen
   gäller anläggningen som den var vid senaste genomgången (ombyggnad utan
   avisering är kundens avvikelse); spårbar granskning (vem godkände, när)
   som juridisk sköld för AI-utkasten.
2. **Instruktionerna är i sig en angreppsyta.** En publik vy som berättar
   hur ett hus stängs av är också en sabotagemanual. Fysisk QR-placering är
   en behörighetsmodell: dekalen i låsta utrymmen (UC, fläktrum) får säga
   mer än trapphusanslaget; inget ska vara googlebart (tokens omöjliga att
   räkna upp). Kontaktstegen är personuppgifter på en oautentiserad yta —
   GDPR in i hotmodellen, inte bara enumeration/rate limiting. Att
   produkten är byggd av en IT-säkerhetsmänniska är samtidigt ett
   säljargument konkurrenterna saknar.
3. **Vems är husets handling?** Huset har fler discipliner än vent; när
   el-entreprenören byter central blir handlingen delvis inaktuell.
   Strategiskt vägval: ventilationsentreprenörens D&U, eller FASTIGHETENS
   D&U-värd dit andra entreprenörer bjuds in att lägga sina delar (gratis
   innehållsproducenter, växande inlåsning — men kräver behörighet per
   disciplin och gör oss till plattform)? Medvetet beslut, inte glidning.
   Vyer (se Konkurrenslandskapet) skärper frågan: har förvaltaren redan en
   digital tvilling är EXPORTERBARHET dit (strukturerad data, inte bara
   PDF) värd mer än en egen läsapp — D&U-handlingen som matar förvaltarens
   system blir ett säljargument i stället för en kanalkonflikt.
4. **Förvaltarna — kanal eller konkurrent?** SBC/HSB teknisk förvaltning
   sitter redan vid styrelsens bord. White label till förvaltare skalar
   förbi den sega styrelseförsäljningen; OVK-kanalen är rätt för piloten,
   men svaret på "28 000 föreningar, seg säljcykel" heter sannolikt
   partner, inte egen säljkår.
5. **Exit-garantin som säljargument.** Styrelser är brända av inlåsning:
   "ni äger er handling — fullständig PDF-export när som helst, även om ni
   lämnar oss" kostar inget (print är redan förstklassig) och avväpnar
   köpbeslutets största invändning. På prislistan, inte i finstilta.
6. **Två onämnda segment.** *Nyproduktion:* byggherrar köper redan
   "bopärmar" per lägenhet — bevisad betalningsvilja för lekmannaskiktet en
   nivå ner (säkringar, vattenlås, spiskåpefilter; en QR per lägenhet,
   samma datamodell). *Försäkringar:* vattenskador kostar bolagen miljarder
   och skadeförebyggande dokumentation är deras språk — långskott som
   partner, gratis som säljargument mot styrelsen redan nu.
7. **Sekvenseringen.** Detta är produkt fem i kön (Projektkoll-releasen,
   OVK 1.0, plattformen, mailroom). Byggstart är ett separat beslut
   (ADR-014) och det enda före OVK 1.0 är piloten som inte kostar kod:
   fråga pilotstyrelsen om pris och visa en handgjord lekmanna-PDF för ETT
   hus. Säger de ja är resten värt att bygga.

## Medvetet utanför (ADR-014 Out of scope)

Felanmälan/ärenden, ronderingar, full förvaltning (DeDU/Planima-territorium),
sensorer/BMS/DUC, larm. `crow.du` dokumenterar hur man agerar — den skickar
inte ut folk.

## Källor

- Boverket, PBL-kunskapsbanken: Brandskyddsreglerna → Drift- och underhåll
  (D&U-instruktioner ska upprättas så att brandskyddskraven uppfylls under
  drift; preciserar PBL:s tekniska egenskapskrav).
- Svensk Byggtjänst: *Drift- och underhållsinstruktioner* (provläskapitel,
  byggtjanst.se) — flikstruktur, leveransform, AB 04/ABT 06, läsanvisning.
- Produktblad Direkt AB (pbdab.nu) — den etablerade tjänsten; entreprenörs-
  verktyg för pärmproduktion, inget lekmannaskikt.
- SDF (sdfab.se, Funktioner → Manualer) — DU-modul i branschaffärssystem;
  flikmallar, rutinlistor, PDF/pärm/USB; entreprenören är användaren,
  slutläsaren beskrivs inte.
- Vyer (vyer.com/sv/produkt/ai) — digital fastighetstvilling med AI-frågor,
  dokumentstrukturering med bekräftelsegrind, gränsdragningstolkning och
  MCP-koppling; förvaltarsidan, ingen D&U-författning, inget lekmannaskikt.
- SCB: Fastighetstaxeringar 2025 (statistiknyhet 2026-02-19, brf största
  ägarkategorin, 28 000 taxeringsenheter, 1 970 mdkr) och Bostadsbeståndet
  2025-12-31 (brf äger 41 % av lägenheterna i flerbostadshus); HSB,
  Sveriges bostadsrättsbarometer 2026 (ca 4 100 föreningar, 35 000
  förtroendevalda i HSB-sfären).
