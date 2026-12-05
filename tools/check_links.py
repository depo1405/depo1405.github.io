#!/usr/bin/env python3
"""Check every internal link, asset and #anchor in the built site, plus basic HTML sanity.

Usage:  python3 tools/check_links.py        (exit code 1 if anything is broken)
External links (http/https to other hosts, mailto:, tel:) are listed but not fetched.
"""
import re
import html.parser
import json
import pathlib
import sys
import urllib.parse
import xml.etree.ElementTree as ET

ROOT = pathlib.Path(__file__).resolve().parent.parent
BASE = "https://depo1405.github.io"
VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr",
        "path", "rect", "circle", "stop", "use", "line", "polyline", "polygon", "ellipse"}
SKIP_FILES = {"blog/_template.html"}


class Page(html.parser.HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.links, self.ids, self.stack, self.errors = [], set(), [], []
        self.counts = {}
        self.jsonld, self._in_ld, self._buf = [], False, []
        self.meta = {}

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        key = "svg-title" if tag == "title" and "svg" in self.stack else tag
        self.counts[key] = self.counts.get(key, 0) + 1
        if "id" in a:
            if a["id"] in self.ids:
                self.errors.append(f"duplicate id '{a['id']}'")
            self.ids.add(a["id"])
        for k in ("href", "src"):
            if a.get(k):
                self.links.append(a[k])
        if tag == "meta" and (a.get("name") or a.get("property")):
            self.meta[a.get("name") or a.get("property")] = a.get("content", "")
        if tag == "link" and a.get("rel") == "canonical":
            self.meta["canonical"] = a.get("href")
        if tag == "script" and a.get("type") == "application/ld+json":
            self._in_ld, self._buf = True, []
        if tag not in VOID:
            self.stack.append(tag)

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if tag not in VOID and self.stack and self.stack[-1] == tag:
            self.stack.pop()

    def handle_endtag(self, tag):
        if tag == "script" and self._in_ld:
            self._in_ld = False
            try:
                self.jsonld.append(json.loads("".join(self._buf)))
            except Exception as e:
                self.errors.append(f"invalid JSON-LD: {e}")
        if tag in VOID:
            return
        if tag in self.stack:
            while self.stack and self.stack[-1] != tag:
                self.errors.append(f"unclosed <{self.stack.pop()}> before </{tag}>")
            self.stack.pop()
        else:
            self.errors.append(f"stray </{tag}>")

    def handle_data(self, data):
        if self._in_ld:
            self._buf.append(data)


def target_file(path):
    p = ROOT / path.lstrip("/")
    if path.endswith("/") or p.is_dir():
        p = p / "index.html"
    return p


def main():
    pages, bad, external, warn = {}, [], set(), []
    for f in sorted(ROOT.rglob("*.html")):
        rel = f.relative_to(ROOT).as_posix()
        if rel in SKIP_FILES or rel.startswith(".git/") or re.fullmatch(r"google[0-9a-f]+\.html", rel):  # GSC verification file, must stay as issued
            continue
        p = Page()
        p.feed(f.read_text(encoding="utf-8"))
        p.close()
        pages[f] = p
        for e in p.errors:
            bad.append(f"{rel}: {e}")
        if p.stack:
            bad.append(f"{rel}: unclosed tags at end: {p.stack}")
        if rel != "404.html":
            if p.counts.get("h1", 0) != 1:
                bad.append(f"{rel}: expected exactly one <h1>, found {p.counts.get('h1', 0)}")
            for k in ("description", "canonical", "og:title", "og:description", "og:url"):
                if not p.meta.get(k):
                    bad.append(f"{rel}: missing {k}")
            if not p.jsonld:
                bad.append(f"{rel}: no JSON-LD")
            if p.counts.get("title", 0) != 1:
                bad.append(f"{rel}: expected one <title>")
    titles = {}
    for f, p in pages.items():
        rel = f.relative_to(ROOT).as_posix()
        d = p.meta.get("description")
        if d:
            titles.setdefault(d, []).append(rel)
        for link in p.links:
            u = urllib.parse.urlsplit(link)
            if u.scheme in ("mailto", "tel"):
                external.add(link.split("?")[0]); continue
            if u.scheme in ("http", "https"):
                if link.startswith(BASE):
                    u = urllib.parse.urlsplit(link[len(BASE):] or "/")
                else:
                    external.add(link); continue
            if u.path:
                path = u.path if u.path.startswith("/") else (f.parent.relative_to(ROOT) / u.path).as_posix()
                path = "/" + path.lstrip("/")
                tf = target_file(urllib.parse.unquote(path))
            else:
                tf = f
            if not tf.exists():
                bad.append(f"{rel}: broken link {link}"); continue
            if u.fragment and tf.suffix == ".html":
                tp = pages.get(tf)
                if tp is None or u.fragment not in tp.ids:
                    bad.append(f"{rel}: missing anchor #{u.fragment} in {tf.relative_to(ROOT)}")
    for d, files in titles.items():
        if len(files) > 1:
            bad.append(f"duplicate meta description in {files}")
    # sitemap
    sm = ET.parse(ROOT / "sitemap.xml")
    ns = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9"}
    locs = [l.text for l in sm.getroot().findall("s:url/s:loc", ns)]
    for loc in locs:
        if not target_file(loc[len(BASE):] or "/").exists():
            bad.append(f"sitemap: {loc} has no file")
    for f in pages:
        rel = f.relative_to(ROOT).as_posix()
        if rel == "404.html":
            continue
        url = BASE + "/" + rel.replace("index.html", "")
        if url not in locs:
            warn.append(f"not in sitemap: {url}")
    ET.parse(ROOT / "blog" / "feed.xml")
    print(f"checked {len(pages)} pages, {len(locs)} sitemap URLs")
    print("external links (not fetched):")
    for x in sorted(external):
        print("  ", x)
    for w in warn:
        print("WARN", w)
    for b in bad:
        print("FAIL", b)
    print("OK" if not bad else f"{len(bad)} problem(s)")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
