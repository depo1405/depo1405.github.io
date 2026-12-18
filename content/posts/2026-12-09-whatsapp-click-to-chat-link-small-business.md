---
title: "WhatsApp Click-to-Chat Link for Small Businesses: Free Setup With Pre-Filled Messages"
description: Add a free WhatsApp click-to-chat button with a pre-filled message to your website, Instagram bio and Google profile. Copy-paste HTML, link builder and checklist.
slug: whatsapp-click-to-chat-link-small-business
date: 2026-12-09
lang: en
keywords: whatsapp click to chat link, wa.me link with message, whatsapp button for website, whatsapp booking link language school, whatsapp link generator small business
---
Many small businesses already take bookings on WhatsApp: a language school gets trial-class requests, a clinic gets appointment questions, a caterer gets quote requests. The problem is the first message. Customers write "hi" or "price?", and you spend five messages finding out what they actually want. A click-to-chat link with a pre-filled message fixes that, costs nothing, and takes about ten minutes to set up.

## What a click-to-chat link is

WhatsApp documents this feature in its [Help Center](https://faq.whatsapp.com/5913398998672934). The basic link is `https://wa.me/<number>`, where the number is in full international format, with no plus sign, zeros, brackets or dashes. To pre-fill the text box, add `?text=` followed by the URL-encoded message. WhatsApp's own example looks like `https://wa.me/1XXXXXXXXXX?text=I'm%20interested%20in%20your%20car%20for%20sale`.

When someone taps the link, a chat with your number opens with the message already typed. They only press send. The person does not need your number saved.

## Step 1: write a message that gives you what you need

A good pre-filled message asks the customer to complete the details, so your first reply is already useful. Examples:

- Language school: `Hello, I would like a trial class. Language: ___ Level: ___ Preferred days: ___`
- Clinic or salon: `Hello, I would like to book an appointment. Service: ___ Preferred day and time: ___`
- Bakery or caterer: `Hello, I would like a quote. Date needed: ___ Number of people: ___ Delivery or pickup: ___`

Keep it short and in the language your customers use. Do not put anything private in it.

## Step 2: build the link with a tiny script

Hand-encoding spaces is error-prone. This Python script builds the link for you. Save it as `walink.py`:

```python
from urllib.parse import quote
import re, sys

def wa_link(phone: str, message: str = "") -> str:
    digits = re.sub(r"\D", "", phone)      # keep digits only
    digits = digits.lstrip("0")            # international format has no leading zeros
    if not 8 <= len(digits) <= 15:
        raise ValueError("Phone number should include the country code, e.g. 9715XXXXXXXX")
    url = f"https://wa.me/{digits}"
    if message:
        url += "?text=" + quote(message, safe="")
    return url

if __name__ == "__main__":
    phone = sys.argv[1]
    msg = sys.argv[2] if len(sys.argv) > 2 else ""
    print(wa_link(phone, msg))
```

Run it like this:

```bash
python3 walink.py "+971 5X XXX XXXX" "Hello, I would like a trial class. Language: ___ Level: ___"
```

It prints a link you can paste anywhere. Always tap the finished link on your own phone before publishing it. If the wrong chat opens, the country code is usually missing.

## Step 3: add a button to your website

Paste this where visitors look for contact options, for example the header, the contact page and below your price list:

```html
<a class="wa-btn" href="https://wa.me/PHONE?text=ENCODED_MESSAGE"
   target="_blank" rel="noopener" aria-label="Chat on WhatsApp">
  Chat on WhatsApp
</a>

<style>
  .wa-btn { display:inline-block; padding:12px 20px; border-radius:8px;
            background:#25D366; color:#fff; font-weight:600; text-decoration:none; }
  .wa-btn:hover { opacity:.9; }
</style>
```

Replace `PHONE` and `ENCODED_MESSAGE` with the output of the script. WhatsApp also offers an official branded button and asks that it is used unmodified; if you prefer that one, follow the guidelines on the same Help Center page. A plain text button like the one above is fine for most small sites.

## Step 4: use one link per page

If a visitor is reading your "Kids English course" page, the pre-filled message should mention it. A few lines of JavaScript can add the page title automatically:

```html
<a id="wa" href="#" target="_blank" rel="noopener">Ask about this on WhatsApp</a>
<script>
  const phone = "9715XXXXXXXX"; // your number, international format, digits only
  const text = "Hello, I am interested in: " + document.title;
  document.getElementById("wa").href =
    "https://wa.me/" + phone + "?text=" + encodeURIComponent(text);
</script>
```

Now you know which page the enquiry came from without installing any tracking tool.

## Step 5: put the link everywhere customers are

- Instagram bio and link-in-bio page
- Google Business Profile (website and messaging fields, where available for your business)
- Email signature
- Printed flyers: turn the link into a QR code with any free generator
- Facebook page button

## Common mistakes

- **Plus sign or leading zero in the number.** Use `9715XXXXXXXX`, not `+00971 05X`.
- **Unencoded message.** Spaces and non-Latin letters must be encoded; the script and `encodeURIComponent` do this for you.
- **A personal number that you share with family.** Consider a separate WhatsApp Business number so work chats stay apart.
- **No reply routine.** Set a greeting and an away message in the WhatsApp Business app, and decide who answers during opening hours.
- **Dead link after a number change.** Add the link to your monthly website check so you notice quickly.

## When a link is not enough

A link starts the conversation, but you still reply by hand and copy details into a calendar or sheet yourself. If you get dozens of bookings a week, it is worth moving the repetitive part to a bot: for example a [Telegram ordering bot](/blog/telegram-ordering-bot-restaurant-cost/) that collects the order and a [Google Sheet with automatic reminders](/blog/google-sheets-appointment-reminders-telegram/) so nobody forgets an appointment. The [WhatsApp cake order guide](/blog/whatsapp-cake-orders-bakery/) shows how to structure orders that arrive in chat. For an Instagram bio page with several ready-made WhatsApp buttons, see the [Turkish bio link guide](/blog/instagram-bio-link-sayfasi-whatsapp-siparis/). The open-source [telegram-order-bot](https://github.com/depo1405/telegram-order-bot) is a working example.

If you would like the link, button and reply routine set up for your site, or want the booking flow automated, details are below.
