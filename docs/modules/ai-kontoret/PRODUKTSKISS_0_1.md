# AI-kontoret — produktskiss 0.1

Status: idéskiss (Stoffe + Claude, 2026-12-23). Inget byggbeslut; byggstart
är ett separat beslut och inget här får störa Projektkoll-releasen eller
OVK 1.0.

## Tesen

AI-kontoret är **Projektkoll utan bokföringskopplingen**, sålt som
plattform till små installations- och hantverksföretag — med
bokföringsadaptrar (BL, Fortnox, Visma) som addons. Arkitekturen röstade
för detta för länge sedan: Projektkolls grundfilosofi är ordagrant
*"Projektkoll äger verksamheten och godkännandet; bokföringen är en
utbytbar nedströmsmodul"*, och adapter-sömmen finns redan i koden
(mappningslagret framför BL-klienten). Produktifieringen är paketering,
inte omskrivning.

Viktig insikt för portföljen: AI-kontoret är inte ETT av spåren — det är
**paraplyet som säljer summan**. mailroom är motorn, Projektkoll stommen,
adaptrarna addons, D&U/OVK vertikala moduler ovanpå.

## Förmågorna — läge och vässning

Grunderna finns i flera punkter men ingen är komplett som PRODUKT
(Stoffe 2026-12-23: "utvecklingspotential i alla punkter"). Per förmåga:

1. **Läsa, tolka, sortera mail** — ✅ grund: mailroom (klassificering som
   i drift bedömts "slående exakt"), projektmatchning, ÄTA-vakten.
   Vässning till produkt: kundkonfigurerbara kategorier (inte hårdkodade),
   inlärning av kundens egna mönster, flerbrevlådestöd, robust
   Graph-onboarding (app-registrering, admin-consent) som guidat flöde.
2. **Svara på mail** — 🆕 enda genuint nya förmågan. Säker form:
   **AI skapar UTKAST i kundens Outlook (Graph), människan trycker
   skicka** — aldrig autosänt. Samma förslagsprincip som allt annat;
   skillnaden mellan säljbar produkt och skadeståndsrisk. Utkastet byggs
   ur projektkontexten (konversationsloggen) så svaret kan referera
   offert, tidplan, ÄTA-läge.
3. **Läsa, förstå och LÄRA SIG företagets dokument** — 🔶 grund: intag +
   AI-tolkning (fakturor, kvitton, protokoll, mail). Vässning: kundens
   egen kunskapsbas — produktbiblioteks-tänket från crow.du generaliserat
   (mallar, prislistor, standardtexter, tidigare offerter som
   referensmaterial), där varje tolkning både läser ur och skriver till
   basen så systemet blir bättre av användning (Macro-benchmarkens
   delade minne).
4. **Arbeta med uppsatta mallar** — 🔶 grund: KMA-mallarna. Vässning:
   mallmotor som kundens egna dokumentmallar (offert, egenkontroll,
   arbetsorder, intyg) laddas in i och fylls av AI med granskningssteg.
5. **Ta fram offerter och underlag (typ EFS)** — 🔶 designad, obyggd:
   offertmodulen (kravsatt via Zimla/Studioworks-benchmarkarna: BankID-
   signering, glömda kostnader-kalkylen, pipeline ur mailflödet).
6. **Läsa förfrågningsunderlag och prissätta delar** — 🔶 designad,
   obyggd: AMA-pipelinen ur crow.du-skissen (AI extraherar + klassar mot
   AMA-koderna som redan står i underlaget; deterministisk sortering) +
   prislistetrappan. Detta är den förmåga som är svårast att kopiera —
   den kräver branschkunskapen.
7. **Notifikationer: frister, händelser** — ✅ grund: bevakningar,
   Idag-listan, olästflaggor, ÄTA-vakten. Vässning: push/daglig brief
   utanför appen (mail/notis), kundkonfigurerbara trösklar.
8. **Kalenderförslag ur mail** (tillagd 2026-12-24) — ✅ byggd i
   mailroom: konkreta mötes-/besökstider blir preliminära [Förslag]-
   händelser i Outlook-kalendern (behåll = bekräfta, radera = avböj);
   datum gissas aldrig, inbjudningar hoppas över. Vässning till
   produkt: per-kund-kalendrar och konfigurerbara triggerord.

## Affärsmodellen

- **Kärnabonnemang:** intag + tolkning + sortering + bevakning + offert,
  per företag/månad. Ankare: Zimla 1 999 kr/mån för enbart kalkyl/offert;
  Macro 40 USD/plats/mån med AI-kredit inbakad; Marytale (sedd 2026-12-24)
  2 495 kr/mån för enbart MARKNADSFÖRINGSSKALET (hemsida, svarsautomatik,
  omdömen, kampanjer) mot samma målgrupp via Meta-annonser — bär skalet
  2 495 bär motorn minst det. Spann 1 500–2 500 kr/mån är försiktigt.
