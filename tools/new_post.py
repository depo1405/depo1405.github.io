#!/usr/bin/env python3
"""Add a blog post from a Markdown file, then rebuild the blog index, RSS feed and sitemap.

Usage (run from the site/ folder or anywhere):
    python3 tools/new_post.py path/to/post.md     # add or update one post
    python3 tools/new_post.py --rebuild           # re-render every post in content/posts/

The Markdown file starts with front matter:
    ---
    title: My post title
    description: One or two sentences, ideally 120-160 characters.
    slug: my-post-title            # optional, made from the title if missing
    date: 2026-12-06               # optional, today if missing
    updated: 2026-12-10            # optional
    lang: en                       # en | fa | ar | tr (default en)
    keywords: comma, separated, keywords
    ---
    Body in Markdown: ## headings, paragraphs, - lists, 1. lists, > quotes,
    ```code fences```, `inline code`, **bold**, *italic*, [links](https://...), | tables |.

The source is copied to content/posts/YYYY-MM-DD-slug.md, the page is written to
blog/<slug>/index.html from blog/_template.html. Standard library only.
"""
import datetime as dt
import html
import json
import pathlib
import re
import shutil
import sys
import urllib.parse

ROOT = pathlib.Path(__file__).resolve().parent.parent
POSTS = ROOT / "content" / "posts"
BLOG = ROOT / "blog"
TEMPLATE = BLOG / "_template.html"
BASE = "https://depo1405.github.io"
AUTHOR = "Mojtaba Maniya"
EMAIL = "mojtabamaniya2@gmail.com"
HOME_LANGS = {"en": "/", "fa": "/fa/", "ar": "/ar/", "tr": "/tr/"}
LOCALE = {"en": "en_US", "fa": "fa_IR", "ar": "ar_AE", "tr": "tr_TR"}
RTL = {"fa", "ar"}

UI = {
    "en": dict(skip="Skip to content", home="Home", blog="Blog", min="min read",
               nav=[("Services", "#services"), ("How it works", "#how"), ("Work", "#work"), ("Blog", "/blog/"), ("Contact", "#contact")],
               cta_h="Want this set up for your business?",
               cta_p="I build a free demo on your own menu or services. You pay 50% after you approve it and 50% on delivery, in USDT. Website fixes from $50, automations from $150.",
               cta_btn="Email me for a free demo", subject="Free demo request",
               footer="Freelance automation developer"),
    "fa": dict(skip="رفتن به محتوا", home="خانه", blog="وبلاگ", min="دقیقه مطالعه",
               nav=[("خدمات", "#services"), ("روند کار", "#how"), ("نمونه کار", "#work"), ("وبلاگ", "/blog/"), ("تماس", "#contact")],
               cta_h="می‌خواهید برای کسب‌وکار شما راه‌اندازی شود؟",
               cta_p="یک دموی رایگان روی منو یا خدمات خودتان می‌سازم. ۵۰٪ بعد از تأیید دمو و ۵۰٪ هنگام تحویل، با USDT. رفع مشکلات سایت از ۵۰ دلار و اتوماسیون از ۱۵۰ دلار.",
               cta_btn="درخواست دموی رایگان با ایمیل", subject="درخواست دموی رایگان",
               footer="توسعه‌دهنده فریلنس اتوماسیون"),
    "ar": dict(skip="انتقل إلى المحتوى", home="الرئيسية", blog="المدونة", min="دقائق قراءة",
               nav=[("الخدمات", "#services"), ("طريقة العمل", "#how"), ("الأعمال", "#work"), ("المدونة", "/blog/"), ("تواصل", "#contact")],
               cta_h="تريد تطبيق ذلك في نشاطك؟",
               cta_p="أبني عرضًا تجريبيًا مجانيًا على قائمتك أو خدماتك. تدفع 50٪ بعد الموافقة و50٪ عند التسليم بعملة USDT. إصلاح المواقع من 50 دولارًا والأتمتة من 150 دولارًا.",
               cta_btn="اطلب عرضًا مجانيًا بالبريد", subject="طلب عرض تجريبي مجاني",
               footer="مطوّر أتمتة مستقل"),
    "tr": dict(skip="İçeriğe geç", home="Ana sayfa", blog="Blog", min="dk okuma",
               nav=[("Hizmetler", "#services"), ("Nasıl çalışır", "#how"), ("Çalışmalar", "#work"), ("Blog", "/blog/"), ("İletişim", "#contact")],
               cta_h="İşletmeniz için kurulmasını ister misiniz?",
               cta_p="Kendi menünüz veya hizmetlerinizle ücretsiz bir demo hazırlarım. Onaydan sonra %50, teslimde %50, USDT ile. Web sitesi onarımı 50$'dan, otomasyon 150$'dan.",
               cta_btn="Ücretsiz demo için e-posta gönderin", subject="Ücretsiz demo talebi",
               footer="Serbest otomasyon geliştiricisi"),
}
LANG_NAME = {"en": "English", "fa": "فارسی", "ar": "العربية", "tr": "Türkçe"}

