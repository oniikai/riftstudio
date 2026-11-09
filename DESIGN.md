# Rift Card Studio: design system v4

Direction: the look of an esports site (references: lolesports.com and wildriftalpha.com).
A cool charcoal page, flat panels with hairline dividers, one cyan accent, champion art as the
hero, big bold headlines and small tracked uppercase labels. Clear and functional first; the
champion art brings the color.

## Color

One accent only. Cyan marks what is selected and the main action; everything else is white
and grey on charcoal. Tier colors and skin art belong to the card, never to the UI.

| Token | Value | Role |
|---|---|---|
| `--bg` | `#0B1015` | Page background (cool charcoal) |
| `--panel` | `#121A21` | Panels: preview stage, controls, notices |
| `--panel-2` | `#18222A` | Inputs, segmented tracks, tiles |
| `--line` | `#243039` | 1px borders and dividers |
| `--text` | `#E8EEF2` | Text (16.3:1 on bg) |
| `--muted` | `#8E9BA6` | Secondary text and labels (6.7:1 on bg) |
| `--accent` | `#1FC8DB` | Primary button, selected segment, active tab, selected tiles, links (9.4:1 on bg) |
| `--accent-ink` | `#03181C` | Text on the accent (9:1) |
| `--accent-soft` | `rgba(31,200,219,.12)` | Fill behind selected tiles |
| `--ok` / `--err` | `#3DD68C` / `#FF6B6B` | Toast status dots |

## Type

One family, **Inter** (self-hosted, SIL OFL). The card canvas keeps Barlow Condensed for names
and stats, because cards need narrow letters.

| Role | Setting |
|---|---|
| Hero headline | 40–76px, weight 700, tracking -0.035em, line-height 1 |
| Page titles (legal) | 36–56px, weight 700, tracking -0.03em |
| Body | 15–17px, weight 400/500, line-height 1.5 |
| Section labels | 12px, weight 600, uppercase, tracking 0.12em |
| Field labels, tabs | 13–14px, weight 500/600, sentence case |
| Numbers | `tabular-nums` |

## Shape and depth

- Radius 4px everywhere (2px on the card itself). No pills, no big rounded cards.
- Panels are flat: `--panel` fill plus a 1px `--line` border. No panel shadows.
- Two shadows only: under the card preview, and a soft cyan glow under the primary button.

## Layout

- The editor is the first screen. No hero: a slim top bar holds the logo, a one-line
  description (the page's h1, small and grey) and the "Ideas? DM @oniikai_wr" link.
- Studio: the stage hugs the card at its real shape (no empty box around portrait cards), with
  the size note and Download / Copy / Post centered under it. Controls panel 420px on the right.
- Controls: five tabs, one job each. Card (format, layout, what shows), Player (ID, rank, stats),
  Champions (5 slots, leaderboard), Teammates (roles, playstyle, contacts), Look (background,
  splash champion, skin, position, accent). The background is chosen only in Look.
- One cyan primary per screen: Download.
- Phone: description and contact link hidden, preview pinned at the top, action bar fixed at the bottom.

## Components

- **Primary button** (Download): cyan fill, dark text, weight 700, cyan glow.
- **Secondary button**: transparent, 1px line border; hover fills `--panel-2`.
- **Tabs**: 14px sentence case; the active tab gets a 2px cyan underline.
- **Segmented controls**: joined cells with hairline dividers; the selected cell is cyan with dark text.
- **Tiles** (tiers, slots, champions, skins, tags): `--panel-2` with a line border; selected =
  cyan border plus `--accent-soft` fill.
- **Inputs**: `--panel-2`, line border, cyan border on focus.
- **Field labels**: short uppercase label; any explanation goes in a normal-case note below.

## Motion

- User-triggered only: card tilt (desktop mouse), crossfade on background/format
  change, a shine when a tier is picked, a check mark after Download/Copy.
- All of it is off under `prefers-reduced-motion`.

## Card themes

A theme is a style layer on any layout and format: display font, ink colors, accent, an
overlay drawn over the background and a frame drawn over the content. Each can suggest a skin.
Decorations are original drawings; no logos of Riot skin lines or esports teams.

| Theme | Display font | Accent | Look |
|---|---|---|---|
| Classic | Barlow Condensed | user's choice | No decoration |
| K/DA | Syncopate | `#E2B6FF` | Violet grade, stage light beams, gold frame, brackets and sparkles |
| True Damage | Bungee | `#C6FF3D` | Halftone dots, gold bars, lime tape corner, holographic bottom edge |
| Red Dynasty | Teko | `#FF2B4A` | Red grade, diagonal slashes, white frame, five gold stars |

On the X banner, theme decorations stay out of the profile-picture area too.
Samples live in `themes/` (regenerate after changing a theme); `/themes` shows them.

## Background effects

The background is the champion splash (any skin), your own image or a solid color. Effects
run on the image only, before the theme overlay and the text, so the card stays readable:
None, Duotone, Dither (4×4 Bayer, two tones from the accent), Halftone, Glitch (RGB split and
shifted slices), Pixel and CRT (scanlines and vignette), each with a Strength slider. The
placed and processed image is cached, so only moving the art or changing the effect redraws it.

## Card canvas

- Sizes: banner 1500×500 (X header), card 1080×1350, square 1080×1080.
- Banner safe zone: keep text and emblems out of the circle centered at (210, 500), r 178,
  where X places the profile picture. The preview guide is never exported.
- Art: champion splashes, skins, portraits and rank emblems © Riot Games, used under the
  "Legal Jibber Jabber" policy. The notice stays in the footer, and the tool stays free.
