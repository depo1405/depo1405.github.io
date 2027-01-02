---
title: "Google Sheet Formula: Turn Messy Phone Numbers Into Working WhatsApp Links (UAE, Saudi, Turkey)"
description: Customers type phone numbers as 050 123 4567, 00971... or +90 (5xx). This copy-paste Google Sheets formula cleans them and builds a working wa.me link for each order.
slug: google-sheet-phone-number-whatsapp-link-formula
date: 2027-01-02
lang: en
keywords: google sheets whatsapp link formula, wa.me link from phone number, clean phone numbers google sheets, whatsapp order follow up link, uae saudi turkey phone format whatsapp
---
You collect orders or bookings with a Google Form, and the answers land in a Google Sheet. Then you try to reply on WhatsApp and the link does not open. The reason is almost always the phone number: one customer typed `050 123 4567`, another `+971 50 123 4567`, another `00971501234567`, another `(0532) 123 45 67`. WhatsApp wants one strict format, and a sheet full of mixed formats means copy, paste, delete zeros, retry, for every single order.

This post gives you one formula that turns any of those into a tap-to-chat link, plus the two traps that break it.

## What WhatsApp expects

WhatsApp's [click-to-chat documentation](https://faq.whatsapp.com/5913398998672934) says the link is `https://wa.me/<number>`, where the number is the full phone number in international format, and you must omit zeroes, brackets and dashes. Their own example of what not to use is `https://wa.me/+001-(XXX)XXXXXXX`.

So the target is: country code + number, digits only. For a UAE mobile that is `971501234567`, not `0501234567` and not `+971 50 123 4567`.

If you have never used these links, our [click-to-chat guide](/blog/whatsapp-click-to-chat-link-small-business/) covers the basics first.

## Trap 1: the sheet eats the leading zero

If a column is formatted as a number, Sheets turns `0501234567` into `501234567`. Set the phone column to plain text before the form responses arrive: select the column, then Format, Number, Plain text. In a Google Form linked to a sheet, also use a "Short answer" question for the phone field (not a number-validated one) so the answer stays text.

Without the leading zero your formula cannot tell a local number from an international one, so fix this first.

## Trap 2: people mix local and international formats

You need a rule for each case:

1. Remove everything that is not a digit (spaces, plus, dashes, brackets).
2. If it starts with `00`, drop those two zeros (`00971...` becomes `971...`).
3. Else if it starts with one `0`, it is a local number: drop the zero and put your default country code in front.
4. Otherwise assume the customer already typed the country code.

## The formula

Put your default country code in cell `F1` (for example `971` for the UAE, `966` for Saudi Arabia, `90` for Turkey). Put the raw phone in column `C`, starting at row 2. In `D2`:

```
=ARRAYFORMULA(IF(C2:C="","",
  "https://wa.me/" &
  IF(LEFT(REGEXREPLACE(C2:C&"","[^0-9]",""),2)="00",
     MID(REGEXREPLACE(C2:C&"","[^0-9]",""),3,20),
  IF(LEFT(REGEXREPLACE(C2:C&"","[^0-9]",""),1)="0",
     $F$1 & MID(REGEXREPLACE(C2:C&"","[^0-9]",""),2,20),
     REGEXREPLACE(C2:C&"","[^0-9]","")))
))
```

One formula in `D2` fills the whole column, including rows added later by the form. If the column is not empty below row 2, Sheets shows an error, so keep `D3:D` clear.

Quick test cases with default `971`:

| Customer typed | Link becomes |
|---|---|
| `050 123 4567` | `https://wa.me/971501234567` |
| `+971 50 123 4567` | `https://wa.me/971501234567` |
| `00971501234567` | `https://wa.me/971501234567` |

With default `90`, `0532 123 45 67` becomes `https://wa.me/905321234567`.

## Add a pre-filled message to the link

Put the message in another cell, for example `F2`, such as `Hello, this is Rose Bakery about your order`. Then append it, URL-encoded, with `ENCODEURL`:

```
="https://wa.me/971501234567?text=" & ENCODEURL($F$2)
```

In the full version, wrap the formula above and add `& "?text=" & ENCODEURL($F$2)` at the end of the link part. WhatsApp's documentation shows the same `?text=` pattern with an URL-encoded message.

To include the customer's name or order number, build the message per row: `ENCODEURL("Hi " & B2 & ", your order #" & A2 & " is confirmed")`.

## Make the link clickable with a label

A raw URL works, but a short label is nicer on a phone. In `E2` use:

```
=ARRAYFORMULA(IF(D2:D="","",HYPERLINK(D2:D,"Chat")))
```

Now every row has a "Chat" cell. Tap it, WhatsApp opens with the customer, and you answer in two seconds.

## Customers who serve several countries

If you deliver to the UAE, Saudi Arabia and Turkey, add a "Country" question with a dropdown in the form and a small lookup table on a second tab (`Codes`): `UAE | 971`, `Saudi Arabia | 966`, `Turkey | 90`. Replace `$F$1` with `VLOOKUP(B2,Codes!A:B,2,FALSE)` per row. This is safer than guessing, because a local Saudi number and a local UAE number can look similar.

## Catch the numbers that still fail

Even a good formula cannot fix a number with a missing digit. Add a check column:

```
=ARRAYFORMULA(IF(C2:C="","",IF(LEN(REGEXREPLACE(D2:D,"[^0-9]",""))-LEN(REGEXREPLACE($F$1&"","[^0-9]",""))<8,"CHECK NUMBER","ok")))
```

Format the column with conditional formatting so "CHECK NUMBER" turns red. It is a rough length test, not a validation of whether the number exists, so treat it as a hint and do not use it to reject orders.

## Privacy note

Phone numbers are personal data. Keep the sheet private (share only with the people who reply to customers), and delete old rows you no longer need. The formula only rearranges what the customer typed; it never sends anything.

## When to automate further

If you open this sheet many times a day, the next step is to have the new row sent to you automatically, with the chat link inside the alert. We covered that in [Google Form orders with a Telegram alert](/blog/google-form-orders-telegram-alert/), and the open-source [telegram-order-bot](https://github.com/depo1405/telegram-order-bot) shows a full order flow. Adding the `D` column link to that alert takes a few lines.

Want this wired into your own form and sheet, with alerts and the right country codes? Send a short message and I will build a free demo on your real data first.
