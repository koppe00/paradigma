# Dossier 10: Kamerleden ontevreden over 'kat-en-muisspel' van Snapchat, TikTok en Meta bij bescherming kinderen

Onderzocht op maandag 14 december 2026 (run 3). Het NOS-artikel is van 9 december 2026. Dit dossier bouwt voort op het onvolledige run-2-dossier (/home/claude/nieuws/run2/dossiers/dossier_10.md), dat op zijn beurt de run-1-dossiers 10 en 10b samenvoegde. Wat in run 2 klopte, is overgenomen en telt niet opnieuw mee. Nieuwe run-3-inhoud is gemarkeerd met **[run 3]**.

## Verantwoording onderzoeksbudget

- **Eerdere runs (niet meegeteld):** run 1 ongeveer 45 acties, run 2 32 acties. Run 2 stopte door een technische blokkade (WebFetch-limiet, eerstekamer.nl geblokkeerd), niet door verzadiging.
- **Run 3: 43 acties in drie rondes** (22 zoekopdrachten, 20 fetches, 1 curl-poging). Zes acties mislukten: twee fetches liepen tegen de 5-uurslimiet van WebFetch aan (later opnieuw gedaan), ND.nl en Omroep Zeeland blokkeren via robots.txt, Emerce toonde alleen een browsercontrole, en curl naar tweedekamer.nl is in deze omgeving niet toegestaan.
  - **Ronde 1 (16 acties):** de LUMC-bron, hoe andere media het rondetafelgesprek brachten (extra opdracht) en eerste tegengeluid. Dat is iets meer dan de basis van 12, omdat de media-opdracht vier extra zoekpogingen vroeg.
  - **Opschaling naar ronde 2 (23 acties).** Aanleidingen:
    - een kernclaim (het LUMC-onderzoek) rust nog steeds op één bron zonder primair document;
    - een concrete claim uit alternatieve media ("de Kamer zei nee") was nog ongetoetst;
    - de primaire EDPS-opinie en de papers van Meta en Snap waren niet gelezen;
    - hoge impact op grondrechten (leeftijdsverificatie voor iedereen).
  - **Opschaling naar ronde 3 (4 acties):** de opdracht vroeg om nieuwe ontwikkelingen sinds 13 december. Er bleek op 8 december een Britse ontwikkeling te zijn die in run 2 ontbrak. Dit is ook de zoekronde naar wat het voorlopige beeld zou weerleggen.
- **Reden stoppen: plafond.** Met 43 acties zit run 3 aan het plafond van ongeveer 45. Er is deels verzadiging:
  - **LUMC:** vijf gerichte zoekpogingen over drie runs, niets nieuws in de laatste drie.
  - **Andere media over 9 december:** zes zoekpogingen leverden alleen de NOS en aggregators op.
  - **Partijstandpunten in de Kamer:** de laatste zoekactie (Zwinkels/skinnytok) leverde niets nieuws op.
  - De Britse ontwikkeling was wel nieuw. Er is dus geen volledige verzadiging.
- **Statusafweging.**
  - Alle kernclaims zijn getoetst. Het LUMC-onderzoek is getoetst maar niet verifieerbaar; dat wordt als zodanig gemeld.
  - Alle aangewezen partijen uit punt 4 en 5 zijn gericht doorzocht. Dat geldt ook voor de partijen waar niets of alleen koppen te vinden was (AP, Access Now, Signal, Vrijschrift, Tor).
  - Daarmee is voldaan aan de voorwaarde "plafond terwijl alle kernclaims getoetst zijn en alle aangewezen partijen gericht doorzocht zijn".
- **Wat nog openligt en hoe verder te zoeken:**
  - de primaire EDPS-opinie 36/2026, via edps.europa.eu of de bijlage bij Raadsdocument ST 16029/26;
  - de moties in de Eerste Kamer (host geblokkeerd);
  - het position paper van Snap;
  - de inhoud van de standpunten van Signal en Access Now;
  - het verloop van het commissiedebat op 16 december.

Status: afgerond

---

## Hoe gevestigde media het nieuws brachten [run 3]

**Belangrijkste bevinding:** over het rondetafelgesprek van 9 december zelf is na zes gerichte zoekpogingen alleen berichtgeving van de **NOS** gevonden. Er zijn zoekpogingen gedaan op de citaten "kat-en-muisspel", "lappendeken" en "fabriek", op de namen Van Koppen en Zwinkels, in het Nederlands en het Engels, en gericht op NU.nl, De Telegraaf, RTL en AD. Andere treffers waren aggregators die de NOS overnemen (Newslocker, kiosknews, Drimble). Dat betekent niet dat andere media er niets over schreven. Het betekent wel dat het in deze zoekomgeving niet te vinden was. Hieronder staat daarom hoe verschillende soorten gevestigde media het **onderwerp** brachten: het rondetafelgesprek, de reeks rond het debat van 16 december, en de kernpunten Snapchat-dealers en de Kids Act.

| Medium (soort) | Datum | Kop | Concrete bewering of cijfer | URL |
|---|---|---|---|---|
| **NOS** (publieke omroep, online) | 9-12-2026 | "Kamerleden ontevreden over 'kat-en-muisspel' op sociale media: 'Word er beetje chagrijnig van'" | TikTok: ongeveer 100 miljoen video's per dag. Snap: "kat-en-muis-spel". Meta: Europees verbod tot en met 14 jaar, geen "lappendeken". | https://nos.nl/artikel/2643039-kamerleden-ontevreden-over-kat-en-muisspel-op-sociale-media-word-er-beetje-chagrijnig-van |
| **NOS** (publieke omroep, video) | 9-12-2026, 14:50, aangepast 21:38 | "Jonna en Francesca maken zich zorgen over vape-dealers op Snapchat" | "nieuw onderzoek van het LUMC": het is "nog altijd makkelijk is voor jongeren om nicotineproducten op Snapchat te kopen". Er staan geen methode, aantallen of onderzoekers bij. | https://nos.nl/l/2643103 |
| **Spreekbuis.nl** (vakmedium jeugd en media, redactie) | 8-12-2026 | "Tweede Kamer verdiept zich in bescherming kinderen op sociale media" | Een vooraankondiging, zonder citaten of cijfers. Noemt Meta, Snap, Google, TikTok, UNICEF en Trimbos aan tafel, en het debat op 16 december met Aerdts over de strategie voor online kinderrechten, de Kids Act, leeftijdsverificatie en een actieplan tegen cyberpesten. | https://www.spreekbuis.nl/tweede-kamer-verdiept-zich-in-bescherming-kinderen-op-sociale-media/ |
| **ANP** (persbureau), via ZeelandNet | 30-10-2026 | "Zorgen bij kabinet over grondrechten bij Europese internetregels" | Aerdts: "We willen kinderen beschermen, zonder hun grondrechten onnodig te beperken." Over de minimumleeftijd: "Het kan gevolgen hebben voor de vrijheid van meningsuiting en de toegang tot informatie." Waarschuwt voor ongelijkheid bij de 'mini-accounts' voor 13- tot 15-jarigen. | https://www.zeelandnet.nl/nieuws/zorgen-bij-kabinet-over-grondrechten-bij-europese-internetregels |
| **Pointer, KRO-NCRV** (onderzoeksjournalistiek, omroep) | 15-6-2026 | "CDA geschokt door onderzoek Pointer naar Snapchatdealers: 'Als platforms verantwoordelijkheid niet nemen, moet overheid ingrijpen'" | Pointer vond via Snapchat soft- en harddrugs, vapes, lachgas, nepgeld en een wapen; aantallen staan niet op de pagina. Leidde tot Kamervragen van Zwinkels (CDA) en Van den Brink. | https://pointer.kro-ncrv.nl/cda-geschokt-onderzoek-pointer-snapchatdealers-platforms-verantwoordelijkheid-nemen-overheid-ingrijpen |
| **Binnenlands Bestuur** (vakblad openbaar bestuur; Tom Reijner) | 5-3-2026 | "Twee werelden aan één rondetafel in politiek Den Haag" | Gaat over de *eerdere* sessie met dezelfde lobbyisten (Haveman, Marchand-Huiser), toen over inmenging en desinformatie. Meta: content is overwegend "fijn, lief en leuk"; meer dan 30 miljard dollar aan veiligheidsinvesteringen sinds 2016. | https://www.binnenlandsbestuur.nl/digitaal/twee-werelden-aan-een-rondetafel-in-den-haag |
| ANP via Welingelichte Kringen (al in de input) | 4-3-2026 | "Kamer niet gerustgesteld na uitleg sociale media over algoritmes" | Zelfde patroon als in december (zie de framing). Niet opnieuw gelezen. | https://www.welingelichtekringen.nl/samenleving/kamer-niet-gerustgesteld-na-uitleg-sociale-media-over-algoritmes |

