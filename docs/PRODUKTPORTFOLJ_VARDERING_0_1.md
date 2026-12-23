# Produktportföljen som tillgång — värdering 0.1

Status: diskussionsunderlag (Stoffe + Claude, 2026-12-23). Syftet är att
värdera portföljen som FRAMTIDA INTÄKTSKÄLLA i CROW AB, bortsett från egen
nytta — för revisor, bank eller partner den dag det behövs, och som grund
för vad som byggs härnäst. Siffror är resonerade intervall, inte prognoser.

## Stoffes målbild (styr prioriteringen)

**Skalbar sidoinkomst utan att lämna kontoret**: självbetjäning hela vägen
(prova → betala → onboarda utan samtal), låg marginalkostnad per kund, så
att intäkten finansierar fortsatt utveckling av idéerna. Tjänster som
kräver fältnärvaro eller säljer timmar är bra affärer men fel SORTS intäkt
för detta mål — de listas separat.

## Portföljen, rangordnad genom passiv-linsen

### 1. OVK-appen (crow.ovk) — mest sannolika licensintäkten

Lagdriven nisch (OVK är obligatorisk), tydlig köpargrupp (certifierade
funktionskontrollanter, ventilationsfirmor med besiktningsben), inga
moderna verktyg i segmentet, och produkten är byggd av en användare —
fältflödet (två varv, QR/checksumma, UTKAST-vattenstämpel) löser verkliga
problem. Drakarna bryr sig inte om en så smal vertikal: det är skyddet.

- **Modell:** självbetjänings-SaaS — per inspektör/månad (500–800 kr)
  eller per besiktning. Onboarding via produktens egen dokumentation
  (D&U-tänket tillämpat på egen produkt), betalning med kort, support via
  mail.
- **Räkneexempel:** 30–50 betalande inspektörer ≈ 200–500 tkr/år
  återkommande, låg supportbörda.
- **Krävs:** självbetjäningsmaskineriet (betalning, licens, onboarding),
  avtalspaketet (nedan). Ansvarsnot: intyget är inspektörens — appen är
  verktyg, inte ansvarig part. Hålls så i avtalen.

### 2. Besparingskalkylatorn — minst att bygga, nästan helt passiv

LCC-/återbetalningskalkyl för fläktbyten och ventilationsåtgärder (kärnan
= EFS-offertens besparingskalkyl, satt i system), såld till ANDRA
ventfirmor så att deras offerter säljer bättre — inte för egna
entreprenader. Energipriser och EPBD/energideklarationskrav driver
efterfrågan hos deras kunder.

- **Modell:** liten SaaS, 300–500 kr/mån, självbetjäning, nära noll
  support.
- **Poäng utöver pengarna:** perfekt första övning i
  självbetjäningsmaskineriet (Stripe, licensnyckel, dokumentation) som
  OVK-appen sedan återanvänder.

### 3. D&U-modulen (crow.du) — högsta taket, måste byggas först

Hela analysen i ADR-014 + PRODUKTSKISS_0_1: 28 000 brf-taxeringsenheter,
bevisad betalningsvilja för digitala verktyg, konkurrenter som missar
slutläsaren. Genom passiv-linsen är slutläget starkt: **white label till
förvaltare** (de säljer, föreningen betalar per fastighet och månad) och
retrofit som självbetjäning ("fota pärmen själva, AI sorterar").

- **Sannolikhet obevisad** (pilot krävs), **tak störst** —
  sexsiffrigt–sjusiffrigt årligt om white label-kanalen landar.

### 4. Projektkoll (inkl. tidredovisningen) — värdefull, men inte passiv

Horisontellt mot Fortnox/Visma/Bokio/Zimla: nej. Nischad som
"installationsentreprenörens verksamhetssystem med BL-bokföring och
AI-intag" finns en smal väg (branschkollegor, 10–30 licenser à 20–30
tkr/år; Zimla-ankaret: målgruppen betalar ~24 tkr/år för mindre). Men
bokföring åt andra = support, ansvar, PUB-avtal — **motsatsen till
passiv**. Säljs externt bara om **BL/Lundify-partnerskap** gör
distribution och support till någon annans problem; BL-API-kunskapen
(reverse-engineerad utöver dokumentationen) är förhandlingskortet.
Tidredovisningen separat: kommoditiserad massmarknad, säljs aldrig ensam.

### 5. mailroom — multiplikator, inte tillgång

