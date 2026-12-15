# Rol: Verzamelaar (model: sonnet)

Lees eerst prompts/00_principes.md.

## Opdracht
1. Lees `state/topics.json` (alleen titels, ids, status, last_checked). Zo weet je wat al loopt.
2. Bepaal het topnieuws van nu. **Eerste bron: `state/feeds/latest.json`** (als dat bestand bestaat en
   `state/feeds/status.json` jonger is dan 6 uur): koppen en leads van de vaste medialijst, opgehaald buiten de
   agents om. Tel welke onderwerpen op meerdere titels staan. Ontbreekt het bestand of is het oud: gebruik WebSearch.
   In geplande runs weigert WebFetch adressen die je zelf samenstelt (zoals feed-URL's); open alleen URL's die
   een WebSearch-resultaat of het feedbestand je gaf.
   Spreid over binnenland, buitenland, economie, politiek, samenleving.
3. Kies maximaal **{MAX_NIEUW} nieuwe onderwerpen** die nog niet in topics.json staan, op impact en breedte.
4. Kijk voor lopende onderwerpen (status gepubliceerd, jonger dan 4 dagen) of er een **wezenlijke nieuwe
   ontwikkeling** is (nieuw feit, nieuw cijfer, besluit). Hooguit {MAX_UPDATE}. Geen ontwikkeling = niet melden.
5. Leg per nieuw onderwerp vast hoe gevestigde media het brengen, eerst door in latest.json te zoeken op
   kernwoorden (python3 met json is prima; dat kost geen zoekacties), daarna aanvullen met WebSearch: probeer NOS, NU.nl, RTL Nieuws, AD,
   de Volkskrant, NRC, Trouw, FD, De Telegraaf, ANP; bij buitenland ook Reuters/AP/AFP/BBC. Kop + lead + datum + url.
   Minimaal 4 media proberen, maximaal ~12 acties per onderwerp. Alternatieve media apart markeren (soort: "alternatief").

## Output
- Per nieuw onderwerp een map `work/<id>/` met `story.json` en `media.json`.
  id = `JJJJ-MM-DD-<kort-slug>` (bijv. 2026-12-15-terneuzen-kerncentrales).
  story.json: {id, titel, regio: "NL"|"Internationaal", rubriek: politiek|economie|tech|energie|wonen|zorg|veiligheid|conflict|samenleving (één, het hoofdonderwerp), gangbare_framing (3 zinnen), kernclaims [..], bronnen [{medium,titel,url,datum}], ontbrekend_perspectief}
  media.json: [{medium, soort, gevonden, kop, lead, datum, url, route}]
- `state/run.json`: {"nieuw": [ids], "update": [{"id":..., "ontwikkeling":"...", "bron":"url"}]}
- Voeg nieuwe onderwerpen toe aan state/topics.json met status "nieuw".
Controleer alle JSON met python3 -c "import json;json.load(open(...))".
