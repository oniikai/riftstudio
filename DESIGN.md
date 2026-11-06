# Rift Card Studio: design system (proposal v2)

Direction: **a dark studio that lets the card art shine.** The editor is a quiet, dark
workbench, and the only bright things on screen are the card preview and the one action
that matters at each step. We keep the structure Awwwards taught us (big confident type,
a strict 4px grid, restraint, a single UI family). We drop its grey, low-contrast palette
because it was made for a gallery of other people's sites, not for showing off game art.

Not based on UXKIN references: that connector isn't signed in for this session.

## Color

Dark-first. Light mode is optional and comes later. Neutrals lean slightly blue so the
grey looks chosen rather than defaulted.

| Token | Value | Role |
|---|---|---|
| `bg` | `#0D1015` | Page background |
| `surface` | `#151A21` | Panels, control rack |
| `surface-2` | `#1D232C` | Inputs, segmented tracks, chips |
| `border` | `#2A313C` | 1px dividers and input borders |
| `text` | `#EEF0F3` | Headings, values (16.7:1 on `bg`) |
| `text-muted` | `#9AA3AF` | Labels, help text (7.5:1 on `bg`, 6.9:1 on `surface`) |
| `primary` | `#E8B04B` | The one action per view (Download), selected states, focus ring |
| `primary-ink` | `#1A1204` | Text on `primary` |
| `x-blue` | none | Never use X's brand color. The "Post on X" button is a secondary button with the X glyph. |
| `success` | `#3DBB78` | "Saved", "Copied" |
| `warning` | `#E8B04B` → shown with an icon | Safe-zone warnings |
| `error` | `#E5534B` | Failed image load, blocked copy |

Rule: tier colors (Iron to Sovereign) belong to the **card**, never to the UI chrome.

## Typography

| Role | Family | Use |
|---|---|---|
| Display | **Barlow Condensed** 700, uppercase allowed | Page title, section titles, big numbers on the card |
| UI and body | **Inter** 400 / 500 / 600 | Everything else |

Scale (px / line-height): 72/0.95 (title, `clamp(40px, 7vw, 72px)`), 32/1.1, 22/1.2,
17/1.4 (group titles), 15/1.5 (body, inputs), 13/1.4 (labels, meta). Use
`font-variant-numeric: tabular-nums` for stats. Letter-spacing of +0.04em only on
uppercase display text.

## Spacing and layout

- 4px base: 4, 8, 12, 16, 20, 24, 32, 48, 64.
- Desktop (≥1080px): two columns. The preview column is sticky; the control rack is 420px.
- Tablet and phone (<1080px): the preview sticks to the top at up to 34dvh. Controls sit
  in tabs below it (Player · Rank · Look · Export). A bottom action bar stays fixed with
  Download and Post on X, padded by `env(safe-area-inset-bottom)`.
- Side gutter: `max(16px, env(safe-area-inset-*))`.

## Shape and depth

- Radius: 6 (chips, inputs), 10 (panels, swatches), 999 (pills, avatars).
- Shadows: one only, `0 20px 60px rgba(0,0,0,.45)`, on the card preview. Panels have none.

## Components

- **Buttons:** primary (gold fill), secondary (1px `border`, `text`), quiet (text only).
  Height 44px. Hover: brighten 8%. Focus: 2px `primary` ring with 2px offset. Disabled:
  opacity .5, `not-allowed`.
- **Segmented control:** 44px touch targets on phones.
- **Champion picker:** a searchable grid of portraits (5 columns on phones, 8 on desktop)
  in place of the native datalist. Tap a portrait to set it as Main 1, 2 or 3.
- **Tier picker:** a row of the 11 emblems; the selected one is outlined with a ring.
- **Background picker:** splash thumbnails from the champion grid, then presets, then
  "Upload".
- **Toasts:** bottom-center, 2.5s, `success` or `error` icon plus a short sentence.

## Motion

Motion is allowed in four places only. All of them respect `prefers-reduced-motion`
and animate only `transform` and `opacity`.

| Where | What | Timing |
|---|---|---|
| Card preview | Tilts up to 6° toward the pointer, with a soft light sheen (desktop pointer only) | follows pointer, eases back 300ms |
| Background or format change | Crossfade old frame → new | 180ms ease-out |
| Tier change | One sheen sweep across the emblem | 600ms, once |
| Download / Copy | Button icon morphs to a check | 200ms |

Never: background particles on the page, scroll-jacking, animated gradients, glass panels.

## Card canvas (separate from the UI tokens)

- Sizes: banner 1500×500 (X header), card 1080×1350, square 1080×1080.
- Banner safe zone: keep text and emblems out of the circle centered at (210, 500), r 178,
  where X places the profile picture. The preview guide is never exported.
- Card type: display numbers in Barlow Condensed, labels in Inter 600.
- Art: champion splash and portraits, and rank emblems © Riot Games, used under the
  "Legal Jibber Jabber" policy. Keep the notice in the footer, and keep the tool free.