- **Paketeringslärdom (Marytale):** "allt i ett system, ingen bindningstid,
  30 dagars nöjd-garanti" — friktionen är fienden, inte priset. Målgruppen
  är bränd på avtalssäljare; ingen bindningstid + garanti är billiga
  löften när produkten levererar och avväpnar skepsisen före prisfrågan.
  Adopteras för AI-kontoret.
- **Kanalen är validerad av andras annonsbudgetar:** målgruppen nås
  bevisligen via Meta/Reels (Marytale, Zimla, Yesper, Vyer, Projectra,
  Ventverket, Notario och "Bokföringskit 2027" annonserar alla där — tio
  fynd på samma kanal inräknat Macro, se även Ventverket-benchmarken i
  OVK-produktvisionen); demoformen är Yespers publika exempelsida.
- **Notario (notario.se, sedd 2027-01-01):** "beslut från möten blir
  genomförda" — varje uppgift får ägare och följs upp tills den är klar,
  mötesdata lagras i Stockholm; annonstext "Från mötesbeslut till
  handling". Fristående produkt av exakt AI-kontorets protokollförmåga
  (protokoll → AI-tolkade beslut → bevakningar med frist och push), men
  generisk: uppgifterna landar i ett eget verktyg. AI-kontorets version
  är domänbunden — fakturastopp, ÄTA och frister kopplas till projektet
  och ekonomin, inte till en att-göra-lista. Lärdom: svensk datalagring
  är ett säljargument de leder med (GDPR-kortet) — AI-kontoret
  självhostar redan och kan säga detsamma. Vid det här laget har varje
  delförmåga i skissen en egen Meta-annonserad ensamprodukt
  (mailtolkning: Spiris 3,90 kr/st; styckning: Ventverket;
  protokolluppföljning: Notario; kunskapen: Bokföringskit 199 kr) —
  AI-kontoret säljer helheten där delarna hänger ihop. Marytale är komplement, inte
  konkurrent — de äger före förfrågan (leads, omdömen), AI-kontoret allt
  efter; deras lead landar i vår inkorg (integrationskandidat).
- **Addons: bokföringsadaptrar.** BL finns (reverse-engineerad kunskap
  ingen konkurrent har). Fortnox och Visma är API-arbete — och **Fortnox
  integrationsmarknadsplats är distribution i sig**; varje adapter är
  också ett partnerskapssamtal (BL/Lundify-spåret från
  portföljvärderingen).
- **Positionering mot drakarna och Macro-klassen:** vertikal
  (installations-/hantverksbranschen), svensk bokföringskoppling,
  AMA-/förfrågningsförståelse — det horisontella spelare inte bygger.

## Konkurrensbild och validering: Yesper (yesper.ai, sedd 2026-12-24)

AI-anbudsstöd för svensk bygg som köper Meta-annonser: deras publika
exempelsida visar en mängdavstämning — MF jämförd mot ritningar och
typsektion, "9 av 11 poster inom 2 %", jordschakt 23,7 % och ledningsbädd
19,7 % ÖVER förteckningen — med uppföljningar som "Skriv frågorna till
beställaren" och "Prissätt mängderna i Excel".

Tre slutsatser:

