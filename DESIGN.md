# Rift Card Studio: design system v5

Direction: a championship stage (reference: the Worlds 2025 identity on Behance). Near-black,
one electric blue, tan-gold for small editorial labels, heavy condensed display type in capitals,
chrome hairlines and a blue glow rising from below. Champion art still brings most of the color.
We borrow the style only: no Worlds logo, trophy or Riot event branding.

## Color

| Token | Value | Role |
|---|---|---|
| `--bg` | `#08090B` | Page background, with a blue radial glow at the top |
| `--panel` | `#0F1115` | Controls panel, notices |
| `--panel-2` | `#161920` | Inputs, segmented tracks, tiles |
| `--line` | `#262A33` | 1px borders and dividers |
| `--text` | `#ECEDEF` | Text |
| `--muted` | `#9A9EA8` | Secondary text and labels |
| `--accent` | `#1E44FF` | Fills only: primary button, selected segment, active tab line, selected tiles (white text on it 6.3:1). Lifted from the reference's `#002CFD` so it also reads as an outline on black (3.2:1) |
| `--accent-ink` | `#FFFFFF` | Text on the accent |
| `--link` | `#8FA4FF` | Links and link buttons (blue text on black needs this lighter tint) |
| `--gold` | `#CBAD90` | Small uppercase section and meta labels only |
| deep blue | `#001471` / `#002CFD` | Glows and gradients (preview stage, page top, Finals theme) |

## Type

| Role | Setting |
|---|---|
| Display: logo, tabs, primary button, legal titles | **Anton** (SIL OFL, free stand-in for Compacta), uppercase |
| Body, fields, secondary buttons | **Inter** 400/500/600 |
| Section and meta labels | Inter 11px, weight 600, uppercase, tracking 0.14em, gold |
| Numbers | `tabular-nums` |

The card canvas keeps Barlow Condensed by default; each theme can set its own display font.

## Shape and depth

- Radius 2px everywhere: sharp, like the reference.
- Panels are flat: fill plus a 1px line. The preview stage is black with a blue glow from below.
- Glow only on the primary button and the stage; no other shadows.

## Layout

