# Gryphon Robotics website

Student-maintained static site for FRC Team 5549. There is no build step and no
runtime dependency: edit the committed HTML, CSS, JS, images, and PDFs directly,
then push.

The original Squarespace-to-GitHub-Pages conversion was a one-time import. The
converter and raw scrape are historical artifacts kept on the
`squarespace-mirror` branch; students do not need them.

## What's here

- `index.html` — home page; `<slug>/index.html` — every other page
- `assets/css/site.css`, `assets/js/site.js` — styling, mobile menu, countdown
- `assets/images/`, `assets/downloads/` — only referenced, deduplicated files
- `.nojekyll` and `favicon.ico` — GitHub Pages and default-icon support
- `404.html` — custom not-found page
- `check_site.py` — stdlib validator for links, structure, and contrast

Generated pages already have one `<h1>`, a meta description, account-neutral
Open Graph tags (`og:site_name`, `og:title`, `og:description`, `og:type`),
and non-filename alt text — keep those when editing by hand.

The site never hardcodes a deploy URL. Once your fork's Pages site is live,
run the helper once with your own URL to add `og:url`, `og:image`,
`sitemap.xml`, and `robots.txt`:

```bash
python3 add_og_meta.py --base https://<username>.github.io/<repo>
```

It is idempotent — re-run it after renaming pages or changing the base URL.
Run it with no argument to strip those URL-dependent pieces instead.

### Slug ↔ season cheat sheet

Some folder names are leftovers from Squarespace and do not match their content:

| Folder | What it is |
| --- | --- |
| `new-page-1` … `new-page-4` | Robots: 2026 Solaris, 2025 Scylla, (2025 backup), 2024 Siren |
| `selqet`, `2022-pandora`, `2021-game-design`, `2020-manticore` | Robots 2023–2020 |
| `gemini`, `toothpick`, `guillotine`, `kraken`, `lady-guinevere`, `cassie` | Robots 2019–2015 |
| `20262027-leadership`, `25-26-leadership` | Leadership 2026-27, 2025-26 |
| `new-page-2` | 2024-2025 Leadership |
| `20232024-leadership` … `20212022-leadership` | Leadership 2023-24 … 2021-22 |
| `2020-2021-leadership`, `2019-2020-team`, `team`, `about` | Leadership 2020-21, 2019-20, 2018-19, 2017-18 |
| `20252026`, `20242025`, `20232024` | Galleries 2025-26 … 2023-24 |
| `20212022` | Gallery **2022-2023** |
| `new-page`, `2019-gallery`, `2018-gallery`, `2017-gallery` | Galleries 2019-20, 2018-19, 2017-18, 2016-17 |
| `animations` | Animation gallery |

When you rename a folder, update every page that links to it — then run
`python3 check_site.py` to catch broken links.

Layouts are responsive grids; the countdown and centered banner are local. All
links and assets are relative, so both `https://<username>.github.io/<repo>/`
and `https://<username>.github.io/` work without edits.

## Publishing

Make `main` the repository's default branch. In **Settings → Pages**, choose
**Deploy from a branch**, then select `main` and `/ (root)`. Push to `main`;
GitHub republishes automatically. No Jekyll or Actions workflow is needed.

- **Project site:** keep the repo name and use
  `https://<username>.github.io/<repo>/`.
- **User site:** rename the repo to `<username>.github.io`; the site moves to
  `https://<username>.github.io/` with no content changes. If the remote does
  not update, run `git remote set-url origin git@github.com:<username>/<username>.github.io.git`
  and refresh any shared links.
- **Custom domain:** set it under **Settings → Pages → Custom domain** and
  configure DNS.

## Day-to-day edits

1. First checkout only: `git clone --depth 1 <repo-url>` — `main` still carries
   the original Squarespace scrape in its history, so a full clone is ~185 MB.
   (`git pull` works fine on a shallow clone.)
2. Edit `index.html`, `<slug>/index.html`, or files under `assets/`.
3. Preview with `python3 -m http.server 8000` and open `http://localhost:8000/`.
4. `git add . && git commit -m "Describe the change" && git push`

Run `python3 check_site.py` before pushing. A GitHub Action runs the same check
on pushes and pull requests to `main`; it does not build or publish the site.

Use relative paths: `assets/...` from the home page and `../assets/...` from a
page folder.

To add a page, copy an existing `<slug>/index.html`, edit it, and add the nav
link to every page — navigation is duplicated intentionally; there is no
generator.

The countdown uses the `data-deadline` timestamp in `index.html`. Update it and
the visible `<p class="countdown-date">` text together:

```bash
TZ=America/New_York date -d '2027-01-09 12:00' +%s
```

## Historical conversion

`migrate_to_gh_pages.py` and the raw Squarespace scrape are kept on the
`squarespace-mirror` branch for provenance only. Do **not** run the converter on
the maintained site: it rewrites every page, stylesheet, script, and asset, and
clears `assets/images/` and `assets/downloads/`, which would discard hand edits.

If you need to inspect or rebuild from the original scrape, work from an
archive checkout, not `main`:

```bash
git worktree add ../frc5549-archive squarespace-mirror
cd ../frc5549-archive
python3 migrate_to_gh_pages.py --dry-run
python3 migrate_to_gh_pages.py --output /tmp/gh-pages-review
```

Never copy generated output back over `main` without reviewing the diff.