1. **Kategorin valideras.** AI på förfrågningsunderlag för svensk bygg
   marknadsförs nu aktivt — tesen bekräftad, timing rätt ("här är vi
   något på spåret", Stoffe 2026-12-24).
2. **De löser en annan bit och slutar där AI-kontoret börjar.** Yesper
   gör mängdavstämning på RITNINGAR (mät-/bildproblem, anläggning i
   exemplet); vår pipeline är AMA-TEXTklassning och prissättning ur
   beskrivningen, för installation. Deras flöde slutar i "prissätt i
   Excel" — inget system bakom kalkylen. AI-kontoret äger allt efter den
   punkten: offert, signering, projekt, tid, fakturering, bokföring.
   Kollisionsrisk närtid: låg. Bevakas om de breddar till installation.
3. **Demoformen är punkten att ta efter:** en publik "prova"-sida som
   visar ett FÄRDIGT resultat med verkliga avvikelser flaggade — inget
   konto, ingen video, bara beviset. Passar kalkylatorn ("så här mycket
   sparar fläktbytet"), OVK-appen (exempelprotokoll) och AI-kontoret
   (en exempelinkorg sorterad). Deras avvikelselogik bekräftar också
   att AVVIKELSEDETEKTERING ("beskrivningen säger X, verkligheten visar
   Y") är det som säljer, inte tolkningen i sig.

## Två faser: konsult → produkt

Konsultpaketet ("AI-kontoret installerat", 30–60 tkr uppsättning +
månadsförvaltning) och produkten är samma sak i två faser:

1. **Fas 1 (säljbar omgående):** 3–5 pilotkunder betalar uppsättning;
   varje installation standardiserar en bit (Graph-onboarding,
   kategorikonfig, mallimport). Konsultintäkten finansierar
   produktifieringen; kunderna blir referenser.
2. **Fas 2:** standardiserade delar blir självbetjäning; abonnemanget tar
   över som intäkt. Instans-per-kund (container + databas per kund på
   befintlig infra) — kunskaps- och maildata ska aldrig samsas mellan
   kunder.

## Kostnadsdrivarna (ärligheten)

- **Onboardingen, inte AI:n:** Microsoft 365-koppling per kund
  (app-registrering, admin-consent), mallimport, instansuppsättning.
  Fas 1 finns för att nöta ner exakt detta.
- **Support:** mailtolkningsfel är kundens vardag — förslagprincipen
  (allt granskas, inget tystas) är stötdämparen, men förväntningsstyrning
  ingår i säljet.
- **Avtalspaketet** (gemensamt med portföljvärderingen): licens, SLA,
  PUB-avtal, ansvarsförsäkring. AI-kontoret hanterar kundens AFFÄRSDATA —
  säkerhetsprofilen (CF Access-mönstret, instansisolering) är ett
  säljargument som ska synas i materialet.

## Säkerhet som produktegenskap (tillagt 2026-12-23)

Säkerheten är ett säljargument (grundarens IT-säkerhetsprofil +
NIS2-trycket på kundernas kunder) — men bara om löftena är exakta.
Prioriterad hierarki, viktigast först:

1. **Kuvertkryptering av integrationsnycklar.** Det farligaste som lagras
   är kundens Graph-tokens och bokföringsnycklar — applikationskrypterade
   (AES-GCM/libsodium) med nyckel utanför databasen, per instans: en
   databasläcka får inte bli en brevlådeläcka. Billig att bygga, köper
   mest.
2. **Instans per kund som bärande garanti.** Egen databas + egen container
   per kund — begripligare och starkare för köparen än kryptoflaggor.
   Redan vald arkitektur.
3. **Disk- och backupkryptering.** Krypterade volymer + krypterade
   backuper (PBS inbyggt; pg_dump genom age) med återläsningstest.
   Standardhygien — görs, säljs lågmält.
4. **INTE fullständig applikationskryptering av affärsdata** — den dödar
   sökbarhet, matchning och AI-tolkning (produktens värde är att läsa
   datan) och hotet täcks av 1–3. Kund som kräver det får motiveringen,
   inte ett ja som gör produkten obrukbar.
5. **AI-dataflödet deklareras öppet:** kunddata går till Anthropic-API:et
   för tolkning; villkor (ej träning, retention) citeras ur gällande
   avtal — verifieras före säljmaterial, aldrig ur minnet.

6. **MCP-yta som produktegenskap (Vyer-lärdomen, sedd 2026-12-25).** Vyer
   (vyer.com, digital fastighetstvilling) marknadsför "koppla din egen AI
   — ChatGPT, Claude, Copilot, Gemini — via MCP, med organisationens
   behörigheter" som annonserad funktion: första svenska vertikalexemplet.
   För AI-kontoret är instans-per-kund-arkitekturen (punkt 2) en naturlig
   MCP-värd: kundens egen AI mot kundens egen instans, behörigheter ur
   samma modell som UI:t. Inte MVP — men designa API-lagret så att en
   MCP-yta kan läggas på utan ombyggnad, och notera att Vyers formulering
   visar att det går att SÄLJA, inte bara bygga.

Vyer bekräftar också att granskningsgrinden ("inget ändras förrän
användaren godkänner") numera är branschhygien snarare än differentiator —
samma princip som Projektkolls mänskliga grind och punkt 4:s motivering.
Skriv in den i säljmaterialet som självklarhet; sälj på det andra inte
har: bokföringsadaptrarna, AMA-förståelsen och säkerhetsdeklarationen.

**Säkerhetsdeklarationen** som säljartefakt: en sida per kund —
isoleringsmodell, kryptering (1–3), åtkomstmodell (CF Access-mönstret),
backup/återläsning, AI-dataflöde, incidenthantering. D&U-tänket
applicerat på säkerhet: lekmannaläsbar framsida, fackmässig bakom.
Befintlig grund att peka på: JWT-verifierande middleware på varje route,
timing-säkra intagsnycklar, central lagringsnamnsvalidering,
hemlighetshygien verifierad i git-historiken (säkerhetsgenomgången
2026-12-22 i Projektkolls ROADMAP).

## Avgränsningar

- Ingen autosändning av mail (utkast-principen är absolut).
- Ingen egen bokföring — adaptrarna skickar till kundens system; momsen
  och verifikaten är bokföringsprogrammets ansvar.
- Byggstart efter Projektkoll-releasen och OVK 1.0; offertmodulen byggs
  ändå för eget bruk i januari och blir produktens förmåga 5–6 på köpet.
