---
title: "Live Menu Page From a Google Sheet for Cafes and Bakeries"
description: Build a free mobile menu page that reads a Google Sheet. Change a price or mark a dish sold out in seconds. Copy-paste code and QR tips included.
slug: live-menu-google-sheet-restaurant-bakery
date: 2026-12-14
lang: en
keywords: google sheet menu website, live restaurant menu from google sheets, free online menu for small restaurant, bakery menu page, sold out dishes menu, qr code menu google sheets
---
Printed menus and PDF menus go out of date the day a price changes. Many small restaurants, cafes and bakeries end up with three versions: the one on the wall, the one in an Instagram highlight, and the PDF someone shared on WhatsApp last spring. This guide gives you one menu page that reads from a Google Sheet, so you edit one cell and every customer sees the new price or the "sold out" tag on their phone.

You need a Google account and a place to host one HTML file for free (GitHub Pages, Netlify, or your existing website). No paid tool is required.

## Step 1: Set up the sheet

Create a sheet with these headers in row 1:

| A: category | B: name | C: price | D: description | E: available |

Fill a few rows, for example `Cakes | Pistachio cake | 6.50 | Fresh daily | yes`. In column E type `yes` or `no`. When a dish runs out, change it to `no` and the page greys it out. Keep one tab only for the menu, and do not put private notes (supplier prices, phone numbers of customers) in it, because the next step makes it public.

## Step 2: Publish the tab as CSV

According to [Google's help page on publishing files](https://support.google.com/docs/answer/183965?hl=en), you open the file, choose File, then Share, then Publish to web, and pick what to publish. In the dialog choose your menu tab and the format "Comma-separated values (.csv)", then click Publish and copy the link.

Two details from that page matter for a menu:

- Keep "Automatically republish when changes are made" checked, otherwise your edits will never reach the link.
- Updates may take a few minutes to appear. So a sold-out change is not instant; plan for a short delay.

If you ever want to take the menu offline, the same page explains how to stop publishing.

## Step 3: The menu page

Save this as `index.html`. Replace `CSV_URL` with the link you copied. It reads the CSV, groups dishes by category, and shows unavailable dishes in grey with a "Sold out" label.

```html
<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Our Menu</title>
<style>
  body { font-family: system-ui, sans-serif; max-width: 640px; margin: 0 auto; padding: 16px; }
  h2 { border-bottom: 2px solid #ddd; padding-bottom: 4px; margin-top: 28px; }
  .item { display: flex; justify-content: space-between; gap: 12px; padding: 8px 0; }
  .item small { color: #666; display: block; }
  .off { opacity: .45; }
  .off .name::after { content: " (Sold out)"; font-size: .85em; }
</style>
</head>
<body>
<h1>Our Menu</h1>
<div id="menu">Loading...</div>
<script>
const CSV_URL = 'PASTE_YOUR_PUBLISHED_CSV_LINK_HERE';
const CURRENCY = '$'; // change to your currency symbol

// Small CSV parser that handles quoted commas
function parseCSV(text) {
  const rows = []; let row = [], cell = '', q = false;
  for (let i = 0; i < text.length; i++) {
    const c = text[i];
    if (q) {
      if (c === '"' && text[i + 1] === '"') { cell += '"'; i++; }
      else if (c === '"') q = false;
      else cell += c;
    } else if (c === '"') q = true;
    else if (c === ',') { row.push(cell); cell = ''; }
    else if (c === '\n') { row.push(cell); rows.push(row); row = []; cell = ''; }
    else if (c !== '\r') cell += c;
  }
  if (cell || row.length) { row.push(cell); rows.push(row); }
  return rows;
}

function esc(s) {
  return String(s).replace(/[&<>"]/g, ch => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[ch]));
}

fetch(CSV_URL)
  .then(r => r.text())
  .then(t => {
    const rows = parseCSV(t).slice(1).filter(r => r[1]);
    const groups = {};
    rows.forEach(r => {
      const cat = r[0] || 'Menu';
      (groups[cat] = groups[cat] || []).push(r);
    });
    let html = '';
    for (const cat in groups) {
      html += '<h2>' + esc(cat) + '</h2>';
      groups[cat].forEach(r => {
        const off = (r[4] || '').trim().toLowerCase() === 'no';
        html += '<div class="item' + (off ? ' off' : '') + '"><div><span class="name">' +
          esc(r[1]) + '</span><small>' + esc(r[3] || '') + '</small></div><div>' +
          CURRENCY + esc(r[2] || '') + '</div></div>';
      });
    }
    document.getElementById('menu').innerHTML = html || 'Menu coming soon.';
  })
  .catch(() => {
    document.getElementById('menu').textContent = 'Menu could not be loaded. Please ask our staff.';
  });
</script>
</body>
</html>
```

The `esc` function matters: anything typed into a public sheet is shown on your page, so it should never be inserted as raw HTML.

## Step 4: Host it and make a QR code

Any static host works. With GitHub Pages: create a repository, upload `index.html`, and enable Pages in the repository settings. You then get a public address. Print that address as a QR code (any free QR generator can do it) and put it on tables, the counter, and your Google Maps and Instagram profile links. When prices change, you never reprint the QR code.

## Step 5: Add an order button

A menu people can read is good; a menu that lets them order in one tap is better. Add a link under the menu that opens a WhatsApp chat with a pre-filled message. We explain the exact link format in [WhatsApp click-to-chat links](/blog/whatsapp-click-to-chat-link-small-business/). If orders already arrive in a sheet, the [daily orders summary](/blog/google-sheet-daily-orders-summary-telegram/) pairs well with this setup.

## Common problems

**The page says "Menu could not be loaded".** Open the CSV link in a private browser window. If it asks you to log in, the tab is not published. Publish it again.

**Prices show as 6.5 instead of 6.50.** The CSV carries the displayed value in most cases, but if you see this, format the price column as text or add `Number(r[2]).toFixed(2)` in the code.

**Changes do not appear.** Wait a few minutes, then hard-refresh. Check that automatic republishing is on.

**Arabic, Persian or Turkish characters look broken.** Make sure the file has `<meta charset="utf-8">` as in the code above, and for right-to-left languages add `dir="rtl"` to the `<html>` tag.

**A customer sees a dish you removed.** Browsers cache. Marking the dish `no` is safer than deleting the row during a busy day.

## Limits worth knowing

This is a read-only menu, not an online shop. It does not take payments or track stock. Anyone with the link can see everything in the published tab, so keep it to menu data only. For a bigger setup (ordering through a Telegram bot, a booking form, confirmations) you can build on the same sheet; see our [Telegram ordering bot sample](https://github.com/depo1405/telegram-order-bot) for how orders can flow from chat into a spreadsheet.

If you would rather not do it yourself, we can set this up with your branding and your sheet, and connect it to ordering or booking alerts. Ask for the free demo below.
