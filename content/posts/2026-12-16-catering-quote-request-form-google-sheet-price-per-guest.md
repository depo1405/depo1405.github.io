---
title: "Catering Quote Form: Price Per Guest in Google Sheets"
description: A free Google Form plus a Sheet that works out a draft catering quote per guest, with a Telegram alert for each new request. Copy the formulas and script.
slug: catering-quote-request-form-google-sheet-price-per-guest
date: 2026-12-16
lang: en
keywords: catering quote request form, catering quote google sheet, price per guest calculator, caterer enquiry form, catering inquiry telegram alert, small caterer quote template
---
Most small caterers quote from memory. A message arrives ("wedding, about 80 people, next month, how much?"), and the reply is a guess made while the pots are on the stove. Small events get underpriced, big ones scare the customer off, and half the enquiries never get an answer because collecting the missing details takes five messages back and forth.

This guide fixes the two weak points with free tools: a form that asks the right questions the first time, and a Google Sheet that turns each answer into a draft quote per guest, so your reply takes a minute instead of an evening.

## Step 1: Ask only what changes the price

A catering quote depends on a handful of variables. Build a Google Form with these questions, in this order:

1. Name and phone or WhatsApp number (required)
2. Event date (date question)
3. Number of guests (short answer, number validation, minimum 1)
4. Service style: Drop-off, Buffet with staff, Plated with staff
5. Menu package: the two or three packages you actually sell
6. Dietary needs (checkboxes: vegetarian, halal, nut allergy, other)
7. Delivery address or venue (short answer)
8. Anything else (paragraph, optional)

Resist the urge to add more. Every extra required field loses some people. Link the form to a Sheet (Responses, then the green Sheets icon).

## Step 2: A price table that you own

In the same spreadsheet add a second tab named `Prices`. These numbers are yours; the ones below are placeholders only.

| Row | A (item) | B (value) |
|---|---|---|
| 1 | Classic | 12 |
| 2 | Family | 18 |
| 3 | Premium | 26 |
| 4 | (leave empty) | |
| 5 | Guests per staff member | 20 |
| 6 | Staff cost each | 60 |
| 7 | Delivery fee | 15 |
| 8 | (leave empty) | |
| 9 | Deposit share | 0.5 |

The package names in column A must match the form answers exactly, with the price per guest in column B. The formulas below refer to `B5` (guests per staff member), `B6` (staff cost), `B7` (delivery) and `B9` (deposit).

Replace the placeholder values with your real costs. Work them out from your own ingredient and labour costs, not from what competitors charge.

## Step 3: Draft quote formulas

On the `Form Responses 1` tab, assuming guests are in column D, style in E and package in F, add headers in columns J to N and use these formulas in row 2. Adjust the letters to your own columns.

**J: Price per guest**

```
=IFERROR(VLOOKUP(F2, Prices!A:B, 2, FALSE), "check package")
```

**K: Food total**

```
=IF(ISNUMBER(J2), J2*D2, "")
```

**L: Staff cost** (only when staff are needed)

```
=IF(E2="Drop-off", 0, ROUNDUP(D2/Prices!B5,0)*Prices!B6)
```

**M: Draft total**

```
=IF(ISNUMBER(K2), K2+L2+Prices!B7, "")
```

**N: Deposit to ask for**

```
=IF(ISNUMBER(M2), ROUND(M2*Prices!B9,0), "")
```

To make the formulas fill themselves for every new response, wrap the first one in `ARRAYFORMULA` in row 1 instead of copying down, or simply drag them down when you review. The point is that the number is there when you open the row.

The result is a draft, not a promise. Large events, special menus and out-of-town delivery still need your judgement, which is why the sheet only prepares the number.

## Step 4: A Telegram alert with the draft number

Open Extensions, then Apps Script, from the spreadsheet. Create a bot with @BotFather in Telegram, copy its token, and message your bot once. Get your chat id by opening `https://api.telegram.org/bot<TOKEN>/getUpdates` in a browser after sending the bot a message.

Paste this and replace the two placeholders:

```javascript
const TOKEN = 'PASTE_BOT_TOKEN';
const CHAT_ID = 'PASTE_CHAT_ID';

function onFormSubmit(e) {
  const sheet = e.range.getSheet();
  const row = e.range.getRow();
  // let the formulas calculate first
  SpreadsheetApp.flush();
  const v = sheet.getRange(row, 1, 1, 14).getDisplayValues()[0];
  const text =
    'New catering request\n' +
    'Name/phone: ' + v[1] + '\n' +
    'Date: ' + v[2] + '\n' +
    'Guests: ' + v[3] + '\n' +
    'Style: ' + v[4] + ', package: ' + v[5] + '\n' +
    'Draft total: ' + v[12] + ' (deposit ' + v[13] + ')';
  UrlFetchApp.fetch('https://api.telegram.org/bot' + TOKEN + '/sendMessage', {
    method: 'post',
    payload: { chat_id: CHAT_ID, text: text }
  });
}
```

Column positions depend on your form. In a linked Sheet, column A is the timestamp and the form answers follow in order, so check the indexes against your own header row. Then open Triggers (the clock icon), add a trigger for `onFormSubmit`, event source "From spreadsheet", event type "On form submit". Google will ask for permission the first time; that is normal for your own script.

Submit a test response. Within a few seconds you should get a message with the draft total.

## Step 5: Reply in one minute

Use a reply template and paste in the numbers. A short one that works on WhatsApp:

```
Hello [name], thank you for your request for [date].
For [guests] guests with our [package] menu, the estimated total is [total], including delivery.
To hold the date we ask for a [deposit] deposit. Would you like me to send the full menu and details?
```

Fast and specific replies tend to beat slow detailed ones, because the customer is probably asking several caterers at once.

## Common mistakes

- **Package names that differ between the form and the Prices tab.** The lookup returns "check package". Copy the names exactly.
- **Guests entered as text.** Use number validation in the form so `about 80` is not accepted.
- **Forgetting costs outside the plate.** Rental, fuel, packaging and your own time belong in the Prices tab as extra lines.
- **Sharing the Sheet publicly.** It contains phone numbers. Share only with staff.

## Where this stops

This setup does not take payments, check your calendar for a clash, or negotiate. If you want the customer to answer questions in a chat instead of a form, the open-source [Telegram ordering bot sample](https://github.com/depo1405/telegram-order-bot) shows how that looks, and our guide to [a Google Form that sends orders to Telegram](/blog/google-form-orders-telegram-alert/) covers the alert part in more detail. If you also keep a menu in a sheet, see [a live menu in Google Sheets](/blog/live-menu-google-sheet-restaurant-bakery/).

If you would rather have this set up with your own packages, your language and your wording, I can build it and show you a working demo first.