**Niet te lezen:** Nederlands Dagblad, "Pro wil verslavende algoritmen verbieden. 'We moeten niet schromen om voorop te willen lopen'". Dit kan het Pro-standpunt van Kathmann onderbouwen, maar de site blokkeert via robots.txt. https://www.nd.nl/nieuws/politiek/1337302/pro-wil-verslavende-algoritmen-verbieden-we-moeten-niet-schro

**Duiding:**
- De NOS was in deze zoekomgeving de enige gevonden verslaggever van het gesprek zelf.
- Het patroon "Kamer niet gerustgesteld" komt terug in maart (ANP, Binnenlands Bestuur) en in december (NOS). Dezelfde lobbyisten geven daarin vergelijkbare antwoorden, met schaal, investeringen en AI-moderatie als kernargumenten.
- De mediaberichtgeving rond het kabinetsstandpunt (ANP, 30 oktober) legt de nadruk op grondrechten. Die laag ontbreekt in het NOS-stuk van 9 december.

---

## Nieuwe ontwikkelingen [run 3]

- **Nog geen nieuws van 13 of 14 december gevonden** over dit onderwerp in Nederland. Het commissiedebat met Aerdts staat nog voor **woensdag 16 december** gepland (Spreekbuis, Tweede Kamer).
- **VK, 8 december 2026, gevonden in run 3 en niet in run 2:** de Britse regering heeft regelgeving aangekondigd die sociale media verplicht kinderen onder 16 een account te weigeren, "They will need to comply from 26 May 2027", met "highly effective age checks". Dit geldt alleen als het parlement instemt.
  - Ofcom consulteert deze week een conceptrichtlijn over wat een "restricted social media service" is en hoe leeftijdscontroles moeten werken.
  - Bron: https://www.ofcom.org.uk/online-safety/protecting-children/government-announces-regulations-to-raise-the-age-for-social-media-accounts-to-16
  - Het oorspronkelijke plan stond in het persbericht van DSIT van 15 juni 2026. Volgens dat persbericht vallen berichtenapps zoals WhatsApp en Signal er niet onder. Ministers: "Tech companies have had countless opportunities to keep children safe, yet they have failed to act" (Kendall). Bron: https://www.gov.uk/government/news/social-media-to-be-banned-for-under-16s-in-landmark-government-move-to-givekids-their-childhood-back
  - Dat het om 11 platforms bij naam gaat, staat alleen in niet-gevestigde koppen (legit.ng) en is **niet geverifieerd**.
- **Raad van de EU, compromistekst van 3 december 2026** (volgens de tracker van de Lisbon Council, laatst geverifieerd op 4 december; de Raadstekst zelf is niet gelezen):
  - de Raad houdt vast aan een minimumleeftijd van 15 jaar en een verbod onder 13 jaar;
  - 13- tot 15-jarigen kunnen een account onder voogdijbeheer krijgen;
  - een tijdslimiet wordt vervangen door onderbrekingen op vaste momenten en minimaal acht uur beschermde slaaptijd;
  - online games staan nog tussen haken.
  - In het Europees Parlement is IMCO de leidende commissie, met rapporteur Dóra Dávid (EPP). Er is nog geen stemming gepland. Toepassing wordt geschat op niet vóór 2028.
  - Bron: https://socialmediaban.lisboncouncil.net/kids-act-journey
- **De Commissie en Meta sloten op 30 november 2026 een akkoord** over meldingen van illegale content onder de DSA. Dit staat los van de Kids Act. Bron: dezelfde tracker; de primaire bron is niet gelezen.

---

## Bericht

- **Titel:** Kamerleden ontevreden over 'kat-en-muisspel' van Snapchat, TikTok en Meta bij bescherming kinderen
- **Id:** 10
- **Origineel:** https://nos.nl/artikel/2643039-kamerleden-ontevreden-over-kat-en-muisspel-op-sociale-media-word-er-beetje-chagrijnig-van (9 december 2026)

---

## Primaire bronnen

### A. Het rondetafelgesprek (overgenomen uit run 1)

1. **Tweede Kamer, rondetafelgesprek "Sociale media en kinderrechten", 9 december 2026.** https://www.tweedekamer.nl/debat_en_vergadering/uitgelicht/rondetafelgesprek-over-sociale-media-en-kinderrechten
   - Er waren vier blokken: Kennis, Platforms, Jong en Online, en Maatschappelijke organisaties.
   - In het platformblok zaten Snap (Cees van Koppen), TikTok (Thierry **Marchand-Huiser**), Meta (Edo Haveman), de Video Games Federatie NL en Google Nederland.
   - Op 16 december volgt een commissiedebat met staatssecretaris Aerdts. Op de agenda staan onder meer de EU-minimumleeftijd, leeftijdsverificatie en de kabinetsappreciatie van de EU Kids Act.
2. **Position papers.** https://www.tweedekamer.nl/debat_en_vergadering/commissievergaderingen/details?id=2026A07245
   - Er zijn 13 papers ingediend. Van TikTok en Google zit er geen bij.
   - De papers van Snap en Meta zijn niet gelezen.
3. **Position paper van Smartphonevrij Opgroeien:** https://www.tweedekamer.nl/downloads/document?id=2026D61838 . Daarin staat een minimumleeftijd van "ten minste 16 jaar".

### B. Het Europese traject (overgenomen uit run 1)

4. **Commissie, formele DSA-procedure tegen Snapchat (26 maart 2026).** Het onderzoek gaat over grooming, drugs, vapes en alcohol. De ACM zit in het onderzoeksteam. Er zijn nog geen bevindingen.
   - https://digital-strategy.ec.europa.eu/en/news/commission-investigates-snapchats-compliance-child-protection-rules-under-digital-services-act
   - https://www.acm.nl/nl/publicaties/acm-en-europese-commissie-bundelen-krachten-bij-dsa-onderzoek-naar-snapchat
5. **Commissie, voorlopige bevindingen over TikTok (6 februari 2026):** het verslavende ontwerp schendt de DSA. https://digital-strategy.ec.europa.eu/en/news/commission-preliminarily-finds-tiktoks-addictive-design-breach-digital-services-act
6. **Commissie, voorlopige bevindingen over Meta (29 april 2026):** Meta houdt kinderen onder 13 niet effectief buiten. https://digital-strategy.ec.europa.eu/nl/news/commission-preliminarily-finds-meta-breach-digital-services-act-failing-prevent-minors-under-13
7. **EU Kids Act, voorstel van 17 september 2026.** https://digital-strategy.ec.europa.eu/en/faqs/kids-act-explained
   - Accounts onder 13 jaar worden verboden.
   - Voor 13 en 14 jaar geldt alleen een account onder ouderlijk toezicht.
   - Vanaf 15 jaar mag een eigen account.
   - De FAQ zegt: "self-declared age is explicitly not enough". Verificatie moet gecertificeerd zijn, via een EU-app of de EUDI-wallet.

### C. Nieuw in run 2