# ---------------------------------------------------------------- front matter

def parse(path):
    text = pathlib.Path(path).read_text(encoding="utf-8").lstrip("\ufeff")
    meta, body = {}, text
    if text.startswith("---"):
        _, fm, body = text.split("---", 2)
        for line in fm.strip().splitlines():
            if ":" in line and not line.strip().startswith("#"):
                k, v = line.split(":", 1)
                v = v.strip()
                if len(v) >= 2 and v[0] == v[-1] and v[0] in "\"'":
                    v = v[1:-1]
                meta[k.strip().lower()] = v
    for req in ("title", "description"):
        if not meta.get(req):
            sys.exit(f"error: '{req}' missing in front matter of {path}")
    meta.setdefault("lang", "en")
    if meta["lang"] not in UI:
        sys.exit(f"error: lang must be one of {', '.join(UI)}")
    meta.setdefault("date", dt.date.today().isoformat())
    dt.date.fromisoformat(meta["date"])  # validates
    meta.setdefault("updated", meta["date"])
    if not meta.get("slug"):
        meta["slug"] = slugify(meta["title"]) or "post-" + meta["date"]
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", meta["slug"]):
        sys.exit(f"error: slug '{meta['slug']}' must be lowercase latin letters, digits and hyphens")
    meta.setdefault("keywords", "")
    return meta, body.strip("\n")


def slugify(s):
    s = re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")
    return s[:70].rstrip("-")

# ---------------------------------------------------------------- markdown

def inline(s):
    codes = []
    def keep(m):
        codes.append("<code>" + html.escape(m.group(1)) + "</code>")
        return f"\x00{len(codes)-1}\x00"
    s = re.sub(r"`([^`]+)`", keep, s)
    s = html.escape(s, quote=False)
    def link(m):
        text, url = m.group(1), m.group(2).replace('"', "%22")
        ext = url.startswith("http") and not url.startswith(BASE)
        return f'<a href="{url}"' + (' rel="noopener"' if ext else "") + f">{text}</a>"
    s = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", link, s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"(?<![*\w])\*(?!\s)(.+?)(?<!\s)\*(?![*\w])", r"<em>\1</em>", s)
    s = re.sub(r"\x00(\d+)\x00", lambda m: codes[int(m.group(1))], s)
    return s


def heading_id(text, used):
    base = re.sub(r"[^\w\u0600-\u06FF]+", "-", text.lower()).strip("-")[:60] or "section"
    hid, n = base, 2
    while hid in used:
        hid, n = f"{base}-{n}", n + 1
    used.add(hid)
    return hid


