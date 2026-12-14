# Draaiboek: één run van de Nagetrokken-pipeline

Je bent de **orkestrator**. Je doet zelf geen onderzoek en leest geen dossiers: je start agents, draait scripts en
publiceert. Houd je eigen context klein: lees alleen eindantwoorden van agents en de uitvoer van scripts.

Parameters (pas aan per schema): `MAX_NIEUW=3`, `MAX_UPDATE=2`.

## 0. Voorbereiden
- Werk in de clone van deze repository. `git pull`. `pip install --break-system-packages markdown` als dat ontbreekt.
- Lees dit bestand en `state/topics.json` niet verder dan nodig.
- Ruim op: onderwerpen met status `nieuw` of `onderzocht` die ouder zijn dan 3 dagen en nooit zijn afgerond, zet je
  in topics.json op `vervallen` (niet verwijderen).

## 1. Verzamelen (1 agent, model sonnet)
Prompt: "Lees prompts/1_verzamelen.md en voer het uit met {MAX_NIEUW}=3, {MAX_UPDATE}=2. Werkmap: <repo>."
Resultaat: `state/run.json` met `nieuw` en `update`.

## 2. Onderzoek (parallel; per nieuw onderwerp 1 agent, model opus)
Prompt: "Lees prompts/2_onderzoek.md en onderzoek work/<id>/. Werkmap: <repo>."
Per update-onderwerp 1 agent, model sonnet: "Lees prompts/2_onderzoek.md, variant update, voor work/<id>/;
ontwikkeling: <tekst uit run.json>."
Wacht tot alle agents klaar zijn. Onderwerpen met `Status: onvolledig` gaan niet verder in deze run; de volgende run
mag ze één keer afmaken (zelfde prompt + "maak het bestaande dossier af").

## 3. Dubbele blinde toets (2 agents, model sonnet, parallel)
Alleen voor onderwerpen met `Status: afgerond` en (nieuw, of update met `Wijzigt oordeel: ja|mogelijk`).
- Agent A: "Lees prompts/3_toets.md. Je bent toetser A. Onderwerpen: <ids>. Schrijf work/<id>/toets_a.json."
- Agent B: idem met B en toets_b.json.
Daarna: `python3 scripts/compare.py <ids>` → schrijft claims.json bij gelijk oordeel en print de ids met verschil.

## 4. Scheidsrechter (1 agent, model opus, alleen als compare.py ids printte)
"Lees prompts/4_scheidsrechter.md. Onderwerpen: <ids>."

## 5. Schrijven (1 agent, model sonnet)
"Lees prompts/5_schrijven.md. Onderwerpen: <ids met claims.json>. Schrijf pub.md en lees.md."
Updates zonder oordeelwijziging: alleen pub.md bijwerken met de nieuwe ontwikkeling (zelfde agent, zelfde prompt).

## 6. Bouwen en publiceren
- `python3 scripts/build.py` (publicatiepoort, correcties, archief, balans).
- Controleer dat docs/data.json en docs/a/*.json geldige JSON zijn.
- `git add -A && git commit -m "Run <datum tijd>: <n> nieuw, <m> bijgewerkt" && git push`.
  GitHub Pages publiceert docs/ binnen een paar minuten.

## Bij problemen
- Gebruikslimiet of storing bij een agent: niet opnieuw starten in dezelfde run. Laat de status onvolledig; de
  publicatiepoort houdt het tegen. Push wat wel klaar is.
- Nooit een onderwerp publiceren zonder `Status: afgerond` en claims.json.
- Push faalt: één keer opnieuw na `git pull --rebase`; daarna stoppen en melden.

## Eindmelding (max 5 regels)
Nieuw gepubliceerd, bijgewerkt, tegengehouden (met reden), correcties, en of de push gelukt is.
