"""Bouw de site (docs/) uit work/ en state/topics.json.

- Publicatiepoort: dossier 'Status: afgerond' + claims.json + pub.md.
- Houdt per onderwerp publicatie-, bijwerk- en correctiegegevens bij in state/topics.json.
- Schrijft docs/data.json (index) en docs/a/<id>.json (per artikel, op aanvraag geladen).
"""
import json, re, hashlib, datetime

RUBRIEKEN = {'politiek': 'Politiek', 'economie': 'Economie', 'tech': 'Tech & privacy', 'energie': 'Klimaat & energie',
             'wonen': 'Wonen', 'zorg': 'Zorg', 'veiligheid': 'Veiligheid & recht', 'conflict': 'Oorlog & conflict',
             'samenleving': 'Samenleving'}
from pathlib import Path
from zoneinfo import ZoneInfo
import markdown

ROOT = Path(__file__).resolve().parent.parent
W, S, D = ROOT / 'work', ROOT / 'state', ROOT / 'docs'
NOW = datetime.datetime.now(ZoneInfo('Europe/Amsterdam')).strftime('%Y-%m-%dT%H:%M')

def prep(t):
    t = re.sub(r'^(> \*\*[^\n]+\*\*)\n(> [-*] )', r'\1\n>\n\2', t, flags=re.M)
    return re.sub(r'^( {2,3})([-*] |\d+\. )', lambda m: ' ' * (4 * ((len(m.group(1)) + 1) // 2)) + m.group(2), t, flags=re.M)

def blank(h):
    return re.sub(r'<a href="(https?://[^"]+)"', r'<a href="\1" target="_blank" rel="noopener"', h)

def md(t):
    return blank(markdown.markdown(prep(t), extensions=['tables', 'sane_lists']))

LABELS = [(r'onjuist(?: of misleidend)?|misleidend', 'l-fout'), (r'gedocumenteerd', 'l-doc'), (r'aannemelijk', 'l-aan'),
          (r'onbevestigd|niet verifieerbaar|niet geverifieerd', 'l-onb'), (r'speculatief', 'l-spec')]

def label(h):
    def rep(m):
        inner = m.group(1)
        for pat, cls in LABELS:
            if re.match(rf'\s*(?:{pat})\b', inner, re.I):
                return f' <span class="lbl {cls}">{inner}</span>'
        return m.group(0)
    return re.sub(r'\s\(([^()<>]{3,140})\)', rep, h)

def sections(text):
    text = re.sub(r'^# .+\n', '', text, count=1)
    text = re.sub(r'`?/home/\S+?`?(?=[\s),])', '', text)
    parts = re.split(r'^## ', text, flags=re.M)
    secs = []
    for p in parts[1:]:
        t, _, body = p.partition('\n')
        secs.append({'t': t.strip(), 'h': label(md(body))})
    return {'intro': label(md(parts[0].strip())) if parts[0].strip() else '', 'secs': secs}

topics = json.loads((S / 'topics.json').read_text()) if (S / 'topics.json').exists() else {}
run = json.loads((S / 'run.json').read_text()) if (S / 'run.json').exists() else {}
(D / 'a').mkdir(parents=True, exist_ok=True)
index, held = [], []

for d in sorted(W.iterdir()):
    if not d.is_dir():
        continue
    ident = d.name
    t = topics.setdefault(ident, {'status': 'nieuw'})
    dos, cl, pub = d / 'dossier.md', d / 'claims.json', d / 'pub.md'
    dt = dos.read_text() if dos.exists() else ''
    st = re.search(r'^\W*Status:\s*(.+)$', dt, re.M)
    if not (st and st.group(1).strip().lower().startswith('afgerond') and cl.exists() and pub.exists()):
        if t.get('status') != 'gepubliceerd':
            held.append(ident)
            continue
        # al gepubliceerd: laat de laatst gepubliceerde versie staan
        if (D / 'a' / f'{ident}.json').exists():
            index.append(t['card'])
        continue

    story = json.loads((d / 'story.json').read_text()) if (d / 'story.json').exists() else {}
    c = json.loads(cl.read_text())
    p = pub.read_text()
    h = hashlib.sha1((p + cl.read_text()).encode()).hexdigest()[:12]
    kop = re.search(r'^#{1,4}\s+(.+)$', p, re.M).group(1).strip()
    sub = re.search(r'^\*\*([^*\n].+?)\*\*\s*$', p, re.M)
    body = re.sub(r'^#{1,4}\s+.+\n', '', p, count=1)
    if sub:
        body = body.replace(sub.group(0), '', 1)
    lead = next((x.strip() for x in body.strip().split('\n\n') if x.strip() and not x.startswith('#')), '')
    lead = re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', lead)

    # metadata: publicatie, bijwerking, correcties
    if t.get('status') != 'gepubliceerd':
        t.update(status='gepubliceerd', published=NOW, updated=None, corrections=[])
    elif t.get('hash') and t['hash'] != h:
        t['updated'] = NOW
        if t.get('oordeel') and t['oordeel'] != c['oordeel']:
            t['corrections'].append({'date': NOW, 'text': f'Oordeel over de berichtgeving gewijzigd van "{t["oordeel"]}" naar "{c["oordeel"]}" na nieuwe informatie. Het artikel is bijgewerkt.'})
    t['hash'], t['oordeel'] = h, c['oordeel']

    rk = story.get('rubriek') if story.get('rubriek') in RUBRIEKEN else 'samenleving'
    region = 'Nederland' if str(story.get('regio', '')).upper().startswith('NL') else 'Internationaal'
    for x in c.get('claims', []):
        x['toelichting'] = blank(markdown.markdown(x.get('toelichting', '')))
    media = json.loads((d / 'media.json').read_text()) if (d / 'media.json').exists() else []
    lees = d / 'lees.md'
    card = {'id': ident, 'title': kop, 'sub': sub.group(1).strip() if sub else '', 'lead': lead,
            'region': region, 'regionKey': 'nl' if region == 'Nederland' else 'int',
            'cat': RUBRIEKEN[rk], 'catKey': rk,
            'verdict': c['oordeel'], 'published': t['published'], 'updated': t.get('updated')}
    t['card'] = card
    art = {**card, 'verdictWhy': c.get('oordeel_uitleg', ''), 'claims': c.get('claims', []),
           'other': c.get('andere_kant', []), 'tested': c.get('getoetste_media', []), 'good': c.get('goed_gebracht', []),
           'toetsing': c.get('toetsing'), 'motivering': c.get('motivering', ''), 'corrections': t.get('corrections', []),
           'media': [{k: m.get(k, '') for k in ('medium', 'kop', 'url', 'datum')} for m in media if m.get('gevonden') and m.get('soort') != 'alternatief'],
           'pub': md(body), 'read': label(md(lees.read_text())) if lees.exists() else '', 'dossier': sections(dt)}
    (D / 'a' / f'{ident}.json').write_text(json.dumps(art, ensure_ascii=False))
    index.append(card)

# balans per medium over alles wat gepubliceerd is
bal = {}
for card in index:
    a = json.loads((D / 'a' / f'{card["id"]}.json').read_text())
    for cl_ in a['claims']:
        for m in cl_.get('media', []):
            bal.setdefault(m, {}).setdefault(cl_.get('oordeel', '?'), 0)
            bal[m][cl_.get('oordeel', '?')] += 1
    for g in a['good']:
        bal.setdefault(g['medium'], {}).setdefault('goed gebracht', 0)
        bal[g['medium']]['goed gebracht'] += 1

index.sort(key=lambda x: x['published'], reverse=True)
new_ids = [i for i in run.get('nieuw', []) if any(x['id'] == i for x in index)]
lead = new_ids[0] if new_ids else (index[0]['id'] if index else '')
corr = [{'id': k, 'title': v.get('card', {}).get('title', k), **c} for k, v in topics.items() for c in v.get('corrections', [])]
corr.sort(key=lambda x: x['date'], reverse=True)
cfg = json.loads((ROOT / 'site' / 'config.json').read_text())
(D / 'data.json').write_text(json.dumps({'built': NOW, 'lead': lead, 'articles': index, 'balans': bal, 'corrections': corr,
    'intro': md((ROOT / 'site' / 'intro.md').read_text()) if (ROOT / 'site' / 'intro.md').exists() else '',
    'methode': md((ROOT / 'site' / 'methode.md').read_text()), 'colofon': md((ROOT / 'site' / 'colofon.md').read_text()),
    'config': cfg}, ensure_ascii=False))
(S / 'topics.json').write_text(json.dumps(topics, ensure_ascii=False, indent=1))
print(f'{len(index)} gepubliceerd, {len(held)} tegengehouden: {held}')
