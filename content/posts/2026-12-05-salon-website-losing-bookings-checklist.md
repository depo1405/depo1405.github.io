---
title: "Is Your Salon Website Losing Bookings? 5 Broken Things to Check in 10 Minutes"
description: A 10-minute self-check for salon and spa websites: SSL 'Not secure' warnings, the Book button on mobile, broken links, tap-to-call and forms that never arrive.
slug: salon-website-losing-bookings-checklist
date: 2026-12-05
lang: en
keywords: salon website not getting bookings, salon website checklist, booking button not working, website not secure warning fix, broken links check small business
---
Online bookings dropped, but walk-ins and phone calls did not. Clients message you on Instagram asking "how do I book?" or "your link doesn't work". New clients, the ones most likely to find you through Google, have slowed down more than regulars.

Each of those is a sign that something on your website broke quietly. Websites rarely fail with a big error; they fail with a padlock warning, a button that opens the wrong page, or a contact form that sends to an old email address. Here are five checks you can do yourself in about ten minutes. You need a phone, a laptop and a cup of coffee.

## Before you start: test like a new client

Your own browser remembers your logins and cached pages, so it hides problems. For every check below:

- On the **phone**, switch off Wi-Fi and use mobile data.
- On the **laptop**, open a private/incognito window.
- Arrive the way clients do: search your salon's name on Google and tap the result, rather than typing the address.

## Check 1: The padlock (SSL) – 2 minutes

Type your address with **http://** (not https) in the private window, e.g. `http://yoursalon.com`. Three things should happen:

1. You are sent automatically to `https://yoursalon.com`.
2. The browser shows a padlock or a "secure" icon, not "Not secure".
3. There is no full-page warning such as "Your connection is not private".

If you see a warning, many clients will simply leave, and nobody pays a booking deposit on a page marked insecure.

If you are comfortable with a terminal, two commands tell you exactly what is happening:

```bash
# Does http redirect to https? Look for "301" and a Location: https://... line
curl -sI http://yoursalon.com | grep -iE "^HTTP|^location"

# When does the certificate expire?
echo | openssl s_client -servername yoursalon.com -connect yoursalon.com:443 2>/dev/null \
  | openssl x509 -noout -enddate
```

**Fix:** most hosts and site builders (Wix, Squarespace, WordPress hosts) include a free certificate. Turn on "SSL" or "Force HTTPS" in the hosting panel. If the certificate expired, renewal is usually set to automatic and failed, often because the domain's DNS moved. Check that `www.` and the bare domain both point to the same host.

## Check 2: The Book button on a phone – 2 minutes

Open the homepage on your phone and count to three without scrolling. Can you see a button that says **Book**, **Book now** or similar? A large hero photo that fills the whole first screen with no button is one of the most common reasons salon sites get visits but no bookings.

Now tap it, and go all the way through:

- Does it open your booking page (Fresha, Booksy, Vagaro, Square, Timely, your own system), or the booking platform's generic homepage?
- Does it open the right location and the right list of services?
- Can you reach a real time slot in three taps or fewer?
- Does it work after you accept the cookie banner? Cookie banners and "speed" plugins sometimes block booking widgets from loading, leaving a blank calendar.

**Fix:** put one clear button in the first screen of the homepage and in the header of every page. Use the direct booking link your booking system gives you for your business or for a specific service, not the platform's main page. If the widget is blank, exclude the booking page from your caching/speed plugin's script optimisation.

## Check 3: Broken links – 3 minutes

Old service pages, a deleted price list, a booking link from a platform you left last year: broken links are where visitors land on "404 Page not found" and give up.

The quickest free option is an online broken-link checker; paste your homepage address and read the list. If you prefer a command, `wget` can crawl your site and report anything that fails:

```bash
wget --spider -r -l 2 -nd -nv -o crawl.log https://yoursalon.com
grep -A20 "broken link" crawl.log   # wget lists them at the end
```

Or, with Python, check a list of the links that matter most (homepage, booking, prices, contact, Google Maps):

```python
import urllib.request

links = [
    "https://yoursalon.com/",
    "https://yoursalon.com/prices",
    "https://www.fresha.com/your-booking-link",
]
for url in links:
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        code = urllib.request.urlopen(req, timeout=15).status
    except Exception as e:
        code = getattr(e, "code", e)
    print(code, url)
```

Anything that is not `200` needs a look. Do not forget the **booking link on your Google Business Profile**: copy it from your profile and open it in a private window. If it points to an old system or your homepage, replace it with the direct booking page.

**Fix:** update or remove the link, and when you delete a page, redirect its address to the closest live page (most site builders have a "301 redirect" setting).

## Check 4: Phone and WhatsApp are one tap – 1 minute

On your phone, tap your phone number on the site. It should open the dialler with the number filled in. Then tap your WhatsApp button, if you have one; it should open a chat with your salon.

If the number is just text, or a picture of text, people have to copy it by hand, and many will not. The fix is two lines of HTML (or the "phone link" option in your site builder):

```html
<a href="tel:+971501234567">Call 050 123 4567</a>
<a href="https://wa.me/971501234567?text=Hi%2C%20I%27d%20like%20to%20book">WhatsApp us</a>
```

Use the international format with country code in both links. Pre-filling the WhatsApp message ("Hi, I'd like to book") means the client only has to press send.

## Check 5: Forms actually arrive – 2 minutes

This is the silent one. A contact or booking-request form can look perfect and send every message to an email address nobody reads, or straight to spam.

1. Fill in your own form with a recognisable name, like "Test Tuesday 10am".
2. Wait five minutes and check the inbox the salon really uses, including **Spam** and **Promotions**.
3. If it arrived, reply to it, and check the reply goes to the client's address, not back to the website.

If nothing arrives, open the form settings and confirm the notification email. Messages landing in spam usually mean the website sends email "from" your domain without permission. Ask your host to set up SPF/DKIM for the domain or switch the form to send via an SMTP plugin. Also consider sending each form entry to a Google Sheet as a backup, so a lead is never lost even if email fails.

## Bonus: speed

If you have two more minutes, run your homepage through Google's free **PageSpeed Insights** and look at the mobile score. Huge uncompressed photos are the usual culprit on salon sites; resizing them to the size they are shown at often fixes most of it.

## What to do with the results

Write down what failed. Most of these fixes take minutes once you know where the setting is: a forced-HTTPS toggle, a corrected link, a phone number turned into a `tel:` link. If you would rather not touch it, I fix exactly these problems (SSL warnings, broken links and buttons, forms that never arrive) starting at $50, and re-test everything on a phone afterwards.

For a whole-site check, use the [free broken link checker script](/blog/broken-links-small-business-website-checker-script/); if the lock icon is the problem, see [fixing an expired SSL certificate](/blog/ssl-expired-warning-small-business-telegram-alert/); and to stop missed appointments, try [Google Sheets reminders on Telegram](/blog/google-sheets-appointment-reminders-telegram/).
