# Design tokens, Arabic RTL, components

The canonical source is the repo's `design/tokens.md`. This file applies it to the
file-cabinet app. If the two ever disagree, `design/tokens.md` wins and this file is fixed.

## Colour

One gold, one value: **`#D6A656`**. It is the accent in every theme, in print, in video and in
the UI. `#d9a441` and `#e0b45c` are retired; nothing may use them.

| Token | حِبر (default) | ليل (night) | زليج (tile) |
| --- | --- | --- | --- |
| `--bg` | `#f6f3ee` | `#14110e` | `#eef2ef` |
| `--surface` | `#fffaf0` | `#1d1915` | `#ffffff` |
| `--ink` | `#241f1a` | `#f3e9d7` | `#1d2422` |
| `--muted` | `#6b5f52` | `#a99c88` | `#5d6b66` |
| `--line` | `#e2dad0` | `#2f2822` | `#d6e0db` |
| `--accent` | `#D6A656` | `#D6A656` | `#D6A656` |
| `--accent-ink` | `#20180f` | `#1a1409` | `#20180f` |

Type colours for file icons only: audio `#b4593f`, image `#4f7a4a`, book `#6b5aa0`,
data `#4a6b8a`, page `#8a6b3f`, other `#7a6c58`. The text beside an icon stays ink.

## Where colour may appear in text

- Body copy is always `--ink`. No gold or coloured paragraphs.
- Gold is allowed for: the kicker, small labels, marker/underline accents, the brand mark,
  and active states (selected chip, playing row, progress).
- Cyan `#00F3FF` and red `#E23B2E` belong to video only; never in the app.

## Type

- UI: **Cairo** (400/600/700), Arabic + Latin subsets, self-hosted woff2.
- Reading body / long text: **Amiri** 400/700.
- Book titles and video block titles: **Noto Kufi Arabic Black** (the single heading font;
  Kufam Black is not canonical).
- Display in this app (screen titles, the app name, project titles): **Amiri** 700, because the
  app has no reading surface and Amiri carries the paper feel at small sizes.
- Scale (rem, 16 px base): 0.75 / 0.8125 / 0.9375 / 1.0625 / 1.25 / 1.5 / 1.9.
- Line height 1.7 for Arabic body, 1.25 for display. Letter spacing 0 everywhere.

## Space and shape

- Space scale: 4, 8, 12, 16, 20, 24, 32.
- Radii: 14 px cards, 12 px rows, 999 px chips and the player bar, 18 px sheets.
- Shadow: `0 1px 0 var(--line)` for separation, plus `0 8px 24px rgba(36,31,26,.08)` for the
  player bar and sheets only. No shadow on list rows.
- Page padding: 16 px; 24 px from 600 px width.

## RTL rules

- `<html dir="rtl" lang="ar">`; all spacing uses logical properties (`margin-inline-start`,
  `padding-inline-end`, `inset-inline-start`). Never `left`/`right` for layout.
- English and French flip the document to `dir="ltr"`; nothing else changes.
- Numbers, sizes and times stay LTR: wrap in `<span dir="ltr">`. File paths stay LTR too and
  are ellipsised, so the extension survives.
- Directional glyphs (back arrow, transport next/previous) flip with
  `html[dir="rtl"] ... { transform: scaleX(-1) }`.
- The ⋯ menu opens to the inline-start side on phones so the thumb reaches it.

## Components

- **Project card**: 1 px line, surface fill, 14 px radius, 16 px padding. Title in Amiri 700
  1.25rem, domain in Latin 0.75rem muted LTR, a meta row of count · size · date, and a 3 px
  gold bar at the inline-start edge.
- **Chip**: 999 px, 1 px line, muted text; active = gold fill with `--accent-ink` text.
- **File row**: 56 px min height, icon tile 40x40 with 10 px radius and a 12% tint of the type
  colour, title 0.9375rem 600, path 0.75rem muted LTR, size 0.75rem muted, ⋯ 44x44.
- **Player bar**: fixed bottom, surface fill, 1 px top line, safe-area padding, artwork 40x40,
  title + group, transport row, scrubber as a 3 px track with a 13 px gold thumb.
- **Sheet**: bottom sheet on phones (max-height 88vh, drag handle 36x4), centred dialog from 720 px.
- **Toast**: bottom, above the player bar, 2.4 s, one line, surface + line, no icon.

## Copy voice

Three languages, same tone: Arabic (فصحى مبسّطة), English, French. Short and concrete, no
exclamation marks, no dialect. Arabic strings never mix Darija; English and French never mix
Arabic UI words.

- Empty: «لا توجد ملفات في هذا المشروع.» / "No files in this project." / « Aucun fichier dans ce projet. »
- Failed: «تعذّر جلب الفهرس.» / "Could not load the index." / « Impossible de charger l’index. »
- Copied: «تم نسخ الرابط.» / "Link copied." / « Lien copié. »

## Iconography

One stroke weight (1.75 px at 24 px), rounded caps, drawn as inline SVG so they inherit
`currentColor` and need no network. File types get a filled tile glyph, not a photograph.
