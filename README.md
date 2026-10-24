# aicracker.com — Stochastic Path

Personal site of Lipeng Lai. Jekyll 4, no theme gem — all layouts and CSS live
in this repo. Every section exists in English (`/en/…`) and Chinese (`/zh/…`).

## Running it locally

```sh
bundle install
bundle exec jekyll serve      # http://127.0.0.1:4000
```

## How the two languages are wired together

A document declares `lang:` (`en` or `zh`) and `ref:` (a shared translation
key). Two documents with the same `ref` and different `lang` are a translation
pair: the language switch in the header links them, `<link rel="alternate"
hreflang>` is emitted for both, and the post page shows a link to the other
version. A document with no counterpart still works — the switcher falls back to
the other language's home page.

UI strings (nav labels, buttons, dates) come from `_data/i18n.yml`. Nothing in a
layout should contain user-visible English or Chinese text directly.

## Adding content

### A blog post

```sh
python3 create_post.py my-article-slug --en "English title" --zh "中文标题"
```

Writes `_posts/en/<date>-<slug>.md` and `_posts/zh/<date>-<slug>.md`, which
publish at `/en/blog/<slug>/` and `/zh/blog/<slug>/`. Keep slugs ASCII — the
pre-2026 posts used Chinese titles in the URL, which produced unshareable
percent-encoded links.

### A publication

`_data/publications.yml` is **generated** — edit
`script/publications_source.yml` instead and run:

```sh
python3 script/sync_publications.py
```

Add an entry with `key`, `year`, `kind` (`journal` or `preprint`), `authors`,
`title`, `venue` and `venue_zh`. The script fills in the abstract and the link
from PubMed, Crossref, arXiv, bioRxiv or OpenReview, preferring PubMed because
Crossref mangles subscripts and markup for some publishers. Supply a `doi`,
`arxiv` or `openreview` hint when you have one; the script reports anything it
cannot resolve by title.

Abstracts are cached in `script/.publications_cache.json` (untracked), so
adding one paper does not re-fetch the rest. `--only KEY` refreshes one entry,
`--dry-run` writes nothing.

Titles and abstracts stay in English on both language pages: a paper title is a
citable string, and a translated one cannot be searched for.

### A novel

A novel is written in one language and is **not** translated. Both
`/en/fictions/` and `/zh/fictions/` list every novel; an entry whose language
differs from the current interface is tagged with its language and links into
its own language tree.

1. Add the novel to `_data/fictions.yml` with `slug`, `lang`, `status`,
   `cover`, `title` and `blurb` — `title` and `blurb` are plain strings in the
   novel's own language. `series`, `meta` and `volumes` are optional.
2. Create the detail page `<lang>/fictions/<slug>.md` (front matter only —
   copy an existing one).
3. Put chapters in `_fictions_<lang>/<slug>/`. Each needs `title:`,
   `novel: <slug>`, `order: <n>` and, if the novel has `volumes`, a `volume:`
   naming one of their keys. The sidebar, the table of contents and the
   previous/next links all derive from `order`.

To import chapters that already exist as `NN-title.md` files with a `# ...`
heading on the first line:

```sh
python3 script/import_novel.py <chapters dir> <slug> --lang zh
```

It strips the heading (the layout renders the title) and turns a lone `*`
scene-break line into a styled element — Kramdown would otherwise read it as an
empty list item. Volume assignments live in the `VOLUMES` table in that
script.

### Importing a WeChat article

```sh
python3 script/fetch_wechat.py 'https://mp.weixin.qq.com/s/ARTICLE' /tmp/wechat-article
```

This standard-library Python script saves the public page, a structured body,
metadata (including the original publication time), and downloaded images in
a new staging directory. It checks for the article body and rejects verification
or error pages. If a request returns a verification page, it stops; a successful
fetch does not require browser automation. `--html FILE` processes a previously
saved page, and `--no-images` extracts image URLs without downloading them.

Use the staged content to prepare the Chinese post and its English translation;
keep their date, ASCII slug, `ref` and `wechat_url` identical. Preserve the source
paragraphs, references and figure order, and translate captions and image labels
for the English edition. Move publication images into `assets/img/posts/<slug>/`;
keep the raw page and staging files outside the public site. WeChat headings may
be styled paragraphs, so review their hierarchy before converting to Markdown.
The shared blog layout already supplies the title, reading time and account card.

For `fund-exits-and-evidence-maturity`, the Chinese post retains the three
original PNGs; `script/make_fund_exit_diagrams.py` generates the English SVGs.

### Charts in a post

Charts imported from WeChat arrive as raster images with the labels burnt in,
so they cannot be translated or themed. `script/make_charts.py` rebuilds them
as SVG in both languages under `_includes/charts/<post>/{en,zh}/`, and the
posts inline them with `{% include %}`.

Inlined, not referenced through `<img>`: an SVG loaded via `<img>` is an
isolated document, so it cannot see the page's `data-theme` and would not
follow the light/dark toggle. Inline, the text and axes are `currentColor` and
track the theme; only the data series carry fixed colours, chosen to hold up on
both backgrounds.