def markdown(md):
    lines = md.split("\n")
    out, i, used = [], 0, set()
    para = []

    def flush():
        if para:
            out.append("<p>" + inline(" ".join(x.strip() for x in para)) + "</p>")
            para.clear()

    while i < len(lines):
        line = lines[i]
        st = line.strip()
        if st.startswith("```"):
            flush()
            lang = st[3:].strip()
            buf = []
            i += 1
            while i < len(lines) and not lines[i].strip().startswith("```"):
                buf.append(lines[i])
                i += 1
            cls = f' class="language-{html.escape(lang)}"' if lang else ""
            out.append(f"<pre><code{cls}>" + html.escape("\n".join(buf)) + "</code></pre>")
            i += 1
            continue
        if not st:
            flush(); i += 1; continue
        m = re.match(r"(#{1,4})\s+(.*)", st)
        if m:
            flush()
            lvl = max(2, len(m.group(1)))  # the page's only h1 is the title
            txt = m.group(2).strip()
            out.append(f'<h{lvl} id="{heading_id(txt, used)}">{inline(txt)}</h{lvl}>')
            i += 1; continue
        if st.startswith(">"):
            flush()
            buf = []
            while i < len(lines) and lines[i].strip().startswith(">"):
                buf.append(lines[i].strip()[1:].strip())
                i += 1
            out.append("<blockquote><p>" + inline(" ".join(buf)) + "</p></blockquote>")
            continue
        if st.startswith("|") and i + 1 < len(lines) and re.match(r"^\|?\s*:?-{2,}", lines[i + 1].strip()):
            flush()
            cells = lambda r: [c.strip() for c in r.strip().strip("|").split("|")]
            head = cells(st)
            i += 2
            rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                rows.append(cells(lines[i])); i += 1
            t = "<table><thead><tr>" + "".join(f"<th>{inline(c)}</th>" for c in head) + "</tr></thead><tbody>"
            t += "".join("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>" for r in rows)
            out.append(t + "</tbody></table>")
            continue
        lm = re.match(r"([-*]|\d+\.)\s+(.*)", st)
        if lm:
            flush()
            ordered = lm.group(1)[0].isdigit()
            tag = "ol" if ordered else "ul"
            items = []
            while i < len(lines):
                s2 = lines[i].strip()
                m2 = re.match(r"([-*]|\d+\.)\s+(.*)", s2)
                if m2 and (m2.group(1)[0].isdigit()) == ordered:
                    items.append(m2.group(2)); i += 1
                elif s2 and lines[i].startswith(("  ", "\t")) and items:
                    items[-1] += " " + s2; i += 1
                else:
                    break
            def li(x):
                x = re.sub(r"^\[ \]\s*", "☐ ", x)
                x = re.sub(r"^\[[xX]\]\s*", "☑ ", x)
                return f"<li>{inline(x)}</li>"
            out.append(f"<{tag}>" + "".join(li(x) for x in items) + f"</{tag}>")
            continue
        para.append(line)
        i += 1
    flush()
    return "\n".join(out)

# ---------------------------------------------------------------- rendering

def human_date(d, lang):
    d = dt.date.fromisoformat(d)
    if lang == "en":
        return d.strftime("%-d %B %Y")
    return d.isoformat()


def reading(body, lang):
    words = len(re.findall(r"\w+", re.sub(r"```.*?```", "", body, flags=re.S)))
    mins = max(1, round(words / 220))
    return f"{mins} {UI[lang]['min']}"


def mailto(lang):
    q = urllib.parse.urlencode({"subject": UI[lang]["subject"]}, quote_via=urllib.parse.quote)
    return f"mailto:{EMAIL}?{q}"


