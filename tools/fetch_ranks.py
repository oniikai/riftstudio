"""Download Wild Rift rank emblems from the League of Legends Wiki (WR:Rank page).

Usage: python3 tools/fetch_ranks.py ranks
Writes <tier>.webp files, trimmed and centered on a square canvas.
"""
import io
import os
import sys
import urllib.request

from PIL import Image

WIKI = 'https://wiki.leagueoflegends.com/en-us/images/'
FILES = {
    'iron': 'Season_2019_-_Iron_1.png',
    'bronze': 'Season_2019_-_Bronze_1.png',
    'silver': 'Season_2019_-_Silver_1.png',
    'gold': 'Season_2019_-_Gold_1.png',
    'platinum': 'Season_2019_-_Platinum_1.png',
    'emerald': 'Wild_Rift_Emerald_rank.png',
    'diamond': 'Season_2019_-_Diamond_1.png',
    'master': 'Season_2019_-_Master_1.png',
    'grandmaster': 'Season_2019_-_Grandmaster_1.png',
    'challenger': 'Season_2019_-_Challenger_1.png',
    'sovereign': 'Wild_Rift_Sovereign_rank.png',
}


def main(out):
    os.makedirs(out, exist_ok=True)
    for tier, name in FILES.items():
        req = urllib.request.Request(WIKI + name, headers={'User-Agent': 'Mozilla/5.0 (Rift Card Studio)'})
        with urllib.request.urlopen(req, timeout=30) as r:
            im = Image.open(io.BytesIO(r.read())).convert('RGBA')
        im = im.crop(im.getbbox())
        im.thumbnail((400, 400), Image.LANCZOS)
        side = max(im.size)
        sq = Image.new('RGBA', (side, side), (0, 0, 0, 0))
        sq.paste(im, ((side - im.width) // 2, (side - im.height) // 2), im)
        sq.save(os.path.join(out, tier + '.webp'), 'WEBP', quality=88, method=6)
        print('ok', tier)


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else 'ranks')
