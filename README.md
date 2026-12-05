# depo1405.github.io

Static site for **Mojtaba Maniya**, freelance automation developer (Telegram/WhatsApp ordering & booking bots, reminders, lead capture, website fixes). Plain HTML + one CSS file, no build step required by GitHub Pages, no JS frameworks.

Live URL (after push): https://depo1405.github.io/

## Layout

```
index.html            English home (hero, services, how it works, work, FAQ, contact)
fa/ ar/ tr/           Persian (RTL), Arabic (RTL), Turkish home pages, hreflang-linked
blog/index.html       Blog index (generated)
blog/<slug>/index.html  Posts (generated)
blog/_template.html   Post template used by tools/new_post.py (noindex line is stripped on build)
blog/feed.xml         RSS feed (generated)
content/posts/*.md    Post sources (Markdown + front matter) — the source of truth for the blog
assets/style.css      The only stylesheet
assets/favicon.svg, assets/og.png   Icon and 1200x630 social preview
sitemap.xml robots.txt 404.html .nojekyll
tools/new_post.py     Add/update a post; rebuilds blog index, RSS and sitemap
tools/build_home.py   Regenerates the 4 home pages from the copy inside the script
tools/check_links.py  Checks internal links, #anchors, sitemap, JSON-LD and basic HTML structure
```

Everything uses root-relative URLs (`/assets/style.css`), so the repo must be served at the domain root — it is, as `depo1405.github.io`.

## Add a blog post (one command)

1. Write a Markdown file, e.g. `drafts/barber-reminders.md`:

   ```markdown
   ---
   title: How Barbers Can Cut No-Shows With Telegram Reminders
   description: 120–160 characters that answer the searcher's question.
   slug: barber-no-show-reminders        # optional (made from title; latin a-z, 0-9, hyphens)
   date: 2026-12-06                      # optional (default: today)
   lang: en                              # en | fa | ar | tr (default en)
   keywords: barber no show reminders, telegram appointment reminder
   ---
   Intro paragraph...

   ## A heading
   - list item
   ```python
   print("code")
   ```
   ```

2. Run from the `site/` folder:

   ```bash
   python3 tools/new_post.py drafts/barber-reminders.md && python3 tools/check_links.py
   git add -A && git commit -m "Post: barber no-show reminders" && git push
   ```

`new_post.py` copies the source to `content/posts/YYYY-MM-DD-slug.md`, renders `blog/<slug>/index.html` (title, meta description, canonical, Open Graph, BlogPosting JSON-LD, reading time, CTA), and regenerates `blog/index.html`, `blog/feed.xml` and `sitemap.xml`. Re-running it with the same slug updates the post. It warns when the title or description length is outside the usual SEO range.

Supported Markdown: `##`/`###` headings (the post title is the only `<h1>`), paragraphs, `-` and `1.` lists (`- [ ]` renders ☐), `>` quotes, fenced code, `inline code`, `**bold**`, `*italic*`, `[links](url)`, pipe tables. No external dependencies (Python 3.8+ standard library).

Other commands:

- `python3 tools/new_post.py --rebuild` — re-render every post after editing the template, CSS classes or copy in `UI` inside the script.
- To delete a post: remove its `content/posts/*.md` and its `blog/<slug>/` folder, then `--rebuild`.
- `python3 tools/build_home.py` — after editing home-page copy (all 4 languages live in the `TEXT` dict).
- `python3 tools/check_links.py` — exits non-zero if any internal link, anchor, sitemap URL, JSON-LD block or required meta tag is broken. Run it before every commit.

## Facts used on the site (keep them true)

- Contact: mojtabamaniya2@gmail.com (mailto links, no form backend)
- Prices: website fixes from $50, technical SEO & Google setup from $80, automation from $150
- Process: free demo on the client's own menu/services → approve → 50% → delivery → 50%; payment in USDT
- Portfolio: https://github.com/depo1405/telegram-order-bot (EN/FA order & booking bot, 72 tests, CI)
- No testimonials, client counts or invented stats. Developer's country is not mentioned.

## Deploy

Repo `depo1405/depo1405.github.io`, branch `main`, Pages source "Deploy from a branch → main / (root)". `.nojekyll` makes Pages serve files as-is (including `_template.html`, which carries `noindex`).
After the first deploy, submit `https://depo1405.github.io/sitemap.xml` in Google Search Console and Bing Webmaster Tools.

## Google Search Console
Verified via google8068acb3ade2c76c.html (keep this file) and a meta tag in index.html (build_home.py writes the tag via GSC_META; keep both).