8. **Kabinet, BNC-fiche "Verordening en mededeling inzake EU KIDS Act" (30 oktober 2026).** Het fiche is als bijlage bij een brief van de minister van Buitenlandse Zaken naar de Kamer gestuurd. Gelezen: https://zoek.officielebekendmakingen.nl/kst-1280669.pdf . Kop van het persbericht: "Kabinet steunt EU Kids Act maar uit zorgen over privacy en grondrechten", https://www.rijksoverheid.nl/actueel/nieuws/2026/10/30/kabinet-steunt-eu-kids-act-maar-uit-zorgen-over-privacy-en-grondrechten (alleen de kop gezien).
   - **Minimumleeftijd van 15 jaar** voor een zelfstandig account: het kabinet is "in beginsel positief". Het vraagt wel of die grens nodig blijft als diensten aantoonbaar veilig zijn volgens de safety-by-design-eisen.
   - **Leeftijdsverificatie:** het kabinet is "voorzichtig positief" en vindt dat "een zelfverklaring niet voldoende is". Het steunt zero-knowledge proofs en EU-certificering, maar ziet risico's voor grondrechten. Voor leeftijdsschatting op basis van gezicht of gedrag vraagt het een proportionaliteitstoets.
   - **Privacy:** het kabinet ziet "privacyrisico's bij de verplichte verificatie van ouderlijke verantwoordelijkheid". Aanbieders mogen geen structureel inzicht krijgen in de relatie tussen ouder en kind.
   - **EUDI-wallet:** het gebruik blijft "vrijwillig voor burgers". Er moet een passend alternatief zijn, eventueel offline.
   - **Proportionaliteit:** het kabinet is positief "met een aantal kanttekeningen". De twijfels gaan vooral over de minimumleeftijd en de leeftijdsbevestiging.
   - **AP:** het fiche noemt de AP alleen als toezichthouder op de AVG en op het deel van de wet over persoonsgegevens en leeftijdsbevestiging. Het fiche geeft geen inhoudelijk AP-standpunt.
