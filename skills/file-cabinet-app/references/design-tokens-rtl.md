# Design tokens, Arabic RTL, components

The owner's identity is a paper-and-ink look with a gold accent, used across his channel
graphics, his reading app and his film lower-thirds. This app must look like it belongs to
that family: warm paper, deep ink, one gold accent, no gradients except a soft paper shadow.

## Colour

| Token | حِبر (default) | ليل (night) | زليج (tile) |
| --- | --- | --- | --- |
| `--bg` | `#f6f3ee` | `#14110e` | `#eef2ef` |
| `--surface` | `#fffaf0` | `#1d1915` | `#ffffff` |
| `--ink` | `#241f1a` | `#f3e9d7` | `#1d2422` |
| `--muted` | `#6b5f52` | `#a99c88` | `#5d6b66` |
| `--line` | `#e2dad0` | `#2f2822` | `#d6e0db` |
| `--accent` | `#d9a441` | `#e0b45c` | `#1f6f6b` |
| `--accent-ink` | `#20180f` | `#1a1409` | `#ffffff` |

Type colours for file icons: audio `#b4593f`, image `#4f7a4a`, book `#6b5aa0`,
data `#4a6b8a`, page `#8a6b3f`, other `#7a6c58`. Never colour the text itself.

## Type

- UI: **Cairo** (400/600/700), Arabic + Latin subsets, self-hosted woff2.
- Display (screen titles, the app name, book titles): **Amiri** 700.
- Scale (rem, 16 px base): 0.75 / 0.8125 / 0.9375 / 1.0625 / 1.25 / 1.5 / 1.9.
- Line height 1.7 for Arabic body, 1.25 for display. Letter spacing 0 everywhere; Arabic
  never takes tracking.

## Space and shape

- Space scale: 4, 8, 12, 16, 20, 24, 32.
- Radii: 14 px cards, 12 px rows, 999 px chips and the player bar, 18 px sheets.
- Shadow: `0 1px 0 var(--line)` for separation, plus `0 8px 24px rgba(36,31,26,.08)` for the
  player bar and sheets only. No shadow on list rows.
- Page padding: 16 px; 24 px from 600 px width.

## RTL rules

- `<html dir="rtl" lang="ar">`; all spacing uses logical properties (`margin-inline-start`,
  `padding-inline-end`, `inset-inline-start`). Never `left`/`right` for layout.
- Numbers, sizes and times stay LTR: wrap in `<span dir="ltr">`. File paths stay LTR too and
  are ellipsised from the middle, so the extension survives.
- Chevrons and back arrows point right (`←` becomes `→` mirrored: use a glyph that flips with
  `transform: scaleX(-1)` on a single arrow asset).
- The ⋯ menu opens to the inline-start side on phones so the thumb reaches it.
- Icons are direction-neutral except the back arrow and the "next/previous" transport
  controls, which must be mirrored for RTL (next = left).

## Components

- **Project card**: 1 px line, surface fill, 14 px radius, 16 px padding. Title in Amiri 700
  1.25rem, domain in Latin 0.75rem muted LTR, a meta row of count · size · date, and a 3 px
  accent bar at the inline-start edge.
- **Chip**: 999 px, 1 px line, muted text; active = accent fill with `--accent-ink` text.
- **File row**: 56 px min height, icon tile 40x40 with 10 px radius and a 12% tint of the type
  colour, title 0.9375rem 600, path 0.75rem muted LTR, size 0.75rem muted LTR, ⋯ 44x44.
- **Player bar**: fixed bottom, surface fill, 1 px top line, safe-area padding, artwork/icon
  40x40, title + group, transport row, scrubber as a 2 px track with a 12 px thumb.
- **Sheet**: bottom sheet on phones (max-height 88vh, drag handle 36x4), centred dialog from
  720 px.
- **Toast**: bottom, above the player bar, 2.4 s, one line, surface + line, no icon.

## Copy voice

Darija by default, with a Fusha switch in settings. Short, concrete, no exclamation marks:

- Empty: «ما كاين حتى ملف فهاد المشروع.»
- Failed: «ما قدرناش نجيبو الفهرس.»
- Copied: «تنسخ الرابط.»
- Downloading: «كنحمّل… 42%»
- Saved: «تحمّل فالتنزيلات.»

## Iconography

One stroke weight (1.75 px at 24 px), rounded caps, drawn as inline SVG so they inherit
`currentColor` and need no network. File types get a filled tile glyph, not a photograph.