För personlig för att säljas ensam (Graph-koppling, egna kategorier). Som
FUNKTION i Projektkoll-licensen ("AI-brevlåda som sorterar fakturor,
protokoll och projektmail") är den kanske sviternas starkaste enskilda
säljargument. Värderas som multiplikator på #4.

### 6. SecAssess — option, inte tillgång

Rätt marknad på pappret (SME-säkerhet, NIS2) men trångt GRC-fält, vilande
produkt, kanal saknas. Omvärderas om GRC-spåret på LIA:n öppnar kanalen.

### 7. Mallpaketet — litet men passivt från dag ett

KMA-mallar, egenkontroller, D&U-mallar för ventilationsentreprenörer som
digitala engångsköp (2–5 tkr, webshop). Löjligt litet mot övriga — men
100 % passivt, byggt ur innehåll som redan finns, och branschen köper
bevisligen mallar dyrt (jfr Byggtjänst).

## Paraplyet: AI-kontoret (tillagt 2026-12-23)

Portföljens delar är inte separata produkter utan ETT erbjudande:
**AI-kontoret** = Projektkoll utan bokföringskopplingen, sålt till små
installations-/hantverksföretag med bokföringsadaptrar (BL, Fortnox,
Visma) som addons — mailroom är motorn, Projektkoll stommen, D&U/OVK
vertikala moduler ovanpå. Arkitekturen förutsåg det: "bokföringen är en
utbytbar nedströmsmodul" är produkttesen. Två faser: konsultpaketet
("AI-kontoret installerat", 30–60 tkr + månadsförvaltning, 3–5
pilotkunder) finansierar produktifieringen; abonnemanget (1 500–2 500
kr/mån + adaptrar) tar över som skalbar intäkt. Full skiss:
`docs/modules/ai-kontoret/PRODUKTSKISS_0_1.md`. Detta justerar
rekommendationen: kalkylatorn och OVK-appen förblir de första PASSIVA
intäkterna, men AI-kontoret är det samlade tillgångsvärdet och namnet
utåt.

## Spår som tjänar pengar men kräver Stoffe (fel sorts intäkt för målet)

Dokumenterade för att de delar kundbas och säljtillfällen med portföljen —
inte för att de är passiva:

- **OT-säkerhetsbesiktning av fastigheter.** Styr/DUC/BMS är notoriskt
  osäkra; NIS2 och försäkringskrav driver; nästan ingen kan både
  VVS och IT-säkerhet. Paketeras som BESIKTNING (format kunden förstår):
  fast pris 15–40 tkr/fastighet, protokoll + åtgärdslista, uppföljning som
  prenumeration. Djupaste vallgraven i hela listan; ger SecAssess ett
  verkligt användningsfall; gifter sig med OVK-besöket. Kräver
  fältnärvaro.
- **"AI-kontoret installerat" (fas 1 av paraplyet ovan).** Paketerad
  konsulttjänst (uppsättning 30–60 tkr + månadsförvaltning) — snabbaste
  faktiska kassaflödet, säljbart omgående; varje installation
  standardiserar en bit av produkten och kunden blir referens.
- **Energieffektivisering som entreprenad.** Sexsiffrigt per affär,
  kalkylatorn (#2) som säljmaskin — men det är entreprenadintäkt, inte
  licens.

## Gemensamma förutsättningar för extern försäljning

1. **Multitenans eller instans per kund.** Allt är byggt för egen drift.
   För 10–50 kunder är instans-per-kund (container + databas per kund på
   befintlig infra) rimligare och säkerhetsmässigt renare än
   multitenant-ombyggnad; valet kan skjutas tills kundantalet tvingar.
2. **Avtalspaketet:** licensavtal, SLA, PUB-avtal (GDPR —
   personuppgiftsbiträde), backupåtaganden, ansvarsförsäkring för
   IT-tjänster. Krav före första externa kronan.
3. **Självbetjäningsmaskineriet** (för passiv-målet): betalning (Stripe),
   licenshantering, onboarding utan samtal, dokumentation i produkten,
   support via mail + FAQ. Byggs en gång (förslagsvis med #2), återanvänds
   av allt.
4. **Support är den verkliga kostnaden.** Produkterna rangordnas i
   praktiken efter supportbörda per intjänad krona — det är därför OVK
   och kalkylatorn vinner.
5. **IP-ägande och redovisning.** Koden bör formellt ägas av CROW AB
   (repon ligger idag på personligt GitHub-konto). K2/K3-detalj som styr:
   egenupparbetade immateriella tillgångar får INTE aktiveras i K2 — ska
   utvecklingen någon gång upp som balanspost (investerare, belåning,
   försäljning) krävs K3. Tidredovisningen per produkt (P-2026-046/047/048)
   är underlaget för en sådan aktivering eller framtida värdering.

## Rekommenderad ordning (efter OVK 1.0 och Projektkoll-releasen)

1. Självbetjäningsmaskineriet + **besparingskalkylatorn** (minst bygge,
   bevisar maskineriet).
2. **OVK-appen** öppnas för externa inspektörer på samma maskineri.
3. **D&U-piloten** (styrelsefråga + handgjord lekmanna-PDF, kostar ingen
   kod) avgör om white label-spåret byggs.
4. Projektkoll externt ENDAST via BL-partnerskapsspår.
5. Mallpaketet när innehållet ändå produceras av D&U-arbetet.
