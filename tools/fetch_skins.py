"""Download every Wild Rift skin splash listed on the official champion pages.

Usage (from the repo root, after fetch_champions.py):
    python3 tools/fetch_skins.py .

For each champion in champions.json it writes:
    skins/<slug>/<i>.webp     1280px splash for skin i (i >= 1; skin 0 is splash/<slug>.webp)
    skins/<slug>/<i>-t.webp   320px thumbnail for skin i (i >= 0)
and adds "k": [skin names] to champions.json (k[0] is the default skin).
Files that already exist are skipped, so the script can be re-run safely. When the official
list changes order (a new skin added in the middle), the skins whose name moved are downloaded
again so every file matches its name.
"""
import io
import json
import os
import re
import sys
import time
import urllib.request

from PIL import Image

BASE = 'https://wildrift.leagueoflegends.com'
UA = {'User-Agent': 'Mozilla/5.0 (Rift Card Studio)'}


def get(url, binary=False):
    for i in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30) as r:
                b = r.read()
                return b if binary else b.decode('utf-8')
        except Exception:
            time.sleep(2 ** i)
    raise RuntimeError('failed: ' + url)


def nextdata(html):
    m = re.search(r'<script id="__NEXT_DATA__" type="application/json">(.*?)</script>', html, re.S)
    return json.loads(m.group(1))


def nice(label):
    label = label.strip()
    if label != label.upper():
        return label
    words = []
    for w in label.split(' '):
        # Keep short or stylised tokens such as K/DA, PROJECT:, II as they are.
        if '/' in w or w in ('II', 'III', 'IV', 'VI'):
            words.append(w)
        else:
            words.append(w[:1] + w[1:].lower())
    return ' '.join(words)


def thumb(data, path):
    im = Image.open(io.BytesIO(data)).convert('RGB')
    im.thumbnail((320, 320), Image.LANCZOS)
    im.save(path, 'WEBP', quality=70, method=6)


def main(root):
    cj = os.path.join(root, 'champions.json')
    champs = json.load(open(cj))
    total = 0
    for c in champs:
        slug = c['s']
        out = os.path.join(root, 'skins', slug)
        os.makedirs(out, exist_ok=True)
        try:
            d = nextdata(get(f'{BASE}/en-us/champions/{slug}/'))
            blades = d['props']['pageProps']['page']['blades']
            car = next((b for b in blades if b.get('type') == 'landingMediaCarousel'), None)
            groups = car['groups'] if car else []
        except Exception as e:
            print('FAIL page', slug, e, flush=True)
            continue  # keep the skins we already have
        old = c.get('k') or []
        names = []
        for i, g in enumerate(groups):
            label = g.get('label') or g.get('title') or ''
            url = ((g.get('content') or {}).get('media') or {}).get('url')
            if not url:
                continue
            names.append('Default' if i == 0 else nice(label))
            idx = len(names) - 1
            full, small = os.path.join(out, f'{idx}.webp'), os.path.join(out, f'{idx}-t.webp')
            if idx > 0 and (idx >= len(old) or old[idx] != names[idx]):
                # New skin, or a different skin now sits at this position: fetch it fresh.
                for f in (full, small):
                    if os.path.exists(f):
                        os.remove(f)
            try:
                if idx == 0:
                    if not os.path.exists(small):
                        thumb(open(os.path.join(root, 'splash', slug + '.webp'), 'rb').read(), small)
                    continue
                if not os.path.exists(full):
                    data = get(url.split('?')[0] + '?w=1280&fm=webp&q=72', True)
                    open(full, 'wb').write(data)
                if not os.path.exists(small):
                    thumb(open(full, 'rb').read(), small)
                total += 1
            except Exception as e:
                print('FAIL skin', slug, idx, e, flush=True)
                names.pop()
        c['k'] = names
        print('ok', c['n'], len(names), flush=True)
        time.sleep(0.2)
    json.dump(champs, open(cj, 'w'), ensure_ascii=False, separators=(',', ':'))
    print('skins downloaded', total)


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else '.')
