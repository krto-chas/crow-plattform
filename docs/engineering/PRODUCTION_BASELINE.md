# Produktionsbaslinjen — minimikrav innan en app går live

Beslutad av Stoffe 2026-12-29. Gäller ALLA appar i ekosystemet (crow-plattformens
moduler, Projektkoll, mailroom, SecAssess och kommande produkter). Ingen app går
live mot riktiga användare eller riktig data förrän varje punkt är uppfylld eller
medvetet undantagen med motivering i appens ROADMAP/dokumentation. Punkterna är
Stoffes lista; kriterierna anger vad "uppfylld" betyder i vår stack.

## Säkerhet

1. **Authentication** — all åtkomst kräver identitet. Internt: Cloudflare
   Access-JWT verifierad i middleware (fail-closed). Kundinstanser: inloggning
   med säker sessionshantering. Maskin-API:er: nyckel med timing-säker jämförelse.
2. **Authorization** — identitet räcker inte: varje åtgärd prövas mot behörighet.
   Enanvändarappar dokumenterar att auktorisationen ÄR autentiseringen; fleranvändarappar
   (OVK-appen, kundinstanser) har roller prövade på serversidan, aldrig bara i UI:t.
3. **Input validation** — all indata valideras på serversidan: typ, format, längd,
   tillåtna värden (Projektkolls guard()/required/validId-mönster; Pydantic i Python).
   Filnamn regexvalideras före läsning/radering. Ingen rå SQL byggd av indata.
4. **Secret management** — hemligheter bor i Bitwarden + .env på servern, aldrig i
   repo, chatt eller klientkod. Rotationsrutin dokumenterad (ny nyckel → Bitwarden →
   .env → omstart → verifiera → radera gammal). Temporära filer med hemligheter raderas.
5. **Security testing** — säkerhetsgenomgång före go live och efter större förändringar:
   hemligheter i historiken, actions genom behörighetsvakt, rå exec/eval, env i
   klientkod, fillagringsvägar. Resultatet loggas i ROADMAP med datum.
6. **Dependency scanning** — npm audit/pip-audit körs i CI eller enligt schema;
   fynd triageras (bygg-led vs runtime) och beslut loggas. Lockfiler committas alltid.

## Robusthet

7. **Database transactions** — fleregsoperationer som hör ihop körs i transaktion;
   externa anrop (BL, Graph) får per-steg omkörningsskydd i databasen så ett fel
   mitt i kan köras om utan dubbletter.
8. **Error handling** — fel skiljer på användarfel (begripligt meddelande, UserError-
   mönstret) och systemfel (loggas med sammanhang). Trevnadsfunktioner (notiser,
   AI-tolkningar) får ALDRIG fälla kärnflödet; en misslyckad tolkning får aldrig
   tysta bort ett dokument.
9. **Database migrations** — schemaändringar som versionerade migrationer (handskrivna,
   CI verifierar exakt matchning mot schemat); migrate deploy körs automatiskt vid
   deploy, aldrig för hand mot prod.
10. **Backup and recovery** — automatiserad backup av databas och uppladdade filer,
    MED genomfört återläsningstest (en backup som aldrig återlästs räknas inte).
    Frekvens och retention dokumenterade.
11. **Rollback strategy** — dokumenterat sätt att backa en deploy: föregående image/
    commit redeployas; migrationer skrivs bakåtkompatibla där det går, annars med
    dokumenterad återställningsväg. Testad minst en gång.
12. **API rate limit** — publika/exponerade endpoints har begränsning (Cloudflare
    rate limiting eller applikationsnivå) så en klient inte kan sänka tjänsten
    eller bränna AI-budgeten. Interna maskin-API:er: nyckel + rimlig gräns.

## Kvalitet

13. **Automated testing** — ren affärslogik har enhetstester som körs i CI före
    merge/deploy; ett röktest verifierar att sidorna/endpoints svarar. Beräkningar
    med pengar testas alltid (tecken, avrundning, gränsfall).
14. **Code review** — ingen kod når main ogranskad: PR-flöde med granskare (Codex/
    Claude) där det finns, annars dokumenterad kompensation (verifieringsloop +
    CI-grind + stående release-PR som i Projektkoll).
15. **Logging & monitoring** — appen säger till när den mår dåligt i en kanal någon
    läser: hjärtslag med larm vid tystnad (mailroom-modellen), fel loggade med
    tidsstämpel och sammanhang, driftlarm via ntfy/Att hantera. Tyst i tre dygn
    får aldrig hända igen.
16. **API documentation** — varje maskin-API har dokumenterade endpoints: syfte,
    autentisering, fält, felkoder (README i repot räcker internt; OpenAPI för
    kundexponerade API:er).

## Användbarhet & prestanda

17. **Mobile responsiveness** — kärnflödena fungerar på mobil (fält ute på jobb är
    normalfallet, inte undantaget). Testas på riktig enhet före go live.
18. **Accessibility** — grundnivå: semantisk HTML, labels/aria på formulärfält,
    fungerande tab-ordning, tillräcklig kontrast. Kundexponerade appar siktar på
    WCAG 2.1 AA för kärnflöden.
19. **Performance optimization** — inga externa anrop i sidrendering (snapshot +
    uppdateringsknapp-mönstret); listor paginerade; mätbart långsamma vyer åtgärdas
    före go live, inte efter.
20. **Caching strategy** — medvetet val per datatyp: vad cachas (Next-cache,
    snapshots, CDN), hur länge, och hur invalideras det. "Ingen cache" är ett
    giltigt beslut om det är taget, inte ett förbiseende.

## Användning

Före go live görs en genomgång punkt för punkt; status (uppfylld / undantagen med
motivering / saknas) loggas i appens ROADMAP. Saknas-punkter är release-blockerare.
Mallen är medvetet stackneutral — kriterierna ovan visar husets etablerade mönster.
