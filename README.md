# Nagetrokken

Nieuwssite die het topnieuws natrekt bij primaire bronnen en tegengeluid, en per artikel beoordeelt hoe de gevestigde
media het brachten. Alles wordt gemaakt door AI-agents volgens een vaste werkwijze (zie `site/methode.md`).

- `RUN.md` — draaiboek voor één run (wordt 2-3x per dag door een geplande taak uitgevoerd)
- `prompts/` — rolbeschrijvingen van de agents
- `state/topics.json` — register van alle onderwerpen, status, publicatie en correcties
- `work/<id>/` — per onderwerp: story, media, dossier, toetsen, claims, artikel, leesdossier
- `scripts/` — `compare.py` (dubbele toets), `build.py` (site bouwen)
- `site/` — werkwijze, colofon en `config.json` (naam, contact, steunlink, advertenties aan/uit, conceptbalk)
- `docs/` — de gepubliceerde site (GitHub Pages: Settings → Pages → Branch `main`, map `/docs`)

Lokaal bekijken: `cd docs && python3 -m http.server` en open http://localhost:8000
