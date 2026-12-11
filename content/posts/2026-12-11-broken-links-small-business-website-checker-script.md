---
title: "Broken Links on a Small Business Website: Find Them With a Free Script and Get a Telegram Alert"
description: A dead "Book now" or menu link quietly costs you orders. Check your whole site with a 40-line Python script, fix each 404 the right way, and get weekly Telegram alerts.
slug: broken-links-small-business-website-checker-script
date: 2026-12-11
lang: en
keywords: broken links small business website, find 404 errors free, dead link checker script python, fix broken menu link, website link check telegram alert
---
A broken link on a small business site is rarely dramatic. Nobody calls to say "your Book Now button leads to a 404." The customer just goes back to Google and clicks the next result. Menus get renamed, an Instagram handle changes, a PDF price list is deleted, and the links pointing to them stay behind for months.

This guide gives you a simple routine: find every broken link on your site, decide what to do with each, and set up a weekly check that messages you on Telegram only when something breaks.

## Step 1: Know which links matter most

Not every dead link is equal. Fix these first, in this order:

1. **Buttons that take money or bookings:** Book now, Order, Call, WhatsApp, Get a quote.
2. **Main menu and footer links** that appear on every page.
3. **Links to your own menu, price list or PDF files.**
4. **Social media links** (a renamed account is a common cause).
5. Old blog posts linking to other sites: lowest priority.

Before running any tool, spend ten minutes clicking the first three groups on your phone. Many small sites break only on mobile, and a manual pass catches things a crawler cannot, such as a WhatsApp button that opens but pre-fills the wrong number.

## Step 2: Check the whole site with a short script

Free online checkers work for a one-off look. If you want something you can run again next week and automate, this Python script needs no extra packages. It starts at your home page, follows links that stay on your own domain, and tests every link it finds, including external ones.

```python
import sys, urllib.request, urllib.error, urllib.parse
from html.parser import HTMLParser

START = sys.argv[1].rstrip("/") + "/"
HOST = urllib.parse.urlparse(START).netloc
HEADERS = {"User-Agent": "Mozilla/5.0 (link-check)"}

class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.found = []
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        for key in ("href", "src"):
            if tag in ("a", "img", "link", "script") and a.get(key):
                self.found.append(a[key])

def fetch(url, method="GET"):
    req = urllib.request.Request(url, headers=HEADERS, method=method)
    try:
        with urllib.request.urlopen(req, timeout=15) as r:
            return r.status, r.read() if method == "GET" else b""
    except urllib.error.HTTPError as e:
        return e.code, b""
    except Exception as e:
        return str(type(e).__name__), b""

seen, queue, broken = set(), [START], []
status_cache = {}
while queue and len(seen) < 200:
    page = queue.pop(0)
    if page in seen:
        continue
    seen.add(page)
    code, body = fetch(page)
    if code != 200:
        broken.append((code, page, "(start)"))
        continue
    p = Links()
    p.feed(body.decode("utf-8", "ignore"))
    for raw in p.found:
        url = urllib.parse.urljoin(page, raw).split("#")[0]
        if not url.startswith("http"):
            continue  # mailto:, tel:, javascript:
        if url not in status_cache:
            c, _ = fetch(url, "GET")
            status_cache[url] = c
        if status_cache[url] != 200:
            broken.append((status_cache[url], url, page))
        if urllib.parse.urlparse(url).netloc == HOST and url not in seen:
            if url.endswith("/") or url.endswith(".html"):
                queue.append(url)

for code, url, src in broken:
    print(code, url, "<- found on", src)
print(f"Checked {len(seen)} pages, {len(status_cache)} links, {len(broken)} problems")
sys.exit(1 if broken else 0)
```

Run it with `python3 linkcheck.py https://your-site.com`. The output lists the status code, the broken address, and the page where you found it. That last part matters: you cannot fix a broken link without knowing where it lives.

Some notes on reading the results:

