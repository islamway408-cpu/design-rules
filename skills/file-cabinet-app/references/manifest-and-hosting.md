# Manifests, indexes and hosting

## 1. Per-project manifest: `/_manifest.json`

Lives at the project root, published with the site. Schema (v1):

```json
{
  "v": 1,
  "id": "raff-sawt",
  "title": "مكتبة الصوت",
  "domain": "raff-sawt.surge.sh",
  "baseUrl": "https://raff-sawt.surge.sh/",
  "generatedAt": "2026-12-19T16:40:00Z",
  "count": 12,
  "totalBytes": 140785135,
  "files": [
    {
      "path": "tariq-aldhahab/01-intro.mp3",
      "size": 1393729,
      "type": "audio",
      "mime": "audio/mpeg",
      "title": "إنترو السلسلة",
      "group": "طريق الذهب"
    }
  ]
}
```

Field rules:

- `path` - URL path relative to the project root, no leading slash, percent-encoded when fetched.
- `size` - bytes, from `stat`. Used for the size column and the total.
- `type` - one of `audio`, `image`, `book` (epub/pdf), `data` (json/txt/csv), `page` (html),
  `archive` (zip), `video`, `other`. Drives the icon and which viewer opens.
- `mime` - real content type, from the extension map. The host may not set one.
- `title` - human label. Never a raw slug if a better name exists.
- `group` - the folder or collection it belongs to. Groups render as sections in the app.

The manifest itself and host plumbing (`CNAME`, `.surge/`) are never listed.

## 2. Master index: `projects.json`

At the app root, next to `index.html`:

```json
{
  "v": 1,
  "generatedAt": "2026-12-19T16:40:00Z",
  "projects": [
    {
      "id": "raff-books",
      "title": "مكتبة الكتب",
      "domain": "raff-books.surge.sh",
      "baseUrl": "https://raff-books.surge.sh/",
      "manifest": "https://raff-books.surge.sh/_manifest.json",
      "mirror": "manifests/raff-books.json",
      "cover": "https://raff-books.surge.sh/books/alam1347-j1/cover.jpg",
      "count": 36,
      "totalBytes": 238425788,
      "generatedAt": "2026-12-19T16:40:00Z"
    }
  ]
}
```

`manifest` is the canonical URL for anyone else. `mirror` is the same JSON copied onto the
app's own domain. The app reads `mirror` first; see the CORS trap.

## 3. Titles

Order of preference:

1. **Published titles.** If the site has an index page or a catalog JSON with names, parse it.
   Example: `raff-sawt`'s `index.html` carries `['01-intro.mp3', 'إنترو السلسلة', 1393729]`
   triples; `raff-books`'s `books/catalog.json` carries book titles.
2. **A rules file** (`assets/titles.example.json`): `exact` path map plus `rules` of
   `{re, title, group}` where `{1}`, `{2}` are regex groups.
3. **Prettified filename**: strip the extension, split on `-`/`_`, drop leading numbers,
   title-case Latin, keep Arabic as is.

Never invent a title that claims content the file does not have.

## 4. Getting the true file list on surge

Surge has no listing endpoint and the CLI has no "add one file" mode: a publish syncs the
whole directory and **deletes remote files that are not in it**. So:

```bash
surge login                       # account that owns the domains
surge <domain> pull -p ./site     # exact copy of the live revision, .surge/base.json included
# add or edit files in ./site, generate _manifest.json there
surge ./site <domain>             # publish; unchanged files are deduped by hash
```

`pull` is the only safe way to touch an existing project. Path probing (`curl -I` guesses)
is not: the books project has plates numbered 01, 03, 06, 08 ... with gaps, and no page
links them.

Useful facts:

- A project can hold roughly 450 MB and about 10,000 files on the free plan; a single file
  up to ~60 MB works and serves with `Range`.
- The project's own `_manifest.json` and `projects.json` must not be excluded by
  `.surgeignore`. Files starting with `_` publish normally; verify after deploy.

## 5. The CORS trap

surge sends no `Access-Control-Allow-Origin`. A page on `raff-khazna.surge.sh` **cannot**
`fetch()` `https://raff-books.surge.sh/_manifest.json`. Media and images still load, because
`<audio src>` and `<img src>` are not CORS-gated.

Therefore:

- Copy every manifest into the app as `manifests/<id>.json` at deploy time and fetch that
  (same origin). `scripts/make_index.py` does this.
- Keep the canonical `_manifest.json` in each project anyway: it is the source of truth for
  other consumers and for the APK if it ever needs to fetch directly.
- Downloads: a cross-origin `<a download>` is ignored by Chrome, so the web app downloads by
  fetching the URL into a blob (needs CORS) or by opening the file. The APK path is different:
  the WebView's `DownloadListener` receives the URL and `DownloadManager` fetches it, no CORS
  involved. Design the button to work in both: try blob fetch, fall back to opening the URL,
  and let the native listener catch it in the app.

## 6. Deploy checks

After each publish:

```bash
curl -s -o /dev/null -w '%{http_code}\n' https://<domain>/_manifest.json
curl -s https://<domain>/_manifest.json | python3 -c 'import json,sys; d=json.load(sys.stdin); print(d["count"], d["totalBytes"])'
```

The count and total must match the local generator output. If the manifest 404s, the deploy
did not include it: check `.surgeignore` and the directory you published from.
