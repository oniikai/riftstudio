"""Update champions.json, portraits (champs/) and default splashes (splash/) from the official site.

Usage (from the repo root): python3 tools/fetch_champions.py .
Existing images are kept, so only new champions are downloaded. Champions whose page fails keep
their current entry, and the skin list ("k") is carried over for fetch_skins.py to refresh.
"""
import re, json, sys, time, os, urllib.request
OUT = sys.argv[1]
try:
    OLD = {c['s']: c for c in json.load(open(OUT + '/champions.json'))}
except Exception:
    OLD = {}
BASE = 'https://wildrift.leagueoflegends.com'
UA = {'User-Agent': 'Mozilla/5.0 (fan card tool)'}
def get(url, binary=False):
    for i in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30) as r:
                b = r.read(); return b if binary else b.decode('utf-8')
        except Exception as e:
            time.sleep(2 ** i)
    raise RuntimeError(url)
def nextdata(html):
    return json.loads(re.search(r'<script id="__NEXT_DATA__" type="application/json">(.*?)</script>', html, re.S).group(1))
FIX = {'leblanc': 'LeBlanc', 'jarvan-iv': 'Jarvan IV', 'dr-mundo': 'Dr. Mundo', 'nunu': 'Nunu & Willump'}
def nice(title, slug):
    if slug in FIX: return FIX[slug]
    t = title.strip().lower()
    return re.sub(r"(^|[\s'.\-])([a-z])", lambda m: m.group(1) + m.group(2).upper(), t)
def find_cards(o, acc):
    if isinstance(o, dict):
        a = o.get('action') or {}
        url = (a.get('payload') or {}).get('url', '') if isinstance(a, dict) else ''
        if o.get('title') and re.fullmatch(r'/en-us/champions/[a-z0-9-]+/', url or '') and isinstance(o.get('media'), dict):
            acc.append((o['title'], url.split('/')[-2], o['media']['url']))
        for v in o.values(): find_cards(v, acc)
    elif isinstance(o, list):
        for v in o: find_cards(v, acc)
cards = []; find_cards(nextdata(get(BASE + '/en-us/champions/')), cards)
seen = {}; [seen.setdefault(s, (t, s, u)) for t, s, u in cards]
os.makedirs(OUT + '/champs', exist_ok=True); os.makedirs(OUT + '/splash', exist_ok=True)
out = []
for t, slug, portrait in seen.values():
    try:
        d = nextdata(get(f'{BASE}/en-us/champions/{slug}/'))
        blades = d['props']['pageProps']['page']['blades']
        mast = next((b for b in blades if b.get('type') == 'characterMasthead'), {})
        car = next((b for b in blades if b.get('type') == 'landingMediaCarousel'), None)
        splash = car['groups'][0]['content']['media']['url'] if car else None
        roles = [r['name'].title() for r in (mast.get('role') or {}).get('roles', [])]
        name = nice(mast.get('title') or t, slug)
        pp = f'{OUT}/champs/{slug}.webp'
        if not os.path.exists(pp):
            open(pp, 'wb').write(get(portrait.split('?')[0] + '?w=192&fm=webp&q=82', True))
        sp = f'{OUT}/splash/{slug}.webp'
        if splash and not os.path.exists(sp):
            open(sp, 'wb').write(get(splash.split('?')[0] + '?w=1280&fm=webp&q=78', True))
        e = {'n': name, 's': slug, 'c': roles, 'sp': bool(splash)}
        if OLD.get(slug, {}).get('k'): e['k'] = OLD[slug]['k']
        out.append(e)
        print('ok', name, roles, bool(splash), flush=True)
    except Exception as e:
        print('FAIL', slug, e, flush=True)
        if slug in OLD: out.append(OLD[slug])
    time.sleep(0.3)
# A champion missing from the list page this time keeps its entry rather than vanishing.
for slug, c in OLD.items():
    if slug not in seen: out.append(c)
out.sort(key=lambda x: x['n'].lower())
json.dump(out, open(OUT + '/champions.json', 'w'), ensure_ascii=False, separators=(',', ':'))
print('total', len(out))
