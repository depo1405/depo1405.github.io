---
title: "Website Says 'Not Secure'? Fix Expired SSL and Get Telegram Alerts"
description: Customers see a scary warning when your SSL certificate expires. Fix it in minutes, then add a free script that warns you on Telegram 14 days before the next expiry.
slug: ssl-expired-warning-small-business-telegram-alert
date: 2026-12-08
lang: en
keywords: website not secure warning fix, ssl certificate expired small business, your connection is not private fix, ssl expiry alert telegram, certificate renewal check script
---
Imagine a customer taps your bakery's link from Instagram and sees a full-screen red warning: "Your connection is not private." Most of them will not tap "Advanced". They will close the tab and order from someone else. An expired SSL certificate is one of the cheapest problems to prevent and one of the most expensive to ignore, and it usually happens on a weekend when nobody is watching.

This guide shows how to confirm what is wrong, fix the common causes, and then set up a small free check that messages you on Telegram two weeks before any certificate runs out.

## Step 1: Find out what the warning really means

Open your site in a private window and click the warning for details. You will typically see one of these:

- **Certificate expired.** The certificate's end date has passed. Renewal did not happen.
- **Name mismatch.** The certificate was issued for `example.com` but visitors arrive at `www.example.com` (or the other way round).
- **Mixed content.** The padlock is missing or crossed out although the certificate is fine, because the page loads some images or scripts over `http://`.

You can read the exact dates from any computer with OpenSSL:

```bash
echo | openssl s_client -servername example.com -connect example.com:443 2>/dev/null \
  | openssl x509 -noout -dates -subject
```

The `notAfter=` line is the last day the certificate is valid. Test both `example.com` and `www.example.com`.

## Step 2: Fix the usual causes

**Hosting panel (cPanel, Plesk, Wix, Shopify, WordPress hosts).** Look for "SSL/TLS", "Security" or "Let's Encrypt" in the panel and click renew or re-issue. Many hosts renew automatically, and it fails when the domain's DNS points somewhere else, for example to an old server after you moved hosting.

**Certificates that renew themselves.** Let's Encrypt certificates are free and, according to the [Let's Encrypt FAQ](https://letsencrypt.org/docs/faq/), valid for 90 days, with renewal recommended every 60 days. That short lifetime is why automatic renewal matters: if the renewal job breaks silently, your site is fine for weeks and then suddenly is not.

**If you manage your own server** with Certbot, run a dry run to see whether renewal would work:

```bash
sudo certbot renew --dry-run
```

If it fails, the error usually names the reason: port 80 blocked by a firewall, a web server config that no longer serves the challenge folder, or a domain whose DNS changed.

**Name mismatch.** Re-issue the certificate with both names (the www and non-www versions), then add a redirect so visitors always land on one of them.

**Mixed content.** Search your site's HTML or theme for `http://` and change those addresses to `https://`. Browser developer tools (Console tab) list every blocked resource.

## Step 3: Add an early-warning check

Fixing it once is good. Knowing 14 days ahead next time is better. This script checks a list of domains and sends you a Telegram message if any certificate ends within 14 days. If you do not have a Telegram bot yet, message @BotFather, create one, and note the token; then message your bot once and get your chat id from `https://api.telegram.org/bot<TOKEN>/getUpdates`.

```bash
#!/usr/bin/env bash
# ssl-check.sh - warn on Telegram when a certificate expires soon
TOKEN="PUT_BOT_TOKEN_HERE"
CHAT_ID="PUT_CHAT_ID_HERE"
WARN_DAYS=14
DOMAINS="example.com www.example.com shop.example.com"

for d in $DOMAINS; do
  end=$(echo | openssl s_client -servername "$d" -connect "$d:443" 2>/dev/null \
        | openssl x509 -noout -enddate 2>/dev/null | cut -d= -f2)
  if [ -z "$end" ]; then
    msg="SSL check FAILED for $d (no certificate returned)"
  else
    left=$(( ( $(date -d "$end" +%s) - $(date +%s) ) / 86400 ))
    if [ "$left" -le "$WARN_DAYS" ]; then
      msg="SSL for $d expires in $left days ($end)"
    else
      continue
    fi
  fi
  curl -s "https://api.telegram.org/bot${TOKEN}/sendMessage" \
       --data-urlencode "chat_id=${CHAT_ID}" \
       --data-urlencode "text=${msg}" > /dev/null
done
```

Save it as `ssl-check.sh`, make it executable with `chmod +x ssl-check.sh`, and test it by temporarily setting `WARN_DAYS=400`: you should get one message per domain. Then schedule it daily on any always-on Linux machine, such as a small VPS or a home server:

```bash
0 9 * * * /home/youruser/ssl-check.sh
```

The `date -d` option works on standard Linux; on macOS the script needs a small change. If you have no always-on machine, a free scheduled GitHub Actions workflow can run the same script on a timer.

## A short monthly habit

- Test your site on mobile data, not only on your office Wi-Fi.
- Click every link in your Instagram bio, Google Business profile and email signature. Old links that point to `http://` or a retired domain are a common source of warnings.
- After changing hosting or DNS, re-check the certificate the same day.
- Keep the domain registration renewal date in your calendar too. An expired domain is worse than an expired certificate.

If you want a broader look at why a site loses customers, the [salon website booking checklist](/blog/salon-website-losing-bookings-checklist/) covers broken links, slow pages and missing contact buttons, and the same Telegram alert idea powers [Google Form order notifications](/blog/google-form-orders-telegram-alert/). The open-source [telegram-order-bot](https://github.com/depo1405/telegram-order-bot) shows what a full ordering bot looks like.

If you would rather not deal with certificates and scripts yourself, I can fix the warning and set up the alert for you; details are below.