Every chart already prints its own title, so those figures carry no
`<figcaption>` — it would repeat the same sentence twice.

A fixed series colour that holds up as a fill or stroke can still be too dark
to read as *text* on the dark background. Give such text `class="accent-text"`
and `assets/css/style.css` lightens it in dark mode (CSS beats the SVG's `fill`
attribute). `script/make_lab_diagrams.py` does this for its purple labels.

### Quotes in Chinese posts

Kramdown infers quote direction from surrounding whitespace. Chinese has none,
so a straight `"` becomes a closing quote at both ends. `script/fix_cjk_quotes.py`
converts straight pairs in `_posts/zh/` to proper curly ones, masking fenced
code, `{% highlight %}` blocks, indented code, inline code and HTML tags first —
a quote inside a shell command is syntax, not punctuation. Run it after
importing Chinese prose from anywhere.

### Art and music

Edit `_data/arts.yml` and `_data/music.yml`. Art images go in
`assets/img/arts/` (keep them web-sized). A music release uses exactly one of
`audio:` (a file under `assets/audio/`), `embed:` (an embeddable player URL) or
`link:` (a plain outbound link).

GitHub Pages caps a site at roughly 1 GB with a 100 MB limit per file, so host
large audio externally and use `embed:`.

## WeChat

No URL opens a WeChat account, so the entry point is a QR code the reader
scans. `wechat` in `_config.yml` holds the account name, id and image paths.
The QR was generated from the id via `open.weixin.qq.com/qr/code?username=<id>`
and is committed rather than hot-linked, so no visitor IP reaches Tencent and
the image cannot break underneath us. Regenerate it the same way if the account
changes.

It appears in three places: an icon in the footer on every page (a `<details>`
disclosure, so it works without JavaScript), a compact card on each language's
home page, and a full card at the end of every post — the last being the
highest-intent moment. The home-page card is what makes the account
discoverable; the footer icon only has to sit quietly alongside the others.

A post that first appeared on the account can set `wechat_url` in its front
matter; the card then credits the account and links to the original.

Scanning happens inside WeChat, so it cannot be measured. Only the "read the
original" link is instrumented, as `/wechat/original`.

## Analytics

Configured in `_config.yml` under `analytics`, and loaded **only** when
`JEKYLL_ENV=production` — a local preview never reaches the counter.

```yaml
analytics:
  provider: goatcounter   # goatcounter | umami | cloudflare | "" to disable
  site: "umbriel"         # GoatCounter subdomain / Umami website id / CF token
  host: ""                # set only for a self-hosted instance
```

All three providers are cookieless and store no per-visitor identifier, so the
site needs no consent banner. If the script is blocked — by an ad blocker, or
from a network where the provider is unreachable — the page is unaffected and
the visit simply goes uncounted. Expect the totals to be an undercount.

**Per-item events.** Arts and Music are one page each, so a page view cannot
say *which* artwork or track drew attention. The layouts tag those elements
with `data-track="/art/<key>"` and `data-track-title`, and `assets/js/site.js`
fires an event when an artwork is opened full size or a track is played. Adding
an item to `_data/arts.yml` or `_data/music.yml` needs no further wiring — the
`key` is the event name. Externally embedded players (`embed:`) cannot be
tracked; only local `audio:` files and outbound `link:` clicks are.

GoatCounter's script deliberately ignores `localhost` and `127.0.0.1`, so the
setup cannot be confirmed from a local preview — check the dashboard after the
first deploy. The 404 page is counted too, since that is how broken inbound
links surface; the root language gate is not, because it redirects immediately
and would double-count every landing.

**Reporting.** Each article exists twice, at `/en/blog/<slug>/` and
`/zh/blog/<slug>/`, which analytics counts as two pages:

```sh
export GOATCOUNTER_SITE=umbriel
export GOATCOUNTER_TOKEN=...        # Settings -> API tokens
python3 script/traffic_report.py --days 30
```

merges the pair on the shared slug so one article reads as one number, while
still showing the language split.

**Public view count.** Each post's header shows a view count after the reading
time, the sum of both language versions. `assets/js/site.js` reads it from
GoatCounter's public counter (`/counter/<path>.json`), which works only while
**Settings → Allow adding visitor counts on your website** is on. If the
request fails or the count is zero, nothing is shown: an ad blocker or an
unreachable network hides the number rather than displaying a false 0. Like
the tracking script, the count is rendered only in production builds.

## Deployment

Pushing to `branch2022` runs `.github/workflows/pages.yml`: build with Jekyll,
run `script/check_links.rb` (fails the build on a broken internal link), deploy
to GitHub Pages. The custom domain comes from `CNAME`.

The repo's **Settings → Pages → Build and deployment → Source** must be set to
**GitHub Actions**.

## Old URLs

The pre-2026 posts were published at percent-encoded Chinese paths. Each
migrated post carries a `redirect_from:` entry, so the old links still resolve.
Do not delete those entries.
