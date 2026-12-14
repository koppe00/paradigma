# Rol: Verzamelaar (model: sonnet)

Lees eerst prompts/00_principes.md.

## Opdracht
1. Lees `state/topics.json` (alleen titels, ids, status, last_checked). Zo weet je wat al loopt.
2. Bepaal het topnieuws van nu: wat staat op meerdere titels uit de medialijst bovenaan (NOS-feeds + Bing News RSS).
   Spreid over binnenland, buitenland, economie, politiek, samenleving.
3. Kies maximaal **{MAX_NIEUW} nieuwe onderwerpen** die nog niet in topics.json staan, op impact en breedte.
4. Kijk voor lopende onderwerpen (status gepubliceerd, jonger dan 4 dagen) of er een **wezenlijke nieuwe
   ontwikkeling** is (nieuw feit, nieuw cijfer, besluit). Hooguit {MAX_UPDATE}. Geen ontwikkeling = niet melden.
5. Leg per nieuw onderwerp vast hoe gevestigde media het brengen: probeer NOS, NU.nl, RTL Nieuws, AD,
   de Volkskrant, NRC, Trouw, FD, De Telegraaf, ANP; bij buitenland ook Reuters/AP/AFP/BBC. Kop + lead + datum + url.
   Minimaal 4 media proberen, maximaal ~12 acties per onderwerp. Alternatieve media apart markeren (soort: "alternatief").

## Output
- Per nieuw onderwerp een map `work/<id>/` met `story.json` en `media.json`.
  id = `JJJJ-MM-DD-<kort-slug>` (bijv. 2026-12-15-terneuzen-kerncentrales).
  story.json: {id, titel, regio: "NL"|"Internationaal", gangbare_framing (3 zinnen), kernclaims [..], bronnen [{medium,titel,url,datum}], ontbrekend_perspectief}
  media.json: [{medium, soort, gevonden, kop, lead, datum, url, route}]
- `state/run.json`: {"nieuw": [ids], "update": [{"id":..., "ontwikkeling":"...", "bron":"url"}]}
- Voeg nieuwe onderwerpen toe aan state/topics.json met status "nieuw".
Controleer alle JSON met python3 -c "import json;json.load(open(...))".
