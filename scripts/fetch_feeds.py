"""Haal RSS-feeds van de vaste medialijst op en schrijf state/feeds/latest.json.

Draait als GitHub Action (daar zijn de feeds wel bereikbaar). Bewaart per item alleen kop, link, datum, medium en een
korte beschrijving (max 300 tekens), en alleen van de laatste 72 uur. Mislukte feeds staan in state/feeds/status.json.
"""
import json, re, html, datetime, urllib.request, urllib.parse
from email.utils import parsedate_to_datetime
from pathlib import Path
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / 'state' / 'feeds'
OUT.mkdir(parents=True, exist_ok=True)

def bing(site):
    return 'https://www.bing.com/news/search?' + urllib.parse.urlencode({'q': f'site:{site}', 'format': 'rss', 'qft': 'sortbydate="1"'})

FEEDS = [
    ('NOS', 'https://feeds.nos.nl/nosnieuwsalgemeen'),
    ('NOS', 'https://feeds.nos.nl/nosnieuwsbinnenland'),
    ('NOS', 'https://feeds.nos.nl/nosnieuwsbuitenland'),
    ('NOS', 'https://feeds.nos.nl/nosnieuwspolitiek'),
    ('NOS', 'https://feeds.nos.nl/nosnieuwseconomie'),
    ('NU.nl', 'https://www.nu.nl/rss/Algemeen'),
    ('AD', 'https://www.ad.nl/home/rss.xml'),
    ('de Volkskrant', 'https://www.volkskrant.nl/voorpagina/rss.xml'),
    ('Trouw', 'https://www.trouw.nl/voorpagina/rss.xml'),
    ('De Telegraaf', 'https://www.telegraaf.nl/rss'),
    ('NRC', 'https://www.nrc.nl/rss/'),
    ('RTL Nieuws', bing('rtl.nl')),
    ('FD', bing('fd.nl')),
    ('NRC', bing('nrc.nl')),
    ('De Telegraaf', bing('telegraaf.nl')),
    ('ANP', bing('anp.nl')),
    ('BBC', 'https://feeds.bbci.co.uk/news/world/rss.xml'),
    ('Al Jazeera', 'https://www.aljazeera.com/xml/rss/all.xml'),
    ('DW', 'https://rss.dw.com/rdf/rss-en-all'),
    ('Reuters', bing('reuters.com')),
    ('AP', bing('apnews.com')),
]

def text(el, *names):
    for n in names:
        x = el.find(n)
        if x is not None and (x.text or x.get('href')):
            return (x.text or x.get('href') or '').strip()
    return ''

def clean(s, n=300):
    s = html.unescape(re.sub(r'<[^>]+>', ' ', s or ''))
    s = re.sub(r'\s+', ' ', s).strip()
    return s[:n] + ('…' if len(s) > n else '')

def when(s):
    try:
        d = parsedate_to_datetime(s)
    except Exception:
        try:
            d = datetime.datetime.fromisoformat(s.replace('Z', '+00:00'))
        except Exception:
            return None
    if d.tzinfo is None:
        d = d.replace(tzinfo=datetime.timezone.utc)
    return d

now = datetime.datetime.now(datetime.timezone.utc)
cut = now - datetime.timedelta(hours=72)
old = json.loads((OUT / 'latest.json').read_text()) if (OUT / 'latest.json').exists() else []
items = {i['link']: i for i in old if i.get('datum', '') >= cut.isoformat()}
status = {}
ns = {'a': 'http://www.w3.org/2005/Atom', 'r': 'http://purl.org/rss/1.0/', 'dc': 'http://purl.org/dc/elements/1.1/'}

for medium, url in FEEDS:
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 (compatible; ParadigmaFeeds/1.0)'})
        raw = urllib.request.urlopen(req, timeout=20).read()
        root = ET.fromstring(raw)
        entries = root.findall('.//item') or root.findall('.//a:entry', ns) or root.findall('.//r:item', ns)
        n = 0
        for e in entries:
            title = text(e, 'title', 'a:title', 'r:title')
            link = text(e, 'link', 'a:link', 'r:link')
            date = when(text(e, 'pubDate', 'a:updated', 'a:published', 'dc:date', '{http://purl.org/dc/elements/1.1/}date'))
            desc = text(e, 'description', 'a:summary', 'r:description')
            if not (title and link) or (date and date < cut):
                continue
            items[link] = {'medium': medium, 'kop': clean(title, 200), 'lead': clean(desc), 'link': link,
                           'datum': (date or now).isoformat(timespec='minutes'), 'bron': 'bing' if 'bing.com' in url else 'rss'}
            n += 1
        status[url] = {'medium': medium, 'ok': True, 'items': n}
    except Exception as ex:
        status[url] = {'medium': medium, 'ok': False, 'fout': str(ex)[:120]}

data = sorted(items.values(), key=lambda i: i['datum'], reverse=True)
(OUT / 'latest.json').write_text(json.dumps(data, ensure_ascii=False, indent=0))
(OUT / 'status.json').write_text(json.dumps({'opgehaald': now.isoformat(timespec='minutes'), 'feeds': status}, ensure_ascii=False, indent=1))
print(f'{len(data)} items; mislukt: {[s["medium"] for s in status.values() if not s["ok"]]}')
