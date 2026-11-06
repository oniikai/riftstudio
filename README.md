# Rift Card Studio

A free, fan-made card maker for **Wild Rift** players. Build an X (Twitter) header banner or a
profile card with your Riot ID, rank emblem, main role, favorite champions and a champion splash
as the background, then download the PNG or post it on X.

Everything runs in the browser. Nothing is sent to a server, and images you upload stay on your device.

## Features

- Formats: X banner (1500×500), profile card (1080×1350), square (1080×1080)
- Layouts: Classic, Stat sheet, Minimal
- Banner layouts keep text clear of the spot where X places your profile picture
- All 142 champions with portraits and default splash art, searchable picker
- All 11 rank tiers with their emblems, Iron to Sovereign
- Your own picture or background image, presets, solid colors, accent colors
- Download PNG, copy image, and a "Post on X" link with pre-filled text

## Project layout

| Path | What it is |
|---|---|
| `index.html` | The whole app: markup, styles and the canvas renderer |
| `champions.json` | Champion names, slugs and classes |
| `champs/` | Champion portraits (webp) |
| `splash/` | Default splash art (webp, 1280×720) |
| `ranks/` | Rank emblems (webp) |
| `DESIGN.md` | Design system: color, type, spacing, components, motion |
| `tools/` | Scripts that download the game art |

## Run locally

It's a static site with no build step:

```bash
python3 -m http.server 8000
```

Then open http://localhost:8000. Opening `index.html` directly from disk won't load the
champion list, because browsers block `fetch` on `file://` pages.

## Updating game art

When a new champion is released:

```bash
python3 tools/fetch_champions.py .
```

Rank emblems come from the League of Legends Wiki:

```bash
python3 tools/fetch_ranks.py ranks
```

Both scripts need `Pillow` only for the rank emblems (`pip install pillow`).

## Deploy

Vercel serves the repo as a static site. Every push to `main` deploys production, and every
other branch gets a preview link.

## Legal

Rift Card Studio is a free fan project created under Riot Games' "Legal Jibber Jabber" policy
using assets owned by Riot Games. Riot Games does not endorse or sponsor this project.
Champion art and rank emblems © Riot Games. The tool must stay free.
