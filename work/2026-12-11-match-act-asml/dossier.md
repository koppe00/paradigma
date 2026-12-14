# Dossier 4 — Amerikaanse MATCH Act met grote gevolgen voor ASML vertraagd na stemming over defensiebegroting

## Verantwoording onderzoeksbudget
- **Basis uit run 2 (hergebruikt, telt niet opnieuw mee):** ca. 28 acties in 2 rondes. Run 2 stopte door een technische storing (WebFetch-limiet), niet door verzadiging. Wat daar is gelezen en klopt, is overgenomen. Wat daar alleen als titel bekend was, is in deze run zoveel mogelijk alsnog gelezen of als "niet gelezen" gemarkeerd gelaten.
- **Run 3: 3 rondes, ca. 45 acties** (WebSearch, WebFetch en één curl-poging). Daarvan mislukten er 6: The Hill (clientfout), Business AM (2× serverfout), 2× de WebFetch-gebruikslimiet tussen 12:16 en 12:20 (daarna hersteld) en een curl naar Omroep Brabant (host niet toegestaan). Het stuk van Omroep Brabant is daarna alsnog via WebFetch gelezen.
  - **Ronde 3 (~16 acties):** de open punten uit run 2. Wat staat er in de gewijzigde wettekst? Wat is er nieuw sinds 13-12? Wat zeggen Kamerstukken en fundamentele kritiek (R Street)?
  - **Ronde 4 (~17 acties), opgeschaald om twee redenen:** (1) bronnen spraken elkaar tegen over het onderhoudsregime (de lezing van de commissietekst versus Reuters, Tom's Hardware en de minister); (2) er lag een extra opdracht om gevestigde media vast te leggen, en de EU-kant en de G20-ontwikkeling waren nog niet doorzocht.
  - **Ronde 5 (~12 acties), opgeschaald omdat partijen uit punt 4/5 nog niet gericht waren doorzocht:** Japan, Bits of Freedom/EDRi, Brennan Center, China (MOFCOM) en Brainport/toeleveranciers. Daarnaast was de Huang-claim nog open en ging het om grote geldstromen.
- **Reden van stoppen: plafond (~45) bereikt.** De laatste ~5 acties leverden wel nog feiten op (de Nvidia-bestuursverklaring, de MOFCOM-reactie, ASML Q3), maar geen nieuwe stemmen of argumenten. Er was dus sprake van bijna-verzadiging. Alle kernclaims zijn getoetst en alle aangewezen partijen zijn gericht doorzocht. Waar ik niets vond, staat dat erbij.
- **Wat nog openligt en welke zoekrichting ik zou volgen:**
  - De MATCH-paragrafen in de definitieve NDAA-tekst (H.R. 11244, 4.110 pagina's) zijn niet gelezen. Daarmee blijft één tegenstrijdigheid over het onderhoudsregime open (zie claim 3).
  - De uitkomst van de Rules Committee van vandaag en van de G20 in Miami (14-15 dec) is nog niet bekend.
  - De JPMorgan-notitie is niet gevonden.

Status: afgerond

## Bericht
- **id:** 4
- **titel:** Amerikaanse MATCH Act met grote gevolgen voor ASML vertraagd na stemming over defensiebegroting
- **bronnen verzamelagent:** NOS (11-12-2026), EUobserver (11-12-2026), NL Times (11-12-2026), The Next Web, NOS (Nvidia/Huang, 11-12-2026)

## Nieuwe ontwikkelingen sinds 13 december
- **Rules Committee vergadert maandag 14 december opnieuw.** Volgens political.org (14-12) probeert de commissie dan het gestrande pakket NDAA + FISA 702 te redden.
  - Wat de holdouts kregen: Speaker Johnson gaf hen nieuwe mogelijkheden om amendementen in te dienen op de FISA-wet en de wet over universiteitssport, plus een aparte stemming over het afbouwen van de federale renewable fuel standards.
  - FISA-termijn: volgens Rep. Ralph Norman wordt de verlenging ingekort "from three years to two".
  - Democraten: zij eisen beperkingen op de oorlog met Iran, en een deel wil de defensiewet naar 2027 schuiven.
  - Chipregels: "Export control provisions appear to have broad bipartisan support, but their fate is tied to passage of the broader NDAA."
  - Wat dit niet is: secundaire Amerikaanse politieke nieuwssite. De agenda van de Rules Committee zelf heb ik niet gelezen.
- **G20 Miami (14-15 dec):** de Rijksoverheid (10-12) bevestigt dat Jetten deelneemt en "diverse bilaterale ontmoetingen" heeft. Trump en ASML worden in dat bericht niet genoemd. Eerder had Jetten tegen Reuters (27-11) gezegd dat hij de MATCH Act op de G20 persoonlijk met Trump wil bespreken. Over de uitkomst is op 14-12 rond 12:30 CET niets gevonden.
- **Kanttekening bij 13-12:** de verzamelagent ging uit van een commissiebespreking op maandag. Dat klopt (zie claim 8). Een wezenlijk nieuwe stap (stemming of deal) heb ik voor 14-12 nog niet gevonden.

## Primaire bronnen

### 1. Stemming Huis van Afgevaardigden: Roll Call 351 (gelezen in run 2)
URL: https://clerk.house.gov/Votes/2026351 en https://clerk.house.gov/evs/2026/roll351
- **Wat er gestemd werd:** op 10-12-2026 over H. Res. 1691, de regel voor de behandeling van H.R. 11244 (NDAA FY2027) én H.R. 11245 (Foreign Intelligence Accountability Act).
- **Uitslag:** verworpen met 197 voor en 224 tegen.
  - Republikeinen: 196 voor, 14 tegen.
  - Democraten: 0 voor, 210 tegen.
- **De 14 Republikeinen:** Biggs, Boebert, Brecheen, Burchett, Clyde, Crane, Davidson, Higgins (LA), Luna, Mace, Massie, Ogles, Self, Spartz.

### 2. MATCH Act: ingediende tekst H.R. 8170 (run 2) en gewijzigde commissietekst (run 3, gelezen)
- **Ingediend:** https://www.govinfo.gov/content/pkg/BILLS-119hr8170ih/html/BILLS-119hr8170ih.htm, op 2-4-2026 door Baumgartner (R) met medeindieners uit beide partijen.
  - Reikwijdte: alle DUV-immersiemachines.
  - Onderhoud: weigerbeleid voor onderhoud aan "covered facilities".
  - Bondgenoten: certificering binnen 150 (+90) dagen.
  - Horizon: 5 jaar.
- **Amendment in the nature of a substitute** (Foreign Affairs Committee, 22-4-2026): https://docs.house.gov/meetings/FA/FA00/20260422/119191/BILLS-1198170ANSih-U1.pdf. Gelezen via een samenvatting van WebFetch, dus niet de letterlijke tekst in z'n geheel.
  - **Covered items:** "key chokepoint semiconductor manufacturing equipment" die geen country of concern "in high volume and with capabilities comparable" maakt. Dit omvat "at a minimum" ECCN 3B001, 3B002 en 3B993.f.1. DUV-immersie wordt in de samenvatting niet bij naam genoemd.
  - **Onderhoud:** "a licensing requirement for the servicing of all applicable items at any key semiconductor manufacturing facilities" (Sec. 3(f)(1)(B)). Volgens de samenvatting worden aanvragen "reviewed under the same standard" als exportvergunningen, en daarvoor geldt een "presumption of denial" (Sec. 3(i)(5)-(6)). **Dit botst met Reuters, Tom's Hardware en de minister**, die zeggen dat de automatische weigering is geschrapt (zie claim 3).
  - **Bondgenoten:** certificering binnen **240 dagen** in plaats van 150, met één verlenging van maximaal **60 dagen** (in totaal max. 300 dagen). Zonder certificering *moet* de minister van Handel eigen controles opleggen of jurisdictie vestigen, onder meer door bestaande vrijstellingen te schrappen of via "General Prohibition 10".
  - **Horizon:** de wet vervalt na 5 jaar.
  - **Grandfathering:** fabs die bestaan en eigendom zijn van niet-Chinese bedrijven vallen erbuiten.
- **Definitieve NDAA:** volgens aiweekly bevatten de versies van Huis (4.110 p.) en Senaat (3.701 p.) "identical language" uit vier wetten over chipexport: AI Overwatch, Chip Security, MATCH en Remote Access Security. **De MATCH-paragrafen van de eindtekst zijn niet gelezen.**

### 3. Nederlandse overheid
- **Aanhangsel Handelingen TK 2025-2026, nr. 1903** (gelezen): https://zoek.officielebekendmakingen.nl/ah-tk-20252026-1903.pdf. Antwoorden van Sjoerdsma (12-5-2026) op vragen van Hoogeveen (JA21).
  - Over onderhoud: "Dit voorstel van het VS-congres kan ertoe leiden dat bedrijven, ook voor reeds geleverde machines," geen onderhoud meer mogen verrichten zonder vergunning.
  - Over de extraterritoriale werking: "Het kabinet is tegen de extraterritoriale werking die uitgaat van het Amerikaanse voorstel."
  - Over het kader: "Nationale veiligheidsoverwegingen zijn doorslaggevend bij exportcontrole." Het kader is de EU-Dual-Use-verordening, met beoordeling per geval.
  - De cijfers over China (33% in 2025, ca. 20% in 2026) uit de vragen worden **niet bevestigd**.
- **Bloomberg Government, 26-11-2026** (gelezen, deels achter betaalmuur): Sjoerdsma zei in de Kamer: "The US is not the boss of Veldhoven." Het kabinet verzet zich tegen de extraterritoriale reikwijdte.
- **Reuters (Toby Sterling), 27-11-2026, via Euronext** (gelezen): Jetten wil de wet op de G20 met Trump bespreken en werkt samen met de Commissie, Frankrijk en Duitsland. Citaten:
  - "The whole Nvidia affair of recent weeks has triggered a shift in sentiment in the US Congress."
  - "This is one of the few technologies for which the Americans and the Chinese depend on Europe."
  - "If we restrict ASML's access to that global market too much, we will only spur innovation in China."
- **Omroep Brabant, 9-12-2026** (Evie Hendriks, gelezen). Sjoerdsma:
  - "Ik denk dat de kans meer dan 90 procent is dat deze Match Act wordt aangenomen."
  - Onderhoud wordt "niet meer verboden, maar vereist een vergunning". Dat vindt hij "niet ver genoeg".
  - Een doel van het kabinet, de MATCH Act loskoppelen van de NDAA, is niet gehaald.
- **NOS, 11-12** (run 2): "Als de wetten worden aangenomen dan schiet het kabinet opnieuw in de actiestand"; "Wij hebben al de strengste exportcontrole."

### 4. Europese Commissie
- **Bits&Chips, 1-12-2026** (gelezen). Šefčovič (Handel), na overleg met USTR Greer en minister van Handel Lutnick: "Controls between allies must be agreed, not imposed" (citaat via SCMP).
  - De EU deelt het doel van de VS, verdedigt de bestaande Europese controles en vraagt om dialoog.
  - Er zijn **geen concrete EU-maatregelen** aangekondigd. Alleen een Franse functionaris noemde mogelijke tegenmaatregelen.
  - Een website (winzheng.com, alleen titel gezien) noemt het "Blocking Statute" als drukmiddel. Dat is niet bevestigd.

### 5. ASML
- **ASML Q3 2026** (TechPowerUp, 14-10-2026, gelezen):
  - China was **23% van de systeemverkopen in Q3** (Q2: 14%).
  - Verdeling Q3: Taiwan 32%, Zuid-Korea 31%, VS 13%.
  - Omzet €11,7 mrd, nettowinst €5,0 mrd.
  - De Chinese vraag zou "reportedly" komen van CXMT en YMTC, die DUV-machines aanleggen.
  - Een officieel persbericht van ASML is niet zelf gelezen.
- **Sebastian Reyn (ASML), via Omroep Brabant:** "Het is nog niet gezegd dat als de Match Act wordt aangenomen, die dan ook tot uitvoering komt." Uitvoering zou het "technologisch leiderschap" van ASML aantasten.

### 6. China
- **CGTN, 10-12-2026** (staatsmedium, gelezen). Een niet bij naam genoemde woordvoerder van MOFCOM noemt de wetten (MATCH, AI Overwatch) "essentially placing its domestic law above international rules" en waarschuwt: "China will take countermeasures."
- Op 9-12 zei Mao Ning (woordvoerder Buitenlandse Zaken): "Politicizing, instrumentalizing and weaponizing trade and tech issues" ondermijnt de technologische uitwisseling.

### 7. Nvidia/Huang
- **Verklaring van het bestuur van Nvidia, 8-11-2026** (gelezen via samenvatting): https://investor.nvidia.com/news/press-release-details/2026/Statement-from-NVIDIA-Board-of-Directors/default.aspx
  - Het bestuur start een onafhankelijk onderzoek na berichten dat Huang "the target of a foreign intelligence effort" was.
  - Het bestuur heeft "no reason to believe national security or NVIDIA's trade secrets were compromised".
  - De verklaring bevestigt geen affaire.
- **TNGlobal, 9-11-2026** (gelezen): Huang erkende in een e-mail aan medewerkers "that he had been unfaithful to his wife". Dat iemand een Chinese spion zou zijn, wordt alleen als bericht weergegeven, niet bevestigd.
- De SEC 8-K's over het vertrek en de terugkeer van Huang zijn nog steeds niet gelezen.

### 8. FISA 702 in het pakket
- **Brennan Center, two-pager van 7-12-2026** (gelezen): https://www.brennancenter.org/media/16557/download/ndaa-702-two-pager-12-7-26.pdf
  - De NDAA-versie verlengt 702 met drie jaar.
  - "The proposal creates no limits on backdoor searches, let alone a warrant requirement." en "Not a single provision changes the standard or the procedures for conducting backdoor searches."
  - De huidige bevoegdheid loopt volgens het Brennan Center tot **17 maart 2027**: "There is no urgency." Dat **botst** met political.org, dat schrijft dat 702 "expired earlier this year". Ik heb dit niet beslecht.

### 9. Zetelverdeling Congres (AP, overgenomen uit run 2)
- Volgens de AP-telling van 13-12-2026 (22:28/22:29 CET) hebben de Democraten in de Senaat 56 zetels (incl. 2 die met hen meestemmen; Republikeinen 44) en in het Huis 260 gewonnen zetels (Republikeinen 175).
- De markeringen "Control reached" en "Majority reached" zijn geen call door AP. De cijfers kunnen sindsdien zijn veranderd en zijn in deze run niet opnieuw opgevraagd.

## Hoe gevestigde media het nieuws brachten (extra opdracht)

| Medium (soort) | Datum | Kop / concrete bewering / cijfer | URL | Toets |
|---|---|---|---|---|
| **NOS** (publieke omroep, NL) | 11-12 | "Wetsvoorstel VS met grote gevolgen voor ASML onverwacht nog niet aangenomen". Sjoerdsma: "Wij hebben al de strengste exportcontrole"; Democraten tegen vanwege "hogere kosten"; maandag opnieuw in commissie; Democraten vanaf januari meerderheid. | https://nos.nl/artikel/2643277-wetsvoorstel-vs-met-grote-gevolgen-voor-asml-onverwacht-nog-niet-aangenomen | Kosten als motief deels juist (AFP: "enormous price tag"), maar NOS mist het hoofdmotief: Iran. |
| **EUobserver** (Europees nieuwsmedium, Brussel) | 11-12 | "US chip restrictions on ASML, Europe's most valuable company, stall after Republican revolt on defence bill". Stemming 224-197; China ca. 20% van de ASML-omzet dit jaar; Reyn: China "most important market" voor DUV. | https://euobserver.com/255441/us-chip-restrictions-on-asml-europes-most-valuable-company-stall-after-republican-revolt-on-defence-bill/ | De stemming klopt (Clerk). 20% is aannemelijk, maar Q3 alleen was 23%. |
| **NL Times** (Engelstalige Nederlandse nieuwssite) | 11-12 | "Unexpected hope: U.S. Congress delays bill that will further restrict ASML exports". JPMorgan: 10% omzetverlies in 2028; de wet kreeg steun na de Huang-affaire. | https://nltimes.nl/node/93799 | "Hope" en "delays" zijn sterker dan de feiten (alleen de procedureregel sneuvelde). Voor de Huang-koppeling zie claim 9. |
| **AFP** (internationaal persbureau), via Gulf News | 11-12 | "US House blocks $1.15 trillion defence bill amid dispute over Trump's Iran war". Democraten tegen om het "enormous price tag" en het ontbreken van beperkingen op de oorlog met Iran; Adam Smith: "At a minimum, meaningful language to end Trump's war of choice with Iran must be included." Het stuk noemt de chipcontroles, niet ASML. | https://gulfnews.com/world/americas/us-house-blocks-115-trillion-defence-bill-amid-dispute-over-trumps-iran-war-1.500779606 | Het Amerikaanse frame: Iran en kosten, niet de chips. |
| **Omroep Brabant** (regionale publieke omroep) | 9-12 (vóór de stemming) | "Minister Sjoerdsma is vrijwel zeker dat wet tegen ASML wordt aangenomen". ">90 procent" kans; onderhoud wordt "niet meer verboden, maar vereist een vergunning". | https://www.omroepbrabant.nl/nieuws/6038121/minister-sjoerdsma-is-vrijwel-zeker-dat-wet-tegen-asml-wordt-aangenomen | Het enige Nederlandse medium dat expliciet zegt dat onderhoud *niet* verboden wordt. Dat staat haaks op de NL Times-formulering ("verbieden ... te onderhouden"). |
| **Reuters** (internationaal persbureau), via Euronext | 27-11 (context) | "Dutch PM to discuss MATCH Act chipmaking export controls with Trump at G20". Jetten koppelt de omslag in het Congres aan de Nvidia-affaire. | https://live.euronext.com/en/financial-news/dutch-pm-discuss-match-act-chipmaking-export-controls-trump-g20 | Context. Bron voor de Huang-koppeling is de Nederlandse premier zelf. |

**Niet gevonden of gelezen:** een stuk in een landelijke Nederlandse krant (FD, NRC, Volkskrant, Telegraaf) over de stemming van 10-12. Ik heb er gericht naar gezocht, maar geen resultaat gevonden. Business AM (Belgische zakenkrant, "Le Congrès américain bloque le MATCH Act") was niet te lezen door een serverfout.

## Claimtoets

| # | Claim | Status | Onderbouwing |
|---|---|---|---|
| 1 | Het Huis stemde op 10-12 met 224-197 tegen de procedureregel om het NDAA-debat te openen | **gedocumenteerd** | Roll Call 351. Nuance: de regel gold ook voor de aparte FISA-wet H.R. 11245. |
| 2 | 14 Republikeinen tegen vanwege een driejarige verlenging van een surveillancewet; Democraten tegen de begroting | **gedocumenteerd** (aantallen) / **onvolledig en deels misleidend** (motief Democraten) | Clerk: 14 R en 210 D tegen. Het FISA-motief van de rebellen wordt bevestigd door Axios, political.org en Brennan (driejarige verlenging). Axios noemt daarnaast de wet over universiteitssport. **Democraten:** volgens AFP gaat het om het "enormous price tag" én het ontbreken van beperkingen op de oorlog met Iran (citaat Adam Smith); political.org bevestigt de Iran-eis. "Tegen de begroting" of "hogere kosten" (NOS) laat het hoofdmotief weg. Ook is de NDAA een autorisatiewet, geen begroting. |
| 3 | De MATCH Act zou ASML verbieden ook oudere (DUV-)technologie naar China te exporteren en reeds geleverde machines te onderhouden | **deels onjuist / misleidend voor onderhoud; aannemelijk voor DUV-immersie** | **Export:** Reuters (via TrendForce, 17-4) meldt dat de herziene versie een "nationwide restriction on ASML's deep ultraviolet (DUV) immersion lithography systems" behoudt. Dat gaat over immersie-DUV, niet over alle "oudere" DUV. **Onderhoud:** er komt een *vergunningplicht*, geen verbod. Dat zeggen Omroep Brabant (Sjoerdsma: "niet meer verboden, maar vereist een vergunning"), Tom's Hardware ("no longer applies a blanket presumption") en Reuters/TrendForce ("no longer automatically denied"). De plicht geldt alleen voor "covered facilities", met grandfathering voor fabs van niet-Chinese bedrijven. **Open tegenstrijdigheid:** volgens de WebFetch-samenvatting van de commissietekst vallen servicing-aanvragen onder hetzelfde weigerbeleid als export. Omdat vier bronnen (waaronder de minister, die het onderhandelingsresultaat kent) het tegendeel zeggen en mijn lezing via een samenvatting liep, weeg ik de vier bronnen zwaarder. De eindtekst is niet gelezen. |
| 4 | De wet verplicht bondgenoten zoals Nederland en Japan tot vergelijkbare beperkingen, op straffe van Amerikaanse maatregelen | **gedocumenteerd als drukmechanisme; "verplicht bondgenoten" is onnauwkeurig** | De wet verplicht de *Amerikaanse* regering om na **240 dagen (+ max. 60)** eigen controles of jurisdictie op te leggen als een land niet meegaat (commissietekst). Run 2 noemde nog 150+90 dagen uit de ingediende tekst. Het kabinet noemt dit "extraterritoriale werking" (Aanhangsel 1903). |
| 5 | China is dit jaar ca. 20% van de ASML-omzet; JPMorgan schat 10% omzetverlies in 2028 | **aannemelijk** (20%) / **niet geverifieerd** (JPMorgan) | IO+ noemt "ongeveer een vijfde". In Q3 alleen was het 23% van de systeemverkopen, tegen 14% in Q2. Het kabinet bevestigt het cijfer niet (Aanhangsel 1903). R Street noemt 29,1% (onduidelijke periode). De JPMorgan-notitie zelf is niet gevonden; NL Times (titel "Analysts: ASML revenue could fall 10 percent") is de enige vindplaats. |
| 6 | Sjoerdsma lobbyde in Washington; Nederland heeft al de strengste exportcontrole; kabinet komt met Europese partners in actie | **gedocumenteerd** (lobby, uitspraken) / **niet getoetst** ("strengste") / **aannemelijk** (Europese actie) | De lobbyreis op 9-10 dec wordt bevestigd door Omroep Brabant en IO+. "Strengste" is een zelfbeoordeling en is niet vergeleken met andere landen. De EU staat retorisch achter Nederland (Šefčovič), maar er zijn **geen concrete EU-maatregelen** aangekondigd (Bits&Chips). |
| 7 | De Democraten hebben vanaf januari een meerderheid in Huis én Senaat | **gedocumenteerd** (stand AP-telling 13-12) | Zie primaire bron 9. Political.org (13/14-12) spreekt ook van de "final week before Democrats take over". |
| 8 | Maandag 14 december wordt opnieuw over de begroting gesproken in een Huiscommissie | **gedocumenteerd via een secundaire bron** | Political.org (14-12): de Rules Committee vergadert maandag 14-12. De commissieagenda zelf is niet gelezen. |
| 9 | De wet kreeg steun na berichten over een affaire van Nvidia-topman Huang met een mogelijke Chinese spion | **aannemelijk als klimaatverandering; misleidend als oorzaak van de MATCH Act; feitelijke basis deels bevestigd** | **Affaire:** Huang erkende ontrouw (TNGlobal 9-11). **Spionage:** alleen "target of a foreign intelligence effort", met volgens het Nvidia-bestuur "no reason to believe" dat er iets gecompromitteerd is. Er is dus geen bevestigde spion. **Causaliteit:** Jetten zelf zegt dat de affaire "a shift in sentiment in the US Congress" veroorzaakte (Reuters 27-11), en BGov meldt dat de steun "escalated" na Huangs getuigenis. Tegelijk was de MATCH Act al sinds april tweepartijdig ingediend. De Nederlandse regering heeft er zelf belang bij om het Congres als door een schandaal gedreven af te schilderen. |

## Andere kant van het verhaal

**Voorstanders (veiligheidsargument):** de indieners (Baumgartner, Moolenaar, Schumer, Risch, Ricketts, Kim), FAI en CNAS. Van FAI en CNAS heb ik alleen de titels gezien.
- **Kern:** zolang bondgenoten DUV-immersiemachines leveren en onderhouden, worden de Amerikaanse controles ondergraven.
- **Steun:** political.org meldt "broad bipartisan support" voor de exportcontroles.
- **Belang:** veiligheidspolitiek. Amerikaanse machinebouwers hebben belang bij gelijke regels voor hun buitenlandse concurrenten.

**Kritiek op de uitvoering van binnenuit de Amerikaanse politiek:** senator Ruben Gallego (D), via IO+ 8-12, dat Politico aanhaalt (Politico zelf niet gelezen).
- Hij vindt de wet "te breed" en verwacht dat er volgend jaar ook genoeg steun is.
- Dit is iemand die het doel deelt maar de middelen bekritiseert.

**ASML en het Nederlandse kabinet:**
- **Argumenten:**
  - De wet heeft extraterritoriale werking en tast daarmee de soevereiniteit aan ("not the boss of Veldhoven").
  - De wet versnelt de Chinese innovatie (Jetten: "spur innovation in China").
  - Aanname van de wet betekent nog niet dat ze wordt uitgevoerd (Reyn).
- **Belang:** omzet (China was in Q3 23% van de systeemverkopen), werkgelegenheid en beleidsruimte.
- **Tegen-eigen-belang-toets:** Sjoerdsma's inschatting van ">90 procent" kans op aanname gaat in tegen het belang van een lobbyist om succes uit te stralen. Dat weegt zwaarder en relativeert de framing van "onverwachte hoop".

**Europese Commissie:** Šefčovič: "agreed, not imposed". De EU deelt het doel maar verwerpt de eenzijdigheid. Er zijn geen concrete maatregelen.

**Kritiek op de middelen (punt 4):**
- *Extraterritorialiteit:* het kabinet, de Commissie en MOFCOM ("domestic law above international rules") zeggen dit, elk vanuit een eigen belang.
- *Wegnemen van uitvoerende discretie:* het Congres bindt het ministerie van Handel aan vaste termijnen (Tom's Hardware, alleen titel).
- *Grondrechten:* de MATCH Act zelf raakt geen privacy. De grondrechtenkwestie zit in het **pakket**, namelijk de FISA 702-verlenging.
  - Brennan Center (gelezen): geen enkele bepaling verandert de standaard voor "backdoor searches", er komt geen warrant-vereiste, en er is volgens hen geen haast (bevoegdheid tot 17-3-2027).
  - EPIC-coalitie, EFF, Cato en Amnesty USA: alleen titels gezien.
  - Gerichte zoekpoging naar Bits of Freedom en EDRi over FISA 702 in de NDAA 2026: **niets gevonden**. Dat Europese burgers onder 702 vallen, speelt in de Nederlandse berichtgeving geen rol.

**Fundamentele oppositie (punt 5):**
- *R Street* (Mark Dalton, 30-4-2026, gelezen): de MATCH Act is "industrial policy dressed as national security".
  - "American export controls did not slow this surge—they created it."
  - Cijfers: het Chinese aandeel in de eigen markt voor chipmachines steeg van 25% (2024) naar 35% (2025); volgens CSIS verloren getroffen Amerikaanse leveranciers $130 mrd aan beurswaarde.
  - Hij noemt Micron als binnenlandse begunstigde.
  - **Sterk punt:** het substitutie-effect wordt gedeeld door ASML, Jetten en CSIS.
  - **Zwak punt:** dat Micron de drijvende kracht zou zijn, is suggestief en niet aangetoond. Het hoort op laag (c).
  - **Belang:** een libertaire, vrijhandelsgezinde denktank.
- *Republikeinse privacyhaviken* (Massie, Biggs, Boebert, Davidson e.a.) zijn in de media weggezet als "revolt" of obstructie.
  - De Freedom Caucus noemt de nederlaag "intended" (political.org).
  - Inhoudelijk delen zij het punt van de warrant-vereiste met linkse burgerrechtenorganisaties (Brennan).
  - Ze haalden een concessie binnen: 2 in plaats van 3 jaar (Norman).
- *Democraten* (Jeffries, Adam Smith) blokkeren om de oorlog met Iran, niet om de chipregels.
  - Een titel van ZeroHedge ("Jeffries admits Dems are blocking ... over Trump's Iran war") laat zien dat alternatieve rechtse media dit motief wél uitlichten. Dat stuk is niet gelezen.
- *China:* MOFCOM dreigt met "countermeasures". Het is een staatsbron met een direct belang.

**Gericht gezocht, niets of niets inhoudelijks gevonden:**
- **Japan:** geen officiële reactie van METI of Tokyo Electron gevonden (TIMEWELL, 12-12). Volgens IO+ kunnen Canon, Nikon en Tokyo Electron ook geraakt worden.
- **Werknemers en toeleveranciers in Brainport:** geen directe stem gevonden. Alleen titels: SCMP over een "Dutch tech group" die oproept tot een gezamenlijke EU-reactie, en Omroep Brabant over burgemeester Dijsselbloem.

## Belangen en framing
- **Wie wint wat:**
  - Amerikaanse China-haviken winnen bevoegdheden ten koste van het ministerie van Handel.
  - Amerikaanse machinebouwers krijgen gelijke regels voor hun concurrenten.
  - Chinese machinebouwers krijgen mogelijk een beschermde markt. Dit mechanisme noemen ASML, Jetten, R Street en CSIS.
  - ASML verliest omzet en zekerheid over onderhoud.
  - Het kabinet verliest beleidsruimte, maar wint binnenlands politiek profiel ("alles op alles").
  - In het FISA-dossier wonnen de privacyhaviken een kortere verlenging.
- **Waar de Nederlandse framing afwijkt van de bronnen:**
  1. **"Verbod op onderhoud"** (NL Times) klopt volgens de minister zelf niet: het gaat om een vergunningplicht.
  2. **"Democraten tegen de begroting/hogere kosten"** laat het Iran-motief weg, dat in Amerikaanse en internationale bronnen (AFP, political.org) centraal staat.
  3. **"Onverwacht uitstel / hoop"**: er sneuvelde een procedureregel. Dezelfde minister schatte de kans op aanname twee dagen eerder op >90%. Exportcontrole heeft "broad bipartisan support".
  4. **"Bondgenoten verplicht"** is preciezer te omschrijven als een Amerikaanse plicht tot extraterritoriale dwang na 240 (+60) dagen.
  5. **Huang-affaire:** de affaire is erkend, het spionage-element is niet bevestigd. De koppeling aan de wet komt mede van de Nederlandse premier.
  6. **"Heeft niets met chipregels te maken"** klopt voor de motieven. Maar de procedurele koppeling van de defensiewet aan FISA was een keuze van de leiding. Daardoor hangt het lot van de chipregels af van een grondrechtendebat over surveillance, en dat debat ontbreekt in de Nederlandse berichtgeving.

## Ontbrekende context
- **Horizon en grandfathering:** de wet vervalt na vijf jaar, en fabs van niet-Chinese bedrijven in China vallen erbuiten. Geen enkel Nederlands bericht noemt dit.
- **Afzwakking sinds april:** cryogene etch is geschrapt en er is geen automatische weigering voor onderhoud meer. De Nederlandse regering vindt dat onvoldoende.
- **Chinese vraag:** de Chinese vraag naar ASML-machines stijgt juist (Q3: 23%), mede door het aanleggen van voorraden (CXMT, YMTC). Dat laat zien wat er op het spel staat. Het kan ook verklaren waarom haviken haast hebben.
- **Lame-duck-periode:** na januari hebben de Democraten volgens de AP-telling de meerderheid. Gallego verwacht dat er dan ook steun is. Uitstel is dus geen afstel.
- **FISA 702-termijn:** volgens het Brennan Center loopt 702 tot 17-3-2027, volgens political.org is de wet al verlopen. Dit is niet beslecht.

## Open vragen
1. Wat staat er letterlijk in de MATCH-paragrafen van de definitieve NDAA (H.R. 11244)? Geldt voor onderhoud een vermoeden van weigering, of beoordeling per geval?
2. Wat besluit de Rules Committee op 14-12, en volgt er deze week een stemming in het Huis?
3. Heeft Jetten Trump op de G20 (14-15 dec) gesproken, en met welke uitkomst?
4. Wat is de onderbouwing van de JPMorgan-schatting van 10%?
5. Wat is de positie van Japan (METI, Tokyo Electron)?
6. Wat levert het onafhankelijke Nvidia-onderzoek op?

## Bronnenlijst
**Gelezen (run 3):**
- https://docs.house.gov/meetings/FA/FA00/20260422/119191/BILLS-1198170ANSih-U1.pdf (via WebFetch-samenvatting)
- https://www.tomshardware.com/tech-industry/semiconductors/us-lawmakers-amend-new-restrictions-on-chinese-chipmakers-match-acts-blanket-restrictions-removed-from-select-chipmaking-tools
- https://www.trendforce.com/news/2026/04/17/news-u-s-reportedly-considers-softening-proposed-china-chip-tool-bill-but-still-includes-curbs-on-asml-duv/
- https://aiweekly.co/alerts/full-ndaa-text-bundles-ai-overwatch-chip-security-match-and-remote-access-acts
- https://zoek.officielebekendmakingen.nl/ah-tk-20252026-1903.pdf
- https://news.bgov.com/international-trade/netherlands-plans-to-fight-rollout-of-proposed-us-curbs-on-asml (deels)
- https://ioplus.nl/nl/posts/amerikaanse-wet-die-asml-raakt-mogelijk-uitgesteld-tot-2027
- https://www.omroepbrabant.nl/nieuws/6038121/minister-sjoerdsma-is-vrijwel-zeker-dat-wet-tegen-asml-wordt-aangenomen
- https://bits-chips.com/article/eu-backs-dutch-opposition-to-us-match-act/
- https://live.euronext.com/en/financial-news/dutch-pm-discuss-match-act-chipmaking-export-controls-trump-g20
- https://www.stockopedia.com/share-prices/asml-holding-NSQ:ASML/news/dutch-pm-raised-asml-export-curbs-with-trump-bloomberg-reports-01a0d4a0-e12d-73ee-81a9-8b5c7321b045/ (24-9-2026, eerder gesprek Jetten-Trump)
- https://www.rijksoverheid.nl/actueel/nieuws/2026/12/10/minister-president-jetten-neemt-deel-aan-de-g20-in-miami
- https://political.org/2026/12/14/congress-has-one-week-left-republicans-face-unfinished-defense-bill-surveillance-renewal-and-farm-bill-fixes/
- https://gulfnews.com/world/americas/us-house-blocks-115-trillion-defence-bill-amid-dispute-over-trumps-iran-war-1.500779606 (AFP)
- https://www.rstreet.org/commentary/the-match-act-is-industrial-policy-dressed-as-national-security/
- https://www.brennancenter.org/media/16557/download/ndaa-702-two-pager-12-7-26.pdf?inline=1
- https://timewell.jp/en/columns/match-act-us-china-semiconductor-export-japan-impact-2026
- https://news.cgtn.com/news/2026-12-10/China-opposes-US-bills-targeting-chip-AI-and-computing-sectors-1SLDdH6GTNm/share_amp.html
- https://techpowerup.com/353702/asml-shipments-to-china-surge-to-23-of-system-sales-in-q3-2026
- https://investor.nvidia.com/news/press-release-details/2026/Statement-from-NVIDIA-Board-of-Directors/default.aspx
- https://technode.global/2026/11/09/nvidia-investigates-ceo-jensen-huang-over-foreign-intelligence-reports-after-he-admits-affair/
- https://www.washingtonexaminer.com/news/3910886/mike-johnson-house-put-test-ndaa-passage/ (bleek uit 2025, niet relevant)

**Gelezen (run 2, hergebruikt):**
- https://clerk.house.gov/Votes/2026351
- https://clerk.house.gov/evs/2026/roll351
- https://www.govinfo.gov/content/pkg/BILLS-119hr8170ih/html/BILLS-119hr8170ih.htm
- https://nos.nl/artikel/2643277-wetsvoorstel-vs-met-grote-gevolgen-voor-asml-onverwacht-nog-niet-aangenomen
- https://nos.nl/artikel/2643290-beurzen-omlaag-nvidia-op-niveau-van-voor-terugkeer-huang
- https://euobserver.com/255441/us-chip-restrictions-on-asml-europes-most-valuable-company-stall-after-republican-revolt-on-defence-bill/ (deels)
- https://nltimes.nl/node/93799
- https://axios.com/2026/12/10/mike-johnson-house-republicans-revolt-college-sports-fisa
- https://news.bgov.com/artificial-intelligence/new-export-controls-put-on-fast-track-after-jensen-huang-hearing (excerpt)
- https://www.tweaktown.com/news/114387/nvidia-pushes-back-against-report-linking-ceo-jensen-huang-to-suspected-chinese-intelligence-asset/index.html
- AP-zetelverdeling, opgevraagd 13-12-2026

**Niet te lezen (fout):**
- https://fr.businessam.be/le-congres-americain-bloque-le-match-act-reportant-ainsi-les-interdictions-dexportation-visant-asml/
- https://thehill.com/homenews/house/6275285-gop-scrambles-pass-ndaa-spying-bill/

**Alleen titel en URL gezien (niet gelezen):**
- https://nltimes.nl/node/93537 (Analysts: ASML revenue could fall 10 percent)
- https://nltimes.nl/2026/12/03/dutch-lawmakers-urge-us-congress-reject-law-cut-asmls-revenue-10
- https://scmp.com/tech/policy/article/3377238/dutch-tech-group-calls-joint-eu-response-dialogue-china-block-us-match-act
- https://www.omroepbrabant.nl/nieuws/6036663/burgemeester-dijsselbloem-hoopvol-dat-nieuwe-wet-voor-asml-wordt-voorkomen
- https://www.zerohedge.com/political/watch-jeffries-admits-dems-are-blocking-trillion-dollar-defense-bill-over-trumps-iran-war
- https://www.winzheng.com/en/article/netherlands-pm-g20-trump-match-act-asml-chip-controls
- https://epic.org/epic-coalition-call-on-congress-to-oppose-including-fisa-section-702-reauthorization-in-ndaa/
- https://www.amnestyusa.org/blog/urge-congress-to-vote-against-mass-surveillance/
- https://www.techpolicy.press/congress-tries-to-jam-warrantless-spying-into-the-ndaa-again/
- https://cepa.org/article/the-match-act-and-multilateral-cooperation/
- https://www.csis.org/analysis/new-momentum-old-problems-transatlantic-export-control-considerations
- https://www.cnas.org/publications/commentary/cnas-insights-matching-policy-to-strategy-the-bill-to-control-chipmaking-equipment
- https://thefai.org/posts/the-match-act-is-the-missing-piece-in-america-s-ai-export-control-strategy
- https://www.rstreet.org/commentary/the-problem-with-passing-ai-chip-policy-by-scandal/
- https://www.tomshardware.com/tech-industry/semiconductors/congress-moves-to-strip-commerce-of-chip-export-discretion-with-the-match-act
- https://www.sec.gov/Archives/edgar/data/0001045810/000104581026000082/nvidiaannouncesceotransiti.htm
- https://www.sec.gov/Archives/edgar/data/0001045810/000104581026000090/nov23pressrelease.htm
- https://thenextweb.com/news/match-act-asml-defence-bill-dutch-minister-washington
