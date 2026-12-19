---
name: file-cabinet-app
description: Build a personal file-cabinet app (Drive-like browser) over static hosting that has no API, such as surge.sh. Use when someone wants one app that lists every project and file they host, with browsing, search, inline audio playback, image viewing, download and copy-link, on the web and as a signed Android APK. Also use when adding or refreshing a `_manifest.json` file index and a master `projects.json` index for static sites.
version: 1.0.0
---

# File cabinet app over static hosting

A static host serves files but cannot list them. So the app never asks the host for a
directory: every project carries a generated `_manifest.json`, and one master index lists
the projects. The app is a reader of those two JSON files.

This skill is the reusable method: index format, information architecture, navigation,
visual system, states, and the Android wrapper. It was written from the app built for
Youssef (خزانة, `raff-khazna.surge.sh`), which covers `raff-books` and `raff-sawt`.

## When to use

- "Put all my projects in one app", "I want to see my files without opening the site".
- A host with no listing API: surge, plain S3/GCS buckets with no index, GitHub Pages.
- You need the index to stay fresh as projects grow.

## The four moving parts

1. `_manifest.json` at each project root: every file with path, size, type, title, group.
2. `projects.json` at the app root: the master index of projects and where their manifests are.
3. The app: one page, no framework, reads (2), then (1), renders, plays, downloads.
4. The Android wrapper: a WebView around the same page, built and signed locally.

Read `references/manifest-and-hosting.md` before you write the generator: it has the exact
schemas, the surge pull/publish flow that avoids deleting files, and the CORS trap.

## Procedure

1. **Get the real file list, never guess it.** On surge: `surge <domain> pull -p <dir>` copies
   the live revision down, including files no page links to. Brute-force path probing always
   misses files. Check the pulled tree before anything else.
2. **Write titles for humans.** A manifest entry needs a readable title, not `section-3.mp3`.
   Prefer titles the site already publishes (an index page, a catalog JSON), then a rules
   file, then a prettified filename.
3. **Generate the manifests** with `scripts/make_manifest.py`, publish each project, verify
   `https://<domain>/_manifest.json` returns 200 and parses.
4. **Generate the master index** with `scripts/make_index.py`, which also copies each manifest
   into the app as a same-origin mirror (see the CORS trap).
5. **Build the app** to the IA in `references/ia-navigation.md` and the tokens in
   `references/design-tokens-rtl.md`. Copy the shipped app as a starting point when it fits.
6. **Wrap it for Android** (see the last section) and publish the APK next to the app.
7. **Verify by eye**: screenshot home, a project, search, the player and the viewer at
   390x844, then again on the live domain. Fix what you see, not what you assumed.

## Information architecture

Four levels, no more:

```
المشاريع (projects)  →  مشروع (project)  →  مجموعة (group/folder)  →  ملف (file)
```

- **Projects** is home: cards with the project name, file count, total size, last update.
- **Project** opens on its file list. Groups are collapsible sections, newest first.
- **File** opens in place: audio plays in the bottom bar, images open full screen,
  text/JSON opens a sheet, anything else downloads.
- **Search** is global and always one tap away; results carry their project and path.

Never nest deeper than a project. If a project has folders, they are groups inside it, not
another navigation level.

## Non-negotiables (learned from real use)

- **The link is the unit of trust.** Every file shows its full path and size, and copy-link
  copies the real URL. If the app cannot say where a file lives, it is not a cabinet.
- **Downloads must land on the device**, with a visible result (progress, then "saved").
  In a WebView that means `DownloadManager`, not `window.open`.
- **Audio keeps playing while you browse**, and the lock screen shows what is playing.
- **Offline is a state, not an error.** Cached manifests render with an "as of" stamp.
- **Empty, loading and failed are designed screens**, not blank space.
- **One accent colour, one type scale, two themes.** The owner's identity wins over fashion.

## Files in this skill

- `references/manifest-and-hosting.md` - schemas, generator rules, surge pull/publish, CORS, deploy checks.
- `references/ia-navigation.md` - screens, navigation, actions, states, mobile behaviour, accessibility.
- `references/design-tokens-rtl.md` - colours, type, spacing, RTL rules, components.
- `references/sources.md` - the real references this skill was built from, with URLs.
- `scripts/make_manifest.py` - build `_manifest.json` for one project directory.
- `scripts/make_index.py` - build `projects.json` plus same-origin manifest mirrors.
- `assets/titles.example.json` - title rules format.

## Android wrapper, the short version

No Gradle needed for a one-screen WebView app, and no Android Studio:

```
javac  -classpath android.jar -d classes MainActivity.java
d8     --lib android.jar --output dex/ classes/**/*.class
aapt2  compile res/ && aapt2 link -o base.apk --manifest AndroidManifest.xml -I android.jar
zip    base.apk classes.dex + assets/www
zipalign -f 4 base.apk aligned.apk
apksigner sign --ks keystore.jks aligned.apk
```

Load the live site in the WebView so the app updates without a rebuild, and fall back to a
bundled offline page when the first load fails. Add a `DownloadListener` that hands the URL
to `DownloadManager` with `DIRECTORY_DOWNLOADS`. Do not call `webView.onPause()` in the
activity's `onPause()`, or audio stops when the screen locks. Verify with
`apksigner verify --print-certs` and `aapt2 dump badging` before shipping.