- **404** means the page is gone. **403** or **429** from big sites such as Instagram or Facebook often means the site is blocking scripts, not that your link is dead; open those in a browser before changing anything.
- A **timeout** can be a slow site rather than a dead one. Run the script again before acting.
- The script only follows links in plain HTML. If your site builds its menu with JavaScript, the crawler will not see those links, so keep the manual check from Step 1.

## Step 3: Fix each broken link the right way

For every problem, ask: does a page with the same purpose exist now?

| Situation | What to do |
| --- | --- |
| The page moved | Update the link to the new address. |
| The page was deleted, but a similar one exists | Point the link to the closest equivalent, not the home page. |
| An old address still gets visitors from Google or social posts | Add a redirect from the old address to the new one (a 301 redirect). |
| An external site is gone | Remove the link and keep the sentence. |
| A social account was renamed | Update every link to the new handle, including the footer. |

On a platform such as WordPress, Wix or Squarespace, redirects are usually in a settings page or plugin. On GitHub Pages or other static hosting without server rules, you can keep a tiny page at the old address with a refresh to the new one, though it is better to avoid changing addresses in the first place.

One more quick check: visit a made-up address like `your-site.com/this-page-does-not-exist`. You should see a friendly page that says "not found" with a link back to the home page or the booking button. A blank error page loses visitors that a helpful one would keep.

## Step 4: Get a Telegram message only when something breaks

Running the script by hand is fine once. To make it automatic, add a small wrapper that sends the result to Telegram if the exit code is not zero. Create a bot with BotFather, press Start on it, and find your chat id (the same steps as in the [SSL expiry alert guide](/blog/ssl-expired-warning-small-business-telegram-alert/)).

```bash
#!/bin/bash
# weekly-linkcheck.sh
SITE="https://your-site.com"
TOKEN="123456:YOUR_BOT_TOKEN"
CHAT_ID="YOUR_CHAT_ID"

OUT=$(python3 linkcheck.py "$SITE" 2>&1)
if [ $? -ne 0 ]; then
  curl -s "https://api.telegram.org/bot$TOKEN/sendMessage" \
    --data-urlencode "chat_id=$CHAT_ID" \
    --data-urlencode "text=Broken links on $SITE:
$(echo "$OUT" | head -15)" > /dev/null
fi
```

Schedule it once a week with cron: `0 8 * * 1 /home/you/weekly-linkcheck.sh` runs every Monday at 08:00. If you do not have an always-on computer, a free scheduler such as GitHub Actions can run the same script on a timer; keep the token in the repository's secrets, never in the file.

The output of the script can be long on a bad week, so the wrapper sends only the first fifteen lines. Fix those, and the next run shows the rest.

## Step 5: Use Search Console as a second opinion

A crawler sees the links on your pages today. Google Search Console shows addresses Google itself tried to open. After verifying your site, open the Pages report and look under "Not indexed" for "Not found (404)". Treat the list with judgement: an address you never created can be ignored, but a real page that people used to visit deserves a redirect.

## A realistic maintenance routine

- After any site edit, rename or redesign: run the script once.
- Every week: let the Telegram check run, and fix only what it reports.
- Every quarter: click the booking and contact buttons on your phone yourself.

If your site is a one-page restaurant menu with a single WhatsApp button, this is overkill: just test the button. The script earns its place once you have a dozen or more pages, a blog, or several PDFs. For deeper reasons sites lose bookings besides dead links, the [salon website booking checklist](/blog/salon-website-losing-bookings-checklist/) covers slow pages and missing contact buttons, and the [WhatsApp click-to-chat guide](/blog/whatsapp-click-to-chat-link-small-business/) shows how to build a booking button that cannot break. The open-source [telegram-order-bot](https://github.com/depo1405/telegram-order-bot) shows what an automated ordering flow looks like once your site is healthy.

If you would rather have someone run the check, fix the links and set up the weekly alert for you, that is a small job I do regularly.
