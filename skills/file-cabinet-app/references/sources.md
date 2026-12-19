# Sources behind this skill

Every pattern in this skill traces to one of these. Checked 2026-12-19.

## File-manager anatomy and states

- Beamline UI, "File manager" block - views (My files, Shared, Recent, Starred, Trash),
  storage meter, breadcrumb, grid/list, details panel, upload dialog, and the full state list
  (loading, failed, empty, no search match, upload in progress, change refused).
  https://beamline.io/components/file-manager
- UI Thing, "Files - File Manager" - six concrete layouts: grid with bulk bar, sortable table,
  folder browser with breadcrumbs, sidebar tree with counts, recents grouped by day, trash
  with restore.
  https://uithing.com/blocks/files-file-manager
- Wingo UI, "React File Manager" - selection model, keyboard map, mobile rules (list first,
  long press to select, bottom sheets), and the difference between a "file manager" and a
  Finder-style browser.
  https://wingo-ui.com/blog/react-file-manager
- Envy Design, "Folder tree and file list" - the three-way agreement between tree, breadcrumb
  and list; mobile tree as a bottom sheet; wording for empty and delete states.
  https://envydesign.jp/patterns/en/tree-file-manager/
- RFile documentation, "Views, search, and navigation" - per-tab history, back/forward/up,
  breadcrumbs, quick-access bookmarks, view modes, per-folder state.
  https://rfile.app/docs/views-and-navigation

## How the real products behave

- Nextcloud user manual, "Accessing your files using the Nextcloud web interface" - left
  sidebar views (All files, Recent, Favorites, Shares, Tags, Deleted files), breadcrumb trail,
  thumbnail previews.
  https://docs.nextcloud.com/server/latest/user_manual/en/files/access_webgui.html
- Google Drive Help, "Organize your files in Google Drive" - naming conventions, folder
  colours, star for quick access, details side panel with descriptions.
  https://support.google.com/drive/answer/2375091

## Skills format

- Anthropic skills repository - folder per skill, `SKILL.md` with `name` + `description`
  frontmatter, optional `references/`, `assets/`, `scripts/`.
  https://github.com/anthropics/skills/
- Claude documentation, "Create custom skills" - progressive disclosure, keep `SKILL.md` under
  500 lines, move detail into references.
  https://claude.com/docs/skills/how-to

## Hosting facts

- surge CLI behaviour (`pull`, `publish`, project size limits, `Range` support on large files)
  established by running the CLI against the account on 2026-12-17 and 2026-12-19.
- No CORS headers on surge responses: verified with
  `curl -D - -H 'Origin: https://raff-khazna.surge.sh' https://raff-books.surge.sh/books/catalog.json`.
