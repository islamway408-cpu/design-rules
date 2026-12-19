# Information architecture and navigation

Grounded in how Drive, Nextcloud, Dropbox and the file-manager pattern libraries actually
lay out a file surface (see `sources.md`). The shape below is the smallest one that still
feels like a real cabinet on a phone.

## Screens

### 1. الرئيسية - projects

- App mark + name, one line of context ("كل ملفاتي فبلاصة واحدة").
- A single search field. Typing searches **across every project** and switches the screen to
  results; clearing it returns to projects.
- Totals strip: number of projects, number of files, total size, and the index date.
- Project cards, one per project: name, domain, file count, total size, last update, and a
  thumbnail when the project has a cover image. Tap opens the project.
- Footer: refresh action and the app version.

### 2. مشروع - one project's files

- Sticky header: back, project title, count and size, refresh.
- Search field scoped to the project.
- Type filter chips: الكل · صوت · صور · كتب · بيانات · أخرى, each with its count. Chips are
  the Drive/Nextcloud answer to "where are my audio files".
- Optional view switch: list (default on phones) and grid (thumbnails, best for images).
- Files grouped by `group`, each group a collapsible section with a count and total size.
- Every row: type icon, title, path (small, muted, one line, ellipsised from the middle),
  size, and a ⋯ menu.

### 3. ملف - the file itself

- **audio**: plays in the persistent bottom bar. Play/pause, 15 s back and forward, scrubber,
  time, speed (0.75/1/1.25/1.5/2), next/previous inside the current group, and a queue from
  the group. Media Session metadata so the lock screen shows the title.
- **image**: full-screen viewer, swipe between the images of the same group, pinch/double-tap
  zoom, close on swipe down or back.
- **data/page/book**: a sheet with a readable preview for text-like types; book files offer
  download and "open in the reading app".
- **other**: download only.

### 4. البحث - global search

Results are files, not projects. Each row shows the file title, then `project · path`. The
query matches title, path and project name, in Arabic and Latin, with Arabic diacritics and
the ta-marbuta ignored (`ة` = `ه`, alef variants normalised). No results is a designed state
with a "clear" action.

### 5. الإعدادات - settings

Theme (حِبر / ليل / زليج), label language (داريجة / فصحى), text size, refresh indexes now,
storage of the cache with a clear button, about with the app version and the APK link.

## Navigation model

- One back stack: projects → project → file. Android hardware back pops it; the WebView
  wrapper forwards back to the page first.
- No hamburger drawer and no sidebar. On a phone a drawer hides the only navigation the app
  has; the project list *is* the drawer. On a tablet the project list becomes a left rail and
  the file list sits beside it.
- The player bar is always mounted when something is loaded; it never covers the last row
  (list gets bottom padding equal to the bar height).

## Actions, per item

| Action | Where | Notes |
| --- | --- | --- |
| فتح / تشغيل | tap on row | audio plays, image opens, text previews |
| تحميل | ⋯ menu and the player bar | blob download on web, DownloadManager in the APK |
| نسخ الرابط | ⋯ menu | absolute URL, toast confirms with the copied host |
| مشاركة | ⋯ menu | `navigator.share` when available, else copy |
| فتح فالموقع | ⋯ menu | opens the raw URL in the browser |

Long-press a row on touch to open the same menu without hunting for the dots.

## States

Design all six; a blank screen is a bug.

1. **Loading**: skeleton rows that hold the shape of the list, plus a thin top progress line.
2. **Empty project**: "ما كاين حتى ملف فهاد المشروع" with the index date and a refresh action.
3. **No search results**: the query echoed, and a "حيّد البحث" button.
4. **Failed**: the reason in one line ("ما قدرناش نجيبو الفهرس") and a "عاود" button.
5. **Offline with cache**: the cached list renders, plus a bar "هاد اللائحة من 16:40 — بلا إنترنت".
6. **Refreshing**: a small spinner in the header, list stays interactive.

## Motion

- Row press: 90 ms scale to 0.99, no ripple across the whole row.
- Screen change: 180 ms slide + fade in the direction of travel (RTL: forward slides from
  the left).
- Player bar: slides up 220 ms; the artwork/icon pulses while buffering.
- Respect `prefers-reduced-motion`: all of the above become instant.

## Accessibility

- Every row is one focusable element with `aria-label` "title, type, size".
- Hit targets at least 44x44 px; the ⋯ button 44x44 even when the glyph is 18 px.
- Contrast: body text at least 7:1 on the paper and night themes; muted text at least 4.5:1.
- The scrubber is a real `<input type=range>` with a label, so TalkBack can operate it.
- Focus ring visible on keyboard focus only (`:focus-visible`), 2 px accent.
