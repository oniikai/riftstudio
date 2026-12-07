# Rift Card Studio

A free, fan-made card maker for **Wild Rift** players. Build an X (Twitter) header banner or a
profile card with your Riot ID, rank emblem, main role, favorite champions and a champion splash
as the background, then download the PNG or post it on X.

Everything runs in the browser. Your card details and images are never sent to a server. Visits are counted with Vercel Web Analytics (cookieless, totals only).

## Features

- Formats: X banner (1500×500), Discord profile banner (1360×480), profile card (1080×1350), square (1080×1080), Instagram/TikTok story (1080×1920)
- Layouts: Classic, Stat sheet, Minimal, and Team-up (roles, playstyle and contacts for finding duo partners)
- Banner layouts keep text clear of the spot where X places your profile picture
- All 144 champions with portraits, searchable picker, up to 5 champions with a heading of your choice
- Every skin on the official site as a background; drag the preview to move it, scroll or pinch to zoom
- All 11 rank tiers with their emblems, Iron to Sovereign
- Per-lane roles (Main, Sub, Normals, No), up to 6 playstyle tags, Discord / X / TikTok / Twitch / YouTube, play times and languages
- Your own picture or background image, solid colors, accent colors, and background effects: Duotone, Dither, Halftone, Risograph, Glitch, Fluted glass, Pixel, CRT
- Download PNG, copy image, and a "Post on X" link with pre-filled text and the site link; on phones, Share sends the PNG and the text straight to X, Instagram, Discord and other apps
- Role pills on the card carry the League position icons
- Style links (`?s=`): theme, layout, format, background and effects in a link, never the player's details; posts carry one automatically
- "Start fresh" clears the example player and keeps the look (theme, format, layout, background)
- A notice for in-app browsers (X, Instagram, Discord...) where saving images often fails

## Project layout

| Path | What it is |
|---|---|
| `index.html` | The whole app: markup, styles and the canvas renderer |
| `champions.json` | Champion names, slugs and classes |
| `champs/` | Champion portraits (webp) |
| `splash/` | Default splash art (webp, 1280×720) |
| `skins/<champion>/` | Other skins (`<n>.webp`) and thumbnails for every skin (`<n>-t.webp`) |
| `ranks/` | Rank emblems (webp) |
| `terms.html`, `privacy.html`, `legal.css` | Terms of Use (with copyright and credits) and Privacy Policy |
| `favicon.svg`, `favicon.ico`, `apple-touch-icon.png`, `icon-512.png`, `site.webmanifest` | Site icons (white hexagon on electric blue) |
| `themes/` | Theme sample images, shown in the theme picker and the themes pop-up |
| `og.jpg` | Link preview image for X, Discord and other sites |
| `fonts/` | Self-hosted Inter, Barlow Condensed, Anton and the theme fonts (licenses included) |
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

New champions and skins arrive on their own: the **Update champions and skins** GitHub Action
(`.github/workflows/update-skins.yml`) runs every Monday, pulls anything new from the official
Wild Rift site and commits it to `main`, which Vercel then publishes. It stops without publishing
if the champion list would shrink or a file is missing. To pull a new release straight away, open
the Actions tab, pick the workflow and press **Run workflow**.

To update by hand instead, first the champions:

```bash
python3 tools/fetch_champions.py .
```

Then the skins (skips files it already has, and fetches again any skin whose position in the official list changed):

```bash
python3 tools/fetch_skins.py .
```

Rank emblems come from the League of Legends Wiki:

```bash
python3 tools/fetch_ranks.py ranks
```

`fetch_skins.py` and `fetch_ranks.py` need Pillow (`pip install pillow`).

## Deploy

Vercel serves the repo as a static site. Every push to `main` deploys production, and every
other branch gets a preview link.

## Feedback

Suggestions and bug reports: DM [@oniikai_wr](https://x.com/oniikai_wr) on X.

## Legal

Rift Card Studio is a free fan project created under Riot Games' "Legal Jibber Jabber" policy
using assets owned by Riot Games. Riot Games does not endorse or sponsor this project.
Champion art and rank emblems © Riot Games. The tool must stay free.