- The editor is the first screen. No hero: a slim top bar holds the logo, a one-line
  description (the page's h1, small and grey) and the "Ideas? DM @oniikai_wr" link.
- Studio: the stage hugs the card at its real shape (no empty box around portrait cards), with
  the size note and Download / Copy / Post centered under it. Controls panel 420px on the right.
- Controls: five tabs, one job each. Card (format, layout, what shows), Player (ID, rank, stats),
  Champions (5 slots, leaderboard), LFG (looking for group: roles with position icons, playstyle, contacts), Look (background,
  splash champion, skin, position, accent). The background is chosen only in Look.
- One blue primary per screen: Download. On phones the third action becomes Share (system share sheet with the PNG and post text); on desktop it stays Post on X.
- While the example player is loaded, the Player tab and the size note offer "Start fresh".
- Phone: description and contact link hidden, preview pinned at the top, action bar fixed at the bottom.

## Components

- **Primary button** (Download): blue fill, white Anton capitals, blue glow.
- **Secondary button**: transparent, 1px line border; hover fills `--panel-2`.
- **Tabs**: Anton capitals; the active tab gets a 2px blue underline.
- **Segmented controls**: joined cells with hairline dividers; the selected cell is blue with white text.
- **Tiles** (tiers, slots, champions, skins, tags): `--panel-2` with a line border; selected =
  blue border plus `--accent-soft` fill.
- **Inputs**: `--panel-2`, line border, blue border on focus.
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
| K/DA | Bodoni Moda (name only, pale pink with a hot-pink outer glow), Barlow Condensed | `#FF2D7A` | Black-to-crimson grade, magenta haze, film grain, dark vignette (after the Firestarter poster) |
| True Damage | Archivo Expanded Black | `#D9FF1A` | Acid lime on black, film grain, hazard-stripe strip on the top edge, circuit traces with nodes, chevrons and an outlined "WR—year" capsule tag, lime corner wedge; RGB-split username (after the TD 2026 art) |
| Spirit Blossom | Abril Fatface for the name (pink, with brush cuts through the letters), Cinzel capitals | `#F06BB5` | Violet grade, watercolour washes in violet and pink, light grain, a few petals, gilded hairline frame with rounded corners and pointed ornaments, glowing pink vines curling from the corners (after the Spirit Blossom Beyond and First Bloom key art; no logos) |
| High Noon | Rye, capitals (fire-gradient name with an ember glow) | `#FF6A1A` | Hellfire western: warm grade, faint sunburst, heat glow from the bottom right, embers and short sparks of mixed size and heat (kept off the text column and the watermark), iron corner brackets with thorns, burning inner seam, "DEAD OR ALIVE" plate in a woven-blanket band, spiked iron crest with a burning heart |
| PROJECT | Science Gothic, capitals (red offset shadow and a slashed red underline) | `#FF2B3D` | Desaturated grade with a red glow, scan lines, faint white circuit traces with chamfered bends, glowing gold chamfered frame with an original nested-triangle emblem at the bottom, CODING code with hazard stripes, a triangle row, a vertical unit label and an arrow grid (after cyberpunk HUD sheets and the PROJECT border) |
| Noxus | Anton, capitals (cream, distressed with specks and hairline cracks) | `#C8102E` | Warm dark grade on cracked marble, heavy vignette, red silk drape from the bottom-right corner, film grain, art-deco gold double frame with bar clusters in the corners and a double bar at the top (after the Welcome to Noxus season branding; no logos) |
| Demacia | Grenze Gotisch, capitals (navy) | `#23266E` | The only light theme: desaturated art under a pearl-white marble wash with a faint opal sheen and grey veins (cached), navy ink, gold filigree corners and a gold divider with diamond tips at the top (after the For Demacia season branding; no logos) |
| Heartsteel | Anton (username scuffed and sliced with a cyan/magenta split), Share Tech Mono for HUD labels | `#22E4FF` | Warped fisheye wireframe grid, tracking boxes with readings and a tracking graph, crosshair, exposure scale, red-dot CAM1 timecode, rainbow calibration bar on the right edge, cyan "WR" sticker with a per-player tracking ID (after the Heartsteel 2023 campaign) |
| Finals | Anton | `#5B7BFF` | Electric-blue duotone art on near-black, blue stage glow from below, liquid-chrome blades meeting in a point (fading out before the text), editorial corner labels and hairline; flat white type (the chrome lives in the blades) |

On the X banner, theme decorations stay out of the profile-picture area too.
Samples live in `themes/` (`id.webp`, `id-t.webp` portrait tile, `id-banner.webp`, `id-bt.webp` banner tile; regenerate after changing a theme). The theme grid shows banner tiles in the X banner and Discord formats, 4 columns on desktop and tablet, and one swipe row on phones. Its "See every theme" tile opens them in a pop-up over the editor, where "Use this theme" applies the theme and its skin; `/themes` redirects there.

## Background effects

The background is the champion splash (any skin), your own image or a solid color. Effects
run on the image only, before the theme overlay and the text, so the card stays readable:
None, Duotone, Dither (4×4 Bayer, two tones from the accent), Halftone, Risograph (two overprinted
inks on paper: a deep ink in the accent's hue plus fluorescent pink, or yellow over a pink accent;
auto levels, stochastic grain, misregistered second pass, mottled density), Glitch (RGB split and
shifted slices), Fluted glass (vertical reeds that flip and stretch the slice behind them, slight
colour dispersion, lit and shaded rib edges, light frost), Pixel and CRT (scanlines and vignette),
each with a Strength slider. The
placed and processed image is cached, so only moving the art or changing the effect redraws it.

## Text styles

A text style dresses the player's **name only**; rank, stats and labels stay flat, so the effect has
one clear subject (as on premium posters). Every theme starts at Flat; K/DA, True Damage and
Heartsteel then draw their own name treatment.

- **Chrome** is 80s retro chrome: a sky-to-horizon face (lavender pink, a sharp white horizon, then a
  deep blue ground brightening to the bottom), a bright inner rim and dark outline, a thick violet
  extrusion, a blue bloom behind and star flares on a few corners.
- **Holo** is thick glassy type full of liquid holographic swirls (a domain-warped colour field in
  cyan, white, orange, magenta and violet on smoky grey), with translucent side walls and a bright rim.
- **Iridescent** is a die-cut foil sticker: a thick rounded border around the word in wavy, irregular
  pastel foil, dark letters on top, glossy plastic creases and a soft shadow.
- **Neon** is a tube along the letter outlines: wide faint bloom, a coloured halo and a white-hot core.
- **Gold** is a chiselled title effect: a bevel band around every letter (lit upper-left faces, dark
  lower-right), an inset warm gold face with a horizon band, a brown extrusion and a warm shadow.
- **Glass** is thick clear glass: a blurred letter mask works as a height map whose slope bends the
  art behind (refraction), lights a soft pillow bevel from the top left and paints thin-film rainbow
  colours on the rounded edges; the body is milky and bright, with a few droplets on the surface.
- **Ink bleed** spreads and roughens the edges with noise and adds a few droplets.
- **Glitch** (from Heartsteel: scuffed, sliced) and **RGB split** (from True Damage) use the text
  colour and switch blend modes on light backgrounds so they stay readable.

## Card canvas

- Sizes: banner 1500×500 (X header), Discord 1360×480 (profile banner), card 1080×1350, square 1080×1080, story 1080×1920.
- Discord uses the banner layouts; its picture circle (236, 476, r 176) sits almost where X's does, so the same SAFE_X applies.
- Story: full-bleed background, while layout and theme frame are drawn in the band between the top 250px and bottom 330px that Instagram and TikTok cover; the guide shades both.
- Banner safe zone: keep text and emblems out of the circle centered at (210, 500), r 178,
  where X places the profile picture. The preview guide is never exported.
- Art: champion splashes, skins, portraits and rank emblems © Riot Games, used under the
  "Legal Jibber Jabber" policy. The notice stays in the footer, and the tool stays free.

## Editor tabs

- **Card:** Format, Theme, Layout, Share your style.
- **Player, Champions, LFG, Look:** each section that appears on the card has its own "On card" switch in its heading (a 30×18 switch, accent when on), instead of one block of checkboxes.

## Theme-reactive interface and the card on stage

- `--accent`, `--link` and `--glow-c` are registered with `@property`, so they animate. Each card theme sets them (`THEME_UI` in index.html): selected controls, the primary button, links and the page and stage glow take the theme colour. Classic keeps the electric blue. Text on a light accent (True Damage lime, Heartsteel cyan, Demacia pearl) is dark.
- Changing theme plays a 760ms sweep across the stage in the theme colour with the theme name in its own lettering. It animates only `transform` and `opacity`, so it stays smooth while the card redraws.
- The preview card tilts up to 7 degrees towards the mouse with a spring, a light glare follows the pointer, and a thin holographic foil band slides across it. Foil strength is per theme (`holo`). A glow on the stage floor shifts opposite to the tilt. On Android the foil follows the phone's tilt. Download flips the card once.
- All of it is off with reduced motion. The foil and glare are on screen only, never in the exported PNG.