9. **EDPS, opinie over de Kids Act (12 november 2026, 27 pagina's).** Gelezen via netzpolitik.org (Sebastian Meineck, 20 november 2026): https://netzpolitik.org/2026/kids-act-eu-datenschutzbehoerde-warnt-vor-alterskontrollen/ . De primaire tekst is niet gelezen. Kop van MLex: "Age checks under EU Kids Act should be necessary and proportionate, EDPS says". De EDPS steunt het doel, maar:
   - de leeftijdsgrenzen gelden te breed, ook voor diensten die nodig zijn in het dagelijks leven, en controle moet beperkt blijven tot "konkreten Funktionen";
   - controles zijn te omzeilen met een VPN of Tor;
   - mildere middelen kunnen even effectief zijn: "Schutz bedeutet nicht notwendigerweise Ausschluss";
   - de bescherming moet ook voor volwassenen gelden (verslavend ontwerp, aanbevelingssystemen);
   - controles moeten pas verplicht worden als oplossingen "tatsächlich EU-weit verfügbar" zijn;
   - leeftijdsschatting via een gezichtsscan moet uit de wet;
   - mensen zonder geschikt toestel, documenten of digitale vaardigheden mogen geen toegang verliezen;
   - de verplichte goedkeuring van contacten door ouders moet geschrapt worden;
   - de regeling houdt geen rekening met gescheiden ouders, pleeggezinnen, samengestelde gezinnen, gezinnen met ouders van hetzelfde geslacht en alleenstaande minderjarigen;
   - het voorstel brengt een risico mee van "umfassende Durchleuchtung" van privéberichten van jongeren.
10. **DSIT (VK), "Children's circumvention behaviours online" (14 juli 2026).** Uitgevoerd door BMG Research. Online enquête onder 2.299 jongeren van 11 tot 17 jaar, waarvan 2.029 representatief en 270 extra VPN-gebruikers, gehouden van 18 tot 29 mei 2026. https://www.gov.uk/government/publications/childrens-circumvention-behaviours-online/childrens-circumvention-behaviours-online
    - **39%** omzeilde minstens één leeftijdscontrole met succes, en nog eens 14% probeerde het. Samen heeft dus **53%** het geprobeerd.
    - **24%** deed zich ouder voor. De meest gebruikte methode was een valse geboortedatum (45% van die groep).
    - **10%** veranderde zijn locatie met een VPN of iets vergelijkbaars.
    - **22%** gebruikte in de afgelopen drie maanden een VPN.
    - Ouders hielpen bij 4% van de omzeilingen.
    - De cijfers zijn zelfgerapporteerd. Het rapport bevat een interne inconsistentie: 50% of 59% van de omzeilers leerde het van vrienden.
11. **Kamervragen van Al Biyati (FvD) en antwoorden van Aerdts.** De Kamervragen zelf zijn niet gelezen, alleen de weergaven:
    - de vragen van 17 september 2026: https://www.security.nl/posting/953486 en https://fvd.nl/nieuws/leeftijdsgrens-voor-social-media-al-biyati-fvd-stelt-kamervragen ;
    - de antwoorden van 3 november 2026: https://www.security.nl/posting/960139 .
    - Aerdts antwoordt dat het gebruik van de EDI-wallet "vrijwillig" blijft. Gebruikers moeten "de vrijheid hebben om hun voorkeursmethode te kiezen".
    - Leeftijdscontrole mag geen middel worden voor bredere identificatie of permanente monitoring.
    - Anoniem of pseudoniem internetgebruik is belangrijk voor de vrijheid van meningsuiting, maar mag niet worden misbruikt voor strafbare feiten.
    - Omzeilen met een VPN is "niet volledig te voorkomen", maar de norm heeft volgens haar wel effect.
    - "er momenteel geen voorstel ligt voor het invoeren van een verplichte digitale identiteit".

**Nog steeds niet gevonden: het LUMC-onderzoek.** In run 1 is één extended zoekopdracht gedaan, in run 2 twee extra (één standard, één extended). Er is geen publicatie, persbericht, methode of steekproef gevonden. De resultaten gaan steeds over de ACM-zaak, de artsen van Stichting Rookpreventie Jeugd uit 2025 en Trimbos-cijfers over smaakjesvapes. Mogelijk is het onderzoek nog niet gepubliceerd of alleen aan NOS gepresenteerd. Dat is *niet vastgesteld*.

### D. Nieuw in run 3

12. **Meta, position paper voor het rondetafelgesprek** (gelezen): https://www.tweedekamer.nl/downloads/document?id=2026D61229
    - Het paper noemt **geen expliciete minimumleeftijd**. Het pleit niet schriftelijk voor een Europees verbod tot 14 jaar; dat zei Haveman volgens de NOS mondeling.
    - Meta pleit voor "privacyvriendelijke leeftijdsverificatie" via **leeftijdssignalen op apparaatniveau, gedeeld via een API**. Dit moet bestaande leeftijdsbepaling aanvullen. Meta noemt Utah, Brazilië en Singapore, waar wetgeving verificatie op het niveau van het besturingssysteem of de app store regelt. Meta wil ook een grote rol voor de EU-app.
    - Het paper noemt geen drugs- of vape-dealers. Er staan geen onderzoeksresultaten in, alleen beleidsparameters: een melding na 60 minuten per dag, een slaapmodus van 22:00 tot 07:00, en "miljoenen extra tieners" zonder cijfer.
13. **Bits of Freedom, handhavingsverzoek bij de ACM tegen Snapchat** (Lotje Beek, 26 maart 2026): https://www.bitsoffreedom.nl/2026/03/26/we-filed-a-request-for-enforcement-with-regards-to-snapchat/
    - De grond is het DSA-verbod op manipulatief ontwerp.
    - Het gaat om "fake friend"-notificaties, notificaties met onjuiste informatie, en notificaties die ten onrechte als tijdgevoelig zijn gemarkeerd en daardoor de "niet storen"-modus omzeilen.
    - De onderbouwing is een technisch onderzoek uit november 2025. Een vervolgrapport over gamification verscheen in februari en maart 2026; dat is niet gelezen.
14. **Motie-Leijten 21501-33 nr. 986**, "niet instemmen met de Raadsconclusie over de Europese digitale identiteit": **aangenomen**. De datering die de fetch gaf, is niet eenduidig: de stemming staat op 1 december 2022, maar de motie zou zijn ingediend bij het tweeminutendebat over de Telecomraad van 6 december 2022.
    - Voor: SP, GroenLinks, BIJ1, Volt, DENK, PvdA, PvdD, Omtzigt, ChristenUnie, SGP, BBB, JA21, PVV, FVD en Groep Van Haga.
    - Motie nr. 988 (de invoering van de e-wallet in 2023 pauzeren) is verworpen.
    - De letterlijke verzoektekst is niet gelezen.
    - Bronnen: https://zoek.officielebekendmakingen.nl/h-tk-20222023-30-11.pdf ; https://www.tweedekamer.nl/kamerstukken/plenaire_verslagen/kamer_in_het_kort/interpellatie-leijten-over-de-europese-digitale
15. **EDPS-opinie 36/2026:** Raadsdocument ST 16029/26 (17 november 2026) is alleen de begeleidende nota waarmee de opinie is doorgestuurd. De opinie zelf zat er niet bij. https://data.consilium.europa.eu/doc/document/ST-16029-2026-INIT/en/pdf

**LUMC-onderzoek, stand na run 3:** in run 3 zijn twee extra gerichte zoekpogingen gedaan (een extended zoekopdracht en een zoekopdracht op site:lumc.nl), plus een fetch van de NOS-video. Ook die leverden geen publicatie, persbericht, methode of steekproef op. Over drie runs zijn het vijf zoekpogingen. Dit onderwerp is **verzadigd**. Wel gevonden: een LUMC-bericht uit 2026, "Ruim 26.000 SEH-bezoeken per jaar mogelijk voorkomen door aanpak nicotinegebruik", dat over iets anders gaat (https://www.lumc.nl/actueel/2026/ruim-26.000-seh-bezoeken-per-jaar-mogelijk-voorkomen-door-aanpak-nicotinegebruik, alleen de kop gezien).

---

## Claimtoets

| # | Claim | Status | Onderbouwing |
|---|---|---|---|
| 1 | Rondetafelgesprek op 9 december met Snap, TikTok, Meta, Google, VGFN, Unicef, Trimbos, Rathenau, Offlimits e.a. | **gedocumenteerd** | Pagina van de Tweede Kamer. |
| 2 | De platforms zeggen hard te werken om schadelijke content weg te houden | **gedocumenteerd als uitspraak** | Dit is zelfrapportage. De voorlopige DSA-bevindingen tegen TikTok en Meta en de formele procedure tegen Snap zetten er vraagtekens bij. |
| 3 | TikTok: ~100 miljoen video's per dag, steeds meer AI-moderatie | **gedocumenteerd als uitspraak** | Het getal komt van TikTok zelf. NOS kort de naam af: volgens de Kamer heet de woordvoerder Marchand-Huiser. |
| 4 | Zwinkels (CDA) vroeg naar skinnytok | **gedocumenteerd** (NOS) | |
| 5 | Snap noemt de strijd tegen dealers een "kat-en-muis-spel" | **gedocumenteerd** (NOS) | Het is Snaps eigen metafoor (zie Belangen en framing). |
| 6 | Snap kan privéberichten alleen na een melding bekijken | **aannemelijk** | Dit is Snaps juridische lezing. Wel relevant: de EDPS waarschuwt juist *tegen* het doorlichten van privéberichten van jongeren. De Kamer vraagt dus om iets waar de EDPS voor waarschuwt (zie Andere kant). |
| 7 | LUMC: jongeren zeggen dat nicotine via Snapchat (steeds) makkelijk te kopen is; dealers worden als "mogelijke vriend" voorgesteld | **aannemelijk, niet verifieerbaar** | Na vijf gerichte zoekpogingen over drie runs is geen primaire bron gevonden. De NOS-video zegt alleen "nog altijd makkelijk". Het verhaal past bij de ACM- en EU-zaak en bij het Pointer-onderzoek (juni 2026), maar "steeds makkelijker" is een vage kwantificering zonder cijfers. [run 3] |
| 8 | Kathmann (Pro) | **gedocumenteerd** | Pro staat voor Progressief Nederland, de nieuwe naam van GroenLinks-PvdA sinds maart 2026. |
| 9 | Rajkowski (VVD): "chagrijnig", wil geen minimumleeftijd | **gedocumenteerd** (NOS) | |
| 10 | Meta steunt een Europees verbod onder 14 jaar | **gedocumenteerd als mondelinge uitspraak, nuance nodig** | [run 3] Het schriftelijke Meta-paper noemt *geen* minimumleeftijd en legt de nadruk op leeftijdssignalen op apparaatniveau en de EU-app. Daarmee schuift Meta de verificatielast deels naar het besturingssysteem en de app store. Meta wordt zelf voorlopig verweten zijn grens van 13 jaar niet te handhaven. |
| 11 | De Commissie overweegt een verbod voor kinderen van 14 en jonger | **deels onjuist of onvolledig** | Het is een concreet voorstel (de Kids Act, 17 september 2026). Daarin geldt een verbod onder 13, een account onder toezicht voor 13 en 14 jaar en een eigen account vanaf 15. Het kabinet steunt een grens van 15 jaar in beginsel (BNC-fiche). [run 3] De compromistekst van de Raad van 3 december houdt ook vast aan 15 jaar (Lisbon Council-tracker). |
| 12 | EU-onderzoek naar grooming op Snapchat | **gedocumenteerd, breder dan gemeld** | Het onderzoek gaat ook over drugs, vapes en alcohol. De ACM is mede-onderzoeker. |
| 13 | EU-onderzoek naar verslavend ontwerp bij TikTok | **onvolledig** | Er zijn al voorlopige bevindingen (6 februari 2026). |
| 14 | Reeks met een debat op 16 december met Aerdts | **gedocumenteerd** (debat 16 december) | De briefings van 1 en 3 december zijn niet gecontroleerd. |
| 15 | Artsen stapten in 2025 naar de ACM | **gedocumenteerd** | Stichting Rookpreventie Jeugd. De ACM startte op 9 en 10 september 2025 een onderzoek. |

---

## Andere kant van het verhaal

### 1. Platforms en wetenschappers over het doel (samengevat uit run 1)

- **De platforms**
  - Ze wijzen op schaal (TikTok) en op privacybeperkingen (Snap).
  - Meta wil één EU-regel.
  - **Belang:** de last verschuiven naar app stores, ouders of de EU-app.
  - Meta's steun voor een grens weegt daarom *niet* zwaar als uitspraak "tegen eigen belang".
- **Kinderrechtenjuristen en het NJi tegen een verbod**
  - Liefaard (Leiden) wijst op participatie- en informatierechten uit het VN-Kinderrechtenverdrag.
  - Het NJi zegt "reguleren is beter dan leeftijdsgrens".
- **Voorstanders van een strengere grens**
  - Smartphonevrij Opgroeien wil 16 jaar.
  - Een brandbrief van artsen uit 2025.
  - Hun bewijsclaim is selectief. De literatuur over oorzakelijke effecten is gemengd. Dat is niet verder uitgezocht.

### 2. Kritiek op de middelen: wie deelt het doel maar niet de uitvoering?

**Toezichthouders**
- **EDPS (12 november 2026)** — *nieuw*
  - Dit is het zwaarste institutionele tegengeluid tot nu toe. Het komt van een EU-instelling die zelf onderdeel is van het wetgevingsproces.
  - De EDPS verwerpt leeftijdscontrole niet. Wel wil hij:
    - een smallere reikwijdte;
    - geen leeftijdsschatting via een gezichtsscan;
    - verplichting pas als de techniek EU-breed beschikbaar is;
    - geen verplichte goedkeuring van contacten door ouders;
    - expliciete garanties voor mensen zonder ID, toestel of digitale vaardigheden;
    - geen doorlichting van privéberichten.
  - **Belang:** institutioneel en grondrechtelijk. Er is geen commercieel belang.
  - **Status:** *gedocumenteerd* via een secundaire bron. De primaire opinie is niet gelezen.
- **EDPB, Verklaring 1/2025** (run 1)
  - Leeftijdsgarantie mag "geen aanvullende middelen bieden om natuurlijke personen te identificeren".
  - Dit zijn randvoorwaarden, geen verbod.
- **Autoriteit Persoonsgegevens** — *gericht gezocht, niets gevonden*
  - Na drie zoekpogingen (run 1 en run 2) is geen eigen AP-publicatie of AP-reactie op de Kids Act of op verplichte leeftijdsverificatie gevonden.
  - Het BNC-fiche noemt de AP alleen als toezichthouder.
  - "Niet gevonden" betekent hier dus: er is geen openbaar AP-standpunt gevonden. Het betekent *niet* dat de AP geen mening heeft.

**Nederlandse burgerrechtenorganisaties**
- **Bits of Freedom** (Lotje Beek, 4 december 2024), gelezen in run 2
  - Een wettelijke grens "would require strict age verification".
  - Bits of Freedom wil niet dat Meta of Google toegang krijgen tot paspoorten.
  - Verificatie via bank of DigiD kan nog steeds de exacte geboortedatum lekken.
  - Het sluit mensen zonder geldig paspoort uit.
  - Ook volwassenen lijden onder verslavend ontwerp.
  - **Alternatief:** verslavende mechanismen, manipulatieve algoritmes en schadelijke verdienmodellen verbieden (DSA, DMA, consumentenrecht).
  - **Kanttekening:** het stuk is van vóór de Kids Act en het tokenmodel van de EU. Een specifieke reactie van Bits of Freedom op de Kids Act is *niet gevonden*. In run 1 meldde EDRi wel dat Bits of Freedom procedeert tegen Meta.
  - **Belang:** missie en pleitrol, zonder commercieel belang.
- **Privacy First** ("Too young for TikTok?", 16 juni 2025) — *nieuw*
  - Privacy First is tegen een algemeen verbod: "respecting children's privacy and autonomy in the first place".
  - Opvallend: Privacy First noemt een **Europese leeftijdsverificatie-app** als *acceptabel alternatief*, mits er geen gevoelige gegevens worden gedeeld ("privacy by design").
  - Gezichtsherkenning en vingerafdrukken roepen volgens Privacy First "(too) many privacy questions" op.
  - **Betekenis:** Privacy First wijst verificatie niet principieel af. Dat is minder vergaand dan EFF ("however they're designed, age gates undermine civil liberties").
- **Bits of Freedom over Snapchat** [run 3]
  - BoF diende op 26 maart 2026 een **handhavingsverzoek bij de ACM** in tegen de manipulatieve notificaties van Snapchat (DSA).
  - Dit is de route die BoF voorstaat: het **ontwerp** aanpakken in plaats van een leeftijdsgrens. Het laat zien dat het tegengeluid op de middelen niet tegen bescherming is, maar een ander instrument kiest.
  - Of de ACM al op het verzoek heeft beslist, is *niet gevonden*.
- **Vrijschrift:** één gerichte zoekopdracht leverde geen publicatie over leeftijdsverificatie op.
- **IViR** (Leerssen en Van Hoboken, run 1)
  - Universele verificatie is disproportioneel.
  - De infrastructuur is in Nederland "not yet ready".

**Internationale burgerrechten- en techorganisaties**
- **EDRi en EFF** (run 1)
  - Ze waarschuwen voor een tweedeling op internet, uitsluiting en surveillance-infrastructuur.
  - Zero-knowledge proofs staan in de blueprint als "SHOULD" en niet als "SHALL", dus ze zijn niet verplicht.
  - Er is geen uitzondering voor het mkb.
- **Internet Society** (David Frautschy, 12 oktober 2026) — *nieuw*
  - De Internet Society erkent het doel: "an important and legitimate policy objective".
  - "Every age gate introduced to protect children also creates a gate that adults must pass through."
  - Een tokensysteem is "not a good solution *per se*" vanwege tracking en profilering.
  - Credentials mogen geen verplichte "internet badge" worden.
  - **Alternatief:** veiliger ontwerp. Daarbij verwijst de organisatie *wel* positief naar de minimale gegevensverzameling in de blueprint van de Commissie.
- **Mozilla** (Svea Windwehr, 17 juli 2026) — *nieuw*
  - Mozilla zegt dat het "support safer spaces for minors".
  - Volgens Mozilla zijn "age restrictions are not an effective policy tool". Als bewijs noemt Mozilla dat een derde van de Britse kinderen de controles omzeilt. Dat klopt met de DSIT-studie (39% met succes).
  - Mozilla waarschuwt tegen VPN-beperkingen. VPN's zijn volgens Mozilla "an essential privacy and security resource".
  - **Alternatief:** DSA-handhaving (Mozilla noemt zelf de bevindingen tegen Meta en TikTok), een verbod op dark patterns via de Digital Fairness Act, en privacy als standaardinstelling.
  - **Belang:** Mozilla maakt een browser en heeft er belang bij dat toegangscontrole niet bij het besturingssysteem of de app store komt te liggen.
- **Open Rights Group, gezamenlijke verklaring (VK, mei 2026)** — *nieuw*. https://www.openrightsgroup.org/app/uploads/2026/05/UK-joint-statement-against-age-gates.pdf
  - Er zijn 19 ondertekenaars, onder wie **Tor Project**, **Mozilla**, EFF, Internet Society, Index on Censorship, Big Brother Watch en Open Rights Group.
  - Ook **commerciële VPN- en privacybedrijven** tekenden: ExpressVPN, IPVanish, Mullvad, Proton, Tuta en de VPN Trust Initiative.
  - Kernzinnen:
    - "hinges on all users having to verify their ages, not just young people";
    - "age assurance mandates risk cementing the dominance of gatekeeper app stores".
  - **Belangen:** zes van de 19 ondertekenaars hebben een direct omzetbelang bij VPN-gebruik. Dat maakt de verklaring niet onwaar, maar het hoort erbij.
  - **Signal, Wikimedia en Access Now staan *niet* op de lijst.**
- **Tor Project:** er is geen eigen publicatie gevonden. Tor is alleen bekend als medeondertekenaar van de ORG-verklaring. De EDPS noemt Tor als omzeilingsmiddel.
- **Signal:** alleen koppen gezien, onder meer Breitbart (25 maart 2026, "Signal CTO … age verification privacy risk to minors") en The Star (12 juni 2026, Whittaker dreigt met vertrek uit het VK om scanning op het toestel). De inhoud is *niet geverifieerd*. Het dreigen met vertrek gaat over het scannen van content, niet over leeftijdsverificatie.
- **Access Now:** één gerichte zoekopdracht leverde geen standpunt over de Kids Act op. Ook dit is *niet gevonden*.

### 3. Fundamentele oppositie en Nederlandse politiek

- **Forum voor Democratie (Iem Al Biyati)**, Kamervragen van 17 september 2026. Dit is *nieuw* en het enige Nederlandse Kamerlid in dit dossier dat het kader fundamenteel bevraagt.
  - **Argumenten:**
    - opvoeding is "in de eerste plaats de verantwoordelijkheid … van de ouders en niet van de overheid";
    - verificatie is een "directe inbreuk op de privacy van internetgebruikers" en een "opstapje" naar de Europese Digitale Identiteit;
    - waarom geldt er geen leeftijdsverificatie voor tv, waaronder de publieke omroep?;
    - is er een risico dat platforms "uit voorzorg alle gebruikers om verificatie vragen"?;
    - kan het bereik verbreed worden naar "social media+" (AI, games, berichtenapps)?;
    - er ontstaat een ongelijk speelveld voor partijen die vooral via sociale media kiezers bereiken.
  - **Alternatief van FvD:**
    - een *nationale* verificatie met zero-knowledge proofs (alleen ja/nee), niet gekoppeld aan de EUDI-wallet;
    - drie voorwaarden: geen verplichte of centraal gekoppelde digitale identiteit, anonieme toegang voor volwassenen blijft, en de nationale soevereiniteit blijft intact.
  - **Toets:**
    - *"Uit voorzorg iedereen verifiëren"*: **aannemelijk**. Dit sluit aan bij het "gate that adults must pass through"-argument van EDRi en de Internet Society, en bij de verificatieplicht voor bestaande accounts in de Kids Act.
    - *Function creep naar social media+*: **aannemelijk** risico. Ook de EDPS vindt de reikwijdte al te breed.
    - *"Opstapje naar digitale identiteit"*: **speculatief** als intentie. Aerdts antwoordt dat het gebruik van de wallet vrijwillig blijft en dat er geen voorstel ligt voor een verplichte digitale identiteit. Het BNC-fiche eist een offline alternatief. Of "vrijwillig" in de praktijk vrijwillig blijft als certificering verplicht is, is niet vast te stellen (zie Wynia's Week, run 1).
    - *Ongelijk speelveld voor partijen*: **zwak onderbouwd** als direct effect. Dit is mijn eigen afleiding, geen bron: de grens geldt voor jongeren onder 15 of 16, die niet mogen stemmen. Een effect op kiezers loopt alleen via drempels voor volwassenen bij verificatie, en dat is niet aangetoond.
    - *Vergelijking met tv*: retorisch sterk, maar er is geen weerlegging gevonden. De Mediawet en NICAM/Kijkwijzer zijn een andere vorm van leeftijdsregulering. Dat is niet nader onderzocht.
    - *Inconsistentie*: FvD stelt zelf een verificatiesysteem met zero-knowledge proofs voor. Dat ligt technisch dicht bij wat de blueprint van de Commissie belooft, alleen dan nationaal. Het bezwaar gaat dus vooral over soevereiniteit en verplichting, niet over verificatie als zodanig.
  - **Belang:** FvD heeft een soevereinistische en anti-EU-agenda en bereikt zijn achterban vooral via sociale media.
  - **Weergave in de media:** sympathiserende media brachten dit als "FVD sloopt plan voor leeftijdscontrole" (Dagelijkse Standaard, alleen de kop). Dat is overtrokken: het gaat om Kamervragen, niet om een verworpen plan.
- **VVD (Rajkowski)** is in het NOS-stuk tegen een minimumleeftijd, maar op andere gronden (zie claim 9). Of de VVD-fractie als geheel die lijn volgt, is niet onderzocht.
- **Eerste Kamer, moties-Ceder/Six en Diederik van Dijk (EU-behandeling, 30 september 2025).** Alleen de URL's zijn gezien. De inhoud kon niet worden gelezen, omdat eerstekamer.nl in deze omgeving geblokkeerd is. Het is *niet vastgesteld* of ze over leeftijdsverificatie of de EUDI-wallet gaan.
- **Claim uit alternatieve media dat het kabinet de wens van de Tweede Kamer negeert** [run 3, nu getoetst]:
  - **Wat NieuwRechts zegt** (Marit Nubé, 15 september 2026):
    - De Kamer nam "eerder juist een motie aan tegen de komst van de digitale identiteit", en het voorstel voor leeftijdsverificatie gaat "rechtstreeks in tegen de wil van de Tweede Kamer".
    - Het stuk noemt geen motienummer.
    - Als bron noemt het de eigen 'stepping stone'-tekst van de Commissie (de blueprint noemt de leeftijdsapp een opstap naar de EUDI-wallet), de aanbeveling van de Commissie (EU) 2026/1035 (een verificatieoplossing klaar eind 2026), IViR en een tweet van FvD-Kamerlid Van Houwelingen ("achterdeurtje").
    - Het citeert Aerdts in *Hart van Nederland* met "Volgens mij wil ik dat helemaal niet", zonder link en zonder dat de context is na te gaan.
  - **Toets:**
    - De bedoelde motie is vrijwel zeker motie-Leijten 21501-33 nr. 986 (zie primaire bron 14). Die is **aangenomen** met een brede meerderheid van links tot rechts. Alleen VVD, D66 en CDA stemden tegen.
    - De kern "de Kamer zei nee" heeft dus een **gedocumenteerde basis**.
    - Er zijn drie nuances:
      - (a) de motie dateert van eind 2022 en ging over de Raadsconclusie over de *eIDAS/EUDI-verordening* zelf, niet over leeftijdsverificatie voor sociale media;
      - (b) een motie om de invoering te pauzeren is verworpen;
      - (c) volgens de antwoorden van Aerdts en het BNC-fiche blijft het gebruik van de wallet voor leeftijdsverificatie *vrijwillig*, met een alternatief.
    - De koppeling "motie van 2022, dus het kabinet negeert de Kamer bij leeftijdsverificatie" is daarom een **interpretatie** (aannemelijk als politieke lezing, niet als feitelijke schending). De Commissie zelf noemt de app wel een opstap naar de wallet. Daardoor is het function-creep-argument geen verzinsel.
    - Of de EUDI-verordening na de motie toch is aangenomen en hoe Nederland stemde, is in deze run **niet nagezocht**.
  - **NineForNews** ("De Tweede Kamer zei nee. Toch komt het systeem er") is niet gelezen. Het gaat waarschijnlijk om dezelfde motie, maar dat is niet vastgesteld.
- **Overgenomen uit run 1:**
  - Reform UK (intrekking van de Online Safety Act);
  - ECR/Złotowski (subsidiariteit);
  - het Europese burgerinitiatief "Stop Killing The Internet";
  - Wynia's Week (Vervloed, juli 2026, over "vrijwillig wordt onmisbaar"). Een tweede Wynia's Week-stuk is als kop gezien: "…waarom dit verbod voor kinderen uitmondt in censuur voor iedereen". Dat is niet gelezen.
  - Kleine Britse fora;
  - Wikimedia tegen de Britse regering;
  - de Savile-opmerking van minister Kyle als voorbeeld van wegzetten in plaats van weerleggen.

### 4. Weerleggingen van de kritiek

- **Kabinet (BNC-fiche en de antwoorden van Aerdts)**
  - Erkent de privacyrisico's.
  - Eist zero-knowledge proofs, certificering, een vrijwillige wallet met een offline alternatief, en geen bredere identificatie of monitoring.
  - Dit weerlegt de meeste "verplichte digitale ID"-claims **op beleidsniveau**. Het is geen garantie voor de uitvoering. Het kabinet heeft ook geen meetbare toezeggingen gedaan over bijvoorbeeld onkoppelbaarheid.
  - Het kabinet vraagt zelf of de leeftijdsgrens nog nodig is als diensten aantoonbaar veilig zijn. Dat ligt opvallend dicht bij het "pak het ontwerp aan"-argument van de critici.
- **Commissie (blueprint en Kids Act, run 1):** een tokenmodel geeft alleen "ouder dan X: ja/nee". De uitgever ziet niet waar het bewijs wordt gebruikt.
- **De tegenwerping van EDRi en de Internet Society:** zero-knowledge proofs zijn niet verplicht, credentials bevatten unieke identifiers, en een token is "not a good solution *per se*". Dit punt is **onbeslist**: het ontwerp is beloofd, maar niet onafhankelijk bewezen.
- **Werkt het? Het VK geeft gemengd bewijs.**
  - Pornobezoek daalt (Ofcom).
  - Tegelijk omzeilt 39% van de kinderen minstens één controle met succes (DSIT/BMG, zelfrapportage).
  - Aerdts erkent dat omzeilen "niet volledig te voorkomen" is.
  - Beide kanten hebben hier dus deels gelijk: de norm vermindert toegang, maar sluit kinderen niet buiten.

### 5. Geraakte groepen zonder podium (bijgewerkt)

- **Volwassenen zonder ID, toestel of digitale vaardigheden.**
  - Run 1 stelde dat alleen EDRi en EFF hen noemden. Nu eisen **ook de EDPS en het kabinet** (offline alternatief) expliciet waarborgen voor deze groep.
  - Hoe groot de groep is, is nog steeds niet gekwantificeerd.
- **Kinderen in niet-traditionele gezinnen** (gescheiden ouders, pleeggezinnen, samengestelde gezinnen, gezinnen met ouders van hetzelfde geslacht, alleenstaande minderjarigen) — *nieuw*, door de EDPS genoemd.
  - Het verplichte ouderlijke toezicht en de ouderverificatie zijn voor hen een **aannemelijk** knelpunt.
  - Ook het kabinet ziet privacyrisico's bij de verificatie van ouderlijke verantwoordelijkheid.
- **Jongeren zelf.** Buiten de LUMC-respondenten en de DSIT-enquête komen ze in het NOS-stuk niet aan het woord.

---

## Belangen en framing

- **De NOS-framing** (Kamer chagrijnig, platforms schieten tekort) sluit aan bij de voorlopige bevindingen van toezichthouders. Er zijn drie kanttekeningen:
  - Het Europese traject is verder dan het stuk suggereert. Er ligt een concreet wetsvoorstel, het kabinet heeft al een appreciatie gegeven, en de EDPS heeft een opinie gepubliceerd.
  - De leeftijd "14 en jonger" is onnauwkeurig.
  - Het hele middelen- en grondrechtendebat ontbreekt: verplichte verificatie voor iedereen, en de waarschuwing van de EDPS tegen het doorlichten van privéberichten.
  - **De Kamer en de toezichthouders duwen hier in tegengestelde richtingen.** De Kamerleden willen dat platforms *meer* kijken en modereren, en Snap zegt privéberichten niet te kunnen inzien. De EDPS waarschuwt juist tegen het doorlichten van privéberichten van jongeren. Die spanning laat het stuk weg.
- **"Kat-en-muisspel"** is Snaps eigen metafoor. Die presenteert het probleem als onvermijdelijk, terwijl de Commissie juist kijkt naar ontwerpkeuzes zoals vriendsuggesties.
- **Wie wint wat:**

| Partij | Kant | Wat wint zij? |
|---|---|---|
| Commissie en kabinet | voor | Regelgevende macht, gebruik van de EUDI-wallet (eigen infrastructuur), politiek krediet bij ouders |
| Verificatieleveranciers | voor | Een verplichte markt (VK: >69 mln controles per halfjaar) |
| Meta | gedeeltelijk voor | De last gaat naar app stores of de EU-app |
| Kinderrechten- en ouderorganisaties | voor | Beleidsinvloed en missie |
| VPN- en privacybedrijven (Proton, Mullvad, ExpressVPN, IPVanish, Tuta) | tegen | Direct omzetbelang. Zij tekenden de ORG-verklaring mee. |
| EDRi, EFF, ORG, Bits of Freedom, Internet Society | tegen | Missie, fondsenwerving, beleidsrol |
| Mozilla en Tor | tegen | Een open web, en de rol van de browser tegenover het besturingssysteem of de app store |
| FvD, Reform UK, ECR | tegen | Electoraal bereik en een soevereiniteitsagenda |
| EDPS | voorwaardelijk | Institutionele rol als bewaker van grondrechten. Geen commercieel belang. |

---

## Ontbrekende context

- [run 3] **Andere media**: van het gesprek zelf is alleen NOS-verslaggeving gevonden. Het grondrechtenperspectief dat het ANP op 30 oktober bracht (Aerdts: de minimumleeftijd "kan gevolgen hebben voor de vrijheid van meningsuiting"), ontbreekt in het NOS-stuk.
- [run 3] Het **Meta-paper** noemt geen leeftijdsgrens, maar wel verificatie op apparaatniveau. NOS maakt dit niet zichtbaar.
- [run 3] **Pointer (KRO-NCRV, juni 2026)** deed eigen onderzoek naar dealers op Snapchat, en de Kamer stelde vragen. Het gaat om een eerder signaal, niet alleen om het LUMC.
- [run 3] **BoF-handhavingsverzoek bij de ACM** (maart 2026), naast de klacht van de artsen uit 2025. Bij de ACM liggen dus meerdere verzoeken over Snapchat.
- [run 3] **Raadscompromis van 3 december** (15 jaar) en **het Britse besluit van 8 december** (onder 16, vanaf 26 mei 2027). Dit is relevante vergelijkende context voor het debat van 16 december.

- De **EU Kids Act** als concreet voorstel, en het **BNC-fiche** van 30 oktober 2026, waarin het kabinet een grens van 15 jaar in beginsel steunt en voorzichtig positief is over verificatie.
- De **EDPS-opinie** van 12 november 2026 met tien kritiekpunten.
- **Omzeilingsdata uit het VK** (DSIT/BMG, juli 2026): 39% omzeilt met succes.
- De voorlopige bevindingen tegen **Meta** (de grens van 13 jaar), relevant om Havemans pleidooi te wegen.
- Google, de VGFN, Odido en het kennisblok zaten aan tafel, maar ontbreken in het artikel.
- De Kamervragen van **FvD** en de antwoorden van Aerdts over anonimiteit en de wallet. Dit is het enige openbare fundamentele tegengeluid vanuit de Kamer dat in dit dossier is gevonden.

## Open vragen

1. Wat zijn methode, steekproef, cijfers en publicatiestatus van het **LUMC-onderzoek**? Na vijf zoekpogingen over drie runs is niets gevonden (verzadigd).
2. Heeft de **AP** een eigen standpunt over de Kids Act of over verplichte leeftijdsverificatie? Er is geen openbaar standpunt gevonden.
3. Wat staat er letterlijk in de primaire **EDPS-opinie 36/2026**? Hier is via netzpolitik geciteerd. Het Raadsdocument ST 16029/26 bevat alleen de begeleidende nota.
4. **"De Kamer zei nee":** grotendeels opgehelderd: het gaat om motie-Leijten 21501-33 nr. 986 (aangenomen). Nog open zijn de letterlijke verzoektekst, het vervolg (hoe Nederland uiteindelijk stemde over de EUDI-verordening), wat NineForNews precies bedoelt, en de moties-Ceder/Six en Diederik van Dijk in de Eerste Kamer.
5. Waar staan **Signal** en **Access Now** inhoudelijk? Gaat het Signal-standpunt over leeftijdsverificatie of alleen over scanning? Heeft **Vrijschrift** iets gepubliceerd?
6. Welke technische benaderingen stelt Mozilla voor in deel 2, bijvoorbeeld leeftijdssignalen van browser of besturingssysteem?
7. Zitten **zero-knowledge proofs** inmiddels verplicht in de blueprint of de Kids Act? En hoe zit het met de afhankelijkheid van attestatie door Google en Apple? (overgenomen uit run 1)
8. **Uitsluiting gekwantificeerd:** hoeveel volwassenen in Nederland hebben geen geldig ID of geen geschikte smartphone?
9. Het Meta-paper is gelezen en noemt geen leeftijd. Wat staat er in het **Snap-paper**? En wat heeft de ACM gedaan met het handhavingsverzoek van BoF?
11. [run 3] Wat levert het **commissiedebat van 16 december** op: moties, toezeggingen van Aerdts, partijstandpunten over 15 of 16 jaar?
12. [run 3] Berichtten andere gevestigde media (dagbladen, RTL, BNR) over het gesprek van 9 december? In deze zoekomgeving is dat niet gevonden.
10. Komt er een **chilling effect**? Daar is aan geen van beide kanten iets over gemeten.

---

## Bronnenlijst

**Bericht en Kamer**
- NOS, 9 december 2026: https://nos.nl/artikel/2643039-kamerleden-ontevreden-over-kat-en-muisspel-op-sociale-media-word-er-beetje-chagrijnig-van
- Tweede Kamer, rondetafelgesprek: https://www.tweedekamer.nl/debat_en_vergadering/uitgelicht/rondetafelgesprek-over-sociale-media-en-kinderrechten
- Tweede Kamer, position papers: https://www.tweedekamer.nl/debat_en_vergadering/commissievergaderingen/details?id=2026A07245
- Smartphonevrij Opgroeien: https://www.tweedekamer.nl/downloads/document?id=2026D61838

**EU en toezichthouders**
- Commissie, DSA-procedure Snapchat: https://digital-strategy.ec.europa.eu/en/news/commission-investigates-snapchats-compliance-child-protection-rules-under-digital-services-act
- ACM, DSA-onderzoek Snapchat: https://www.acm.nl/nl/publicaties/acm-en-europese-commissie-bundelen-krachten-bij-dsa-onderzoek-naar-snapchat
- Commissie, voorlopige bevindingen TikTok: https://digital-strategy.ec.europa.eu/en/news/commission-preliminarily-finds-tiktoks-addictive-design-breach-digital-services-act
- Commissie, voorlopige bevindingen Meta: https://digital-strategy.ec.europa.eu/nl/news/commission-preliminarily-finds-meta-breach-digital-services-act-failing-prevent-minors-under-13
- Kids Act FAQ: https://digital-strategy.ec.europa.eu/en/faqs/kids-act-explained
- Commissie, blueprint v2: https://digital-strategy.ec.europa.eu/en/news/commission-releases-enhanced-second-version-age-verification-blueprint
- EDPB, Verklaring 1/2025: https://www.edpb.europa.eu/system/files/2025-07/edpb_statement_20250211ageassurance_nl.pdf
- netzpolitik.org over de EDPS-opinie (20 november 2026): https://netzpolitik.org/2026/kids-act-eu-datenschutzbehoerde-warnt-vor-alterskontrollen/
- MLex, EDPS (alleen de kop): https://www.mlex.com/mlex/articles/2549746

**Kabinet**
- BNC-fiche EU KIDS Act (30 oktober 2026): https://zoek.officielebekendmakingen.nl/kst-1280669.pdf
- Rijksoverheid, 30 oktober 2026 (alleen de kop): https://www.rijksoverheid.nl/actueel/nieuws/2026/10/30/kabinet-steunt-eu-kids-act-maar-uit-zorgen-over-privacy-en-grondrechten
- Rijksoverheid, 11 september 2026: https://www.rijksoverheid.nl/actueel/nieuws/2026/09/11/kabinet-pleit-in-europa-voor-minimumleeftijd-voor-sociale-media
- Security.NL, antwoorden van Aerdts (3 november 2026): https://www.security.nl/posting/960139/Aerdts:+Europese+digitale+ID+voor+online+leeftijdsverificatie+blijft+vrijwillig

**Nederlandse politiek en alternatieve media**
- FvD, Kamervragen van Al Biyati (21 september 2026): https://fvd.nl/nieuws/leeftijdsgrens-voor-social-media-al-biyati-fvd-stelt-kamervragen
- Security.NL, Kamervragen over anonimiteit (17 september 2026): https://www.security.nl/posting/953486/Kamervragen+over+leeftijdsverificatie+en+anoniem+gebruik+van+internet
- Dagelijkse Standaard (alleen de kop): https://www.dagelijksestandaard.nl/politiek/fvd-iem-al-biyati-sociale-media-leeftijdsgrens-ouders-digitale-id-aerdts
- NieuwRechts (niet gelezen): https://nieuwrechts.nl/113080-kabinet-verwelkomt-opstapje-naar-digitale-identiteit-leeftijd-negeert-wens-van-de-tweede-kamer
- NineForNews (niet gelezen): https://www.ninefornews.nl/de-tweede-kamer-zei-nee-toch-komt-het-systeem-er-zo-wordt-digitale-controle-ingevoerd/
- Wynia's Week (alleen de kop): https://www.wyniasweek.nl/straks-weten-ze-niet-alleen-wat-je-zegt-maar-ook-wat-je-denkt-waarom-dit-verbod-voor-kinderen-uitmondt-in-censuur-voor-iedereen/
- Wynia's Week, Vervloed (run 1): https://www.wyniasweek.nl/privacy-is-geen-luxeartikel-voor-mensen-die-iets-te-verbergen-hebben-en-dus-is-het-oppassen-geblazen-voor-de-digitale-plannen-van-de-europese-commissie/
- Eerste Kamer, moties (niet gelezen, host geblokkeerd):
  - https://www.eerstekamer.nl/eu/behandeling/20250930/motie_van_de_leden_ceder_en_six_2/document3/f=/vmr8b0wwigx3.pdf
  - https://www.eerstekamer.nl/eu/behandeling/20250930/motie_van_het_lid_diederik_van_2/document3/f=/vmr8b0wwi700.pdf

**Burgerrechten- en techorganisaties**
- Bits of Freedom (4 december 2024): https://www.bitsoffreedom.nl/en/2024/12/04/a-ban-on-social-media-for-young-people-not-a-good-idea/
- Privacy First (16 juni 2025): https://privacyfirst.nl/en/articles/too-young-for-tiktok/
- Internet Society (12 oktober 2026): https://www.internetsociety.org/?p=253832
- Mozilla (17 juli 2026): https://blog.mozilla.org/netpolicy/2026/07/17/beyond-technical-fixes-protecting-kids-online-without-breaking-the-internet/
- Open Rights Group e.a., gezamenlijke verklaring (mei 2026): https://www.openrightsgroup.org/app/uploads/2026/05/UK-joint-statement-against-age-gates.pdf
- CDT Europe, consultatiebijdrage over de Kids Act (niet gelezen): https://cdt.org/insights/cdt-europes-submission-to-european-commission-consultation-on-the-draft-keeping-internet-digital-spaces-accountable-and-trustworthy-regulation-kids-act/
- EDRi (run 1):
  - https://edri.org/our-work/the-kids-act-will-make-the-internet-less-safe/
  - https://edri.org/our-work/eu-age-verification-tool-does-not-solve-privacy-concerns/
- EFF (run 1): https://eff.org/deeplinks/2026/09/eu-kids-act-wont-keep-internet-accountable-and-trustworthy
- IViR (run 1): https://www.ivir.nl/publicaties/download/Leersen_VanHoboken_2026_EN.pdf
- Signal (alleen koppen):
  - https://www.breitbart.com/tech/2026/03/25/signal-cto-sounds-alarm-on-age-verification-privacy-risk-to-minors
  - https://www.thestar.com.my/tech/tech-news/2026/06/12/signals-whittaker-threatens-uk-exit-amid-phone-screening-plan

**Run 3: media**
- NOS-video, 9 december 2026: https://nos.nl/l/2643103
- Drimble, overname van de NOS: https://drimble.nl/dossiers/overige/108860126/jonna-en-francesca-maken-zich-zorgen-over-vape-dealers-op-snapchat.html
- Spreekbuis.nl, 8 december 2026: https://www.spreekbuis.nl/tweede-kamer-verdiept-zich-in-bescherming-kinderen-op-sociale-media/
- ANP via ZeelandNet, 30 oktober 2026: https://www.zeelandnet.nl/nieuws/zorgen-bij-kabinet-over-grondrechten-bij-europese-internetregels
- Pointer (KRO-NCRV), 15 juni 2026: https://pointer.kro-ncrv.nl/cda-geschokt-onderzoek-pointer-snapchatdealers-platforms-verantwoordelijkheid-nemen-overheid-ingrijpen
- Binnenlands Bestuur, 5 maart 2026: https://www.binnenlandsbestuur.nl/digitaal/twee-werelden-aan-een-rondetafel-in-den-haag
- Nederlands Dagblad (niet leesbaar): https://www.nd.nl/nieuws/politiek/1337302/pro-wil-verslavende-algoritmen-verbieden-we-moeten-niet-schro

**Run 3: primair en overig**
- Meta, position paper: https://www.tweedekamer.nl/downloads/document?id=2026D61229
- Bits of Freedom, handhavingsverzoek Snapchat: https://www.bitsoffreedom.nl/2026/03/26/we-filed-a-request-for-enforcement-with-regards-to-snapchat/
- Bits of Freedom, rapporten (niet gelezen):
  - https://www.bitsoffreedom.nl/wp-content/uploads/2025/11/20251117-rapport-Snapchats_manipulerende_notificaties.pdf
  - https://www.bitsoffreedom.nl/wp-content/uploads/2026/02/20260224-rapport-Snapchats_gamification.pdf
- WAMCA-dagvaarding van Stichting Massaschade & Consument tegen Snap (alleen de URL gezien, niet gelezen): https://www.rechtspraak.nl/binaries/_rts_1788874729211/content/assets/wamca/2026/uittreksel-dagvaarding-stichting-massaschade-consument-snap.pdf
- Handelingen, stemming motie-Leijten: https://zoek.officielebekendmakingen.nl/h-tk-20222023-30-11.pdf
- Tweede Kamer, Kamer in het kort, interpellatie-Leijten: https://www.tweedekamer.nl/kamerstukken/plenaire_verslagen/kamer_in_het_kort/interpellatie-leijten-over-de-europese-digitale
- Raad, ST 16029/26 (begeleidende nota bij de EDPS-opinie): https://data.consilium.europa.eu/doc/document/ST-16029-2026-INIT/en/pdf
- Lisbon Council, Kids Act Journey: https://socialmediaban.lisboncouncil.net/kids-act-journey
- Ofcom, 8 december 2026: https://www.ofcom.org.uk/online-safety/protecting-children/government-announces-regulations-to-raise-the-age-for-social-media-accounts-to-16
- GOV.UK/DSIT, 15 juni 2026: https://www.gov.uk/government/news/social-media-to-be-banned-for-under-16s-in-landmark-government-move-to-givekids-their-childhood-back
- NieuwRechts (nu gelezen): https://nieuwrechts.nl/113080-kabinet-verwelkomt-opstapje-naar-digitale-identiteit-leeftijd-negeert-wens-van-de-tweede-kamer

**Effecten elders**
- DSIT/BMG, Children's circumvention behaviours online (14 juli 2026): https://www.gov.uk/government/publications/childrens-circumvention-behaviours-online/childrens-circumvention-behaviours-online
- Ofcom, 15 juli 2026 (run 1): https://www.ofcom.org.uk/online-safety/protecting-children/age-checks-helping-make-online-experiences-safer-for-uk-children-but-job-not-done-and-tech-industry-must-act-to-strengthen-protections
- Al Jazeera over de Australische evaluatie (run 1): https://www.aljazeera.com/news/2026/8/3/australias-under-16-social-media-ban-failing-study-shows-what-it-means
- Overige bronnen uit run 1 (Discord-lek, Reform UK, ECR, Wikimedia, Techdirt, burgerinitiatief): zie /home/claude/nieuws/dossiers/dossier_10b.md, sectie 6.

**Achtergrond vapes en Snapchat**
- NOS 2025: https://nos.nl/l/2580070 en https://nos.nl/l/2570573
- ACM, start van het onderzoek: https://www.acm.nl/nl/node/28181