def render(meta, body):
    lang = meta["lang"]
    ui = UI[lang]
    home = HOME_LANGS[lang]
    url = f"{BASE}/blog/{meta['slug']}/"
    content = markdown(body)
    ld = {
        "@context": "https://schema.org",
        "@type": "BlogPosting",
        "headline": meta["title"][:110],
        "description": meta["description"],
        "inLanguage": lang,
        "datePublished": meta["date"],
        "dateModified": meta["updated"],
        "mainEntityOfPage": {"@type": "WebPage", "@id": url},
        "url": url,
        "image": BASE + "/assets/og.png",
        "keywords": meta["keywords"],
        "wordCount": len(re.findall(r"\w+", body)),
        "author": {"@type": "Person", "name": AUTHOR, "url": BASE + "/"},
        "publisher": {"@type": "Person", "name": AUTHOR, "url": BASE + "/"},
        "isPartOf": {"@type": "Blog", "@id": BASE + "/blog/#blog"},
    }
    nav = "".join(
        f'<a href="{href if href.startswith("/") else home + href}">{html.escape(t)}</a>' for t, href in ui["nav"]
    )
    tpl = TEMPLATE.read_text(encoding="utf-8")
    tpl = re.sub(r"[ \t]*<meta name=\"robots\" content=\"noindex\"><!--TEMPLATE-ONLY[^>]*-->\n", "", tpl)
    a = lambda s: html.escape(s, quote=True)
    values = {
        "lang": lang, "dir": "rtl" if lang in RTL else "ltr",
        "title": a(meta["title"]), "description": a(meta["description"]), "keywords": a(meta["keywords"]),
        "canonical": url, "og_locale": LOCALE[lang], "date": meta["date"], "updated": meta["updated"],
        "date_human": human_date(meta["date"], lang), "reading": reading(body, lang),
        "jsonld": json.dumps(ld, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/"),
        "skip": ui["skip"], "home": home, "nav": nav, "crumb_home": ui["home"], "crumb_blog": ui["blog"],
        "content": content, "cta_h": ui["cta_h"], "cta_p": ui["cta_p"], "cta_btn": ui["cta_btn"],
        "cta_href": a(mailto(lang)), "footer": ui["footer"],
    }
    page = re.sub(r"\{\{(\w+)\}\}", lambda m: values[m.group(1)], tpl)
    out = BLOG / meta["slug"] / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(page, encoding="utf-8")
    return out


def all_posts():
    posts = []
    for p in sorted(POSTS.glob("*.md")):
        meta, body = parse(p)
        posts.append((meta, body, p))
    posts.sort(key=lambda x: (x[0]["date"], x[0]["slug"]), reverse=True)
    slugs = [m["slug"] for m, _, _ in posts]
    dupes = {s for s in slugs if slugs.count(s) > 1}
    if dupes:
        sys.exit(f"error: duplicate slugs in content/posts: {', '.join(sorted(dupes))}")
    return posts


def build_index(posts):
    ui = UI["en"]
    items = []
    for m, body, _ in posts:
        lang = m["lang"]
        d = ' dir="rtl"' if lang in RTL else ""
        items.append(
            f'<li class="card" lang="{lang}"{d}><p class="meta"><time datetime="{m["date"]}">{human_date(m["date"], lang)}</time> · {LANG_NAME[lang]} · {reading(body, lang)}</p>'
            f'<h2><a href="/blog/{m["slug"]}/">{html.escape(m["title"])}</a></h2>'
            f'<p>{html.escape(m["description"])}</p></li>'
        )
    ld = {
        "@context": "https://schema.org", "@type": "Blog", "@id": BASE + "/blog/#blog",
        "name": "Mojtaba Maniya — Automation notes for small businesses", "url": BASE + "/blog/",
        "author": {"@type": "Person", "name": AUTHOR, "url": BASE + "/"},
        "blogPost": [{"@type": "BlogPosting", "headline": m["title"][:110], "url": f"{BASE}/blog/{m['slug']}/",
                      "datePublished": m["date"], "inLanguage": m["lang"]} for m, _, _ in posts],
    }
    title = "Blog: Ordering Bots, Booking Reminders & Website Fixes for Small Businesses"
    desc = "Practical guides for restaurants, bakeries and salons: WhatsApp and Telegram ordering, booking reminders, Google Sheets automations and quick website fixes."
    nav = "".join(f'<a href="{h if h.startswith("/") else "/" + h}"' + (' aria-current="page"' if h == "/blog/" else "") + f'>{t}</a>' for t, h in ui["nav"])
    page = f"""<!doctype html>
<html lang="en" dir="ltr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)} | Mojtaba Maniya</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{BASE}/blog/">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Mojtaba Maniya">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{BASE}/blog/">
<meta property="og:image" content="{BASE}/assets/og.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0b7a6b">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="/assets/style.css">
<link rel="alternate" type="application/rss+xml" title="Blog" href="/blog/feed.xml">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False, separators=(",", ":"))}</script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-header"><div class="wrap">
<a class="logo" href="/">Mojtaba <span>Maniya</span></a>
<nav class="nav" aria-label="Main">{nav}</nav>
</div></header>
<main id="main" class="article">
<p class="crumbs"><a href="/">Home</a> / Blog</p>
<h1>Blog</h1>
<p class="lead">Practical, no-fluff guides for restaurants, bakeries, salons and small shops: taking orders in chat apps, cutting no-shows, and fixing the website problems that quietly lose customers.</p>
<ul class="post-list">
{chr(10).join(items)}
</ul>
</main>
<footer class="site-footer"><div class="wrap">
<span>© Mojtaba Maniya · Freelance automation developer</span>
<span><a href="/blog/feed.xml">RSS</a> · <a href="https://github.com/depo1405" rel="noopener">GitHub</a> · <a href="mailto:{EMAIL}">{EMAIL}</a></span>
</div></footer>
</body>
</html>
"""
    (BLOG / "index.html").write_text(page, encoding="utf-8")


def rfc822(d):
    return dt.datetime.combine(dt.date.fromisoformat(d), dt.time(8, 0), dt.timezone.utc).strftime("%a, %d %b %Y %H:%M:%S +0000")


def build_feed(posts):
    x = lambda s: html.escape(s, quote=False)
    items = "".join(
        f"<item><title>{x(m['title'])}</title><link>{BASE}/blog/{m['slug']}/</link><guid>{BASE}/blog/{m['slug']}/</guid>"
        f"<pubDate>{rfc822(m['date'])}</pubDate><description>{x(m['description'])}</description></item>\n"
        for m, _, _ in posts[:30]
    )
    feed = f"""<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0"><channel>
<title>Mojtaba Maniya — Blog</title><link>{BASE}/blog/</link>
<description>Ordering bots, booking reminders and website fixes for small businesses.</description>
<language>en</language>
{items}</channel></rss>
"""
    (BLOG / "feed.xml").write_text(feed, encoding="utf-8")


def build_sitemap(posts):
    today = dt.date.today().isoformat()
    latest = posts[0][0]["updated"] if posts else today
    alts = "".join(f'<xhtml:link rel="alternate" hreflang="{l}" href="{BASE}{p}"/>' for l, p in HOME_LANGS.items())
    alts += f'<xhtml:link rel="alternate" hreflang="x-default" href="{BASE}/"/>'
    urls = [f"<url><loc>{BASE}{p}</loc><lastmod>{latest}</lastmod>{alts}</url>" for p in HOME_LANGS.values()]
    urls.append(f"<url><loc>{BASE}/blog/</loc><lastmod>{latest}</lastmod></url>")
    urls += [f"<url><loc>{BASE}/blog/{m['slug']}/</loc><lastmod>{m['updated']}</lastmod></url>" for m, _, _ in posts]
    xml = ('<?xml version="1.0" encoding="UTF-8"?>\n'
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
           + "\n".join(urls) + "\n</urlset>\n")
    (ROOT / "sitemap.xml").write_text(xml, encoding="utf-8")


def main(argv):
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__); return
    POSTS.mkdir(parents=True, exist_ok=True)
    if argv[0] != "--rebuild":
        src = pathlib.Path(argv[0]).resolve()
        meta, body = parse(src)
        dest = POSTS / f"{meta['date']}-{meta['slug']}.md"
        for old in POSTS.glob(f"*-{meta['slug']}.md"):
            if old.resolve() != dest.resolve() and old.resolve() != src:
                old.unlink()  # same slug, new date: replace
        if src != dest.resolve():
            shutil.copyfile(src, dest)
        for w, ok in (("title", 30 <= len(meta["title"]) <= 70), ("description", 70 <= len(meta["description"]) <= 170)):
            if not ok:
                print(f"warning: {w} length {len(meta[w])} is outside the usual SEO range")
    posts = all_posts()
    for m, body, _ in posts:
        out = render(m, body)
        print("wrote", out.relative_to(ROOT))
    build_index(posts)
    build_feed(posts)
    build_sitemap(posts)
    print(f"updated blog/index.html, blog/feed.xml, sitemap.xml ({len(posts)} posts)")


if __name__ == "__main__":
    main(sys.argv[1:])
