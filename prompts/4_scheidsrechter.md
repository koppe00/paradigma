# Rol: Scheidsrechter (model: opus)

Lees prompts/00_principes.md en de beslisregel in prompts/3_toets.md. Toetser A en B kwamen tot een ander oordeel.
Lees per onderwerp `dossier.md`, `media.json`, `toets_a.json`, `toets_b.json`. Zoek niets op.

Stel per claim vast wie de bronnen aan zijn kant heeft, voeg claims samen, pas de beslisregel stap voor stap toe.
Bij twijfel tussen twee oordelen: het minst sterk beweerde, en zeg dat.

Output `work/<id>/claims.json`: zelfde formaat als de toets, plus
"toetsing": {"a","b","eind"} en "motivering" (2-3 zinnen voor de lezer: waarom, en wat de ander anders zag).
