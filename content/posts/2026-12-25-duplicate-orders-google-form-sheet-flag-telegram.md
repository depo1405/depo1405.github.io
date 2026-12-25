---
title: "Duplicate Orders in Your Google Form? Flag Them Automatically and Alert Telegram"
description: Customers double-tap Submit or reorder by mistake. Here is a free Apps Script that spots duplicate orders by phone number, marks the row, and pings you on Telegram.
slug: duplicate-orders-google-form-sheet-flag-telegram
date: 2026-12-25
lang: en
keywords: duplicate orders google form, google sheet find duplicate phone number, bakery duplicate order, apps script onFormSubmit duplicate check, restaurant order form double submit
---
A customer taps Submit, the page is slow, so she taps again. Or she orders on Instagram, gets nervous, and orders again on WhatsApp. Either way you now have two rows for one birthday cake, and you find out when you have already bought double the cream.

Google Forms cannot block duplicates for you. It can limit one response per signed-in account, but customers of a small bakery, caterer or restaurant will not sign in to Google to order. The practical fix is to let the order come in, then check it against recent rows and flag it so you decide. That is what this script does. It never deletes anything.

## What you will build

- Each new form response is compared with earlier rows.
- If the same phone number appears within the last 24 hours, the new row gets a `DUPLICATE?` mark and a yellow background.
- You get a Telegram message with the name, phone and the row number.
- Everything else behaves as before.

Why phone number and not name? Names are typed differently ("Sara", "Sarah K."). A phone number is the one field people type the same way, once you strip spaces, dashes and the leading plus or zeros.

## Step 1: prepare the sheet

Open the response sheet linked to your form. Add one column at the end called `Flag`. Make sure you know which column holds the phone number (the script below assumes it is called `Phone` in the header row, so rename your question or change the constant).

Also set your form question for phone to "Short answer" with a hint such as "Example: 0501234567 or +971501234567". Clear examples reduce messy input more than any script.

## Step 2: the script

In the sheet choose Extensions, then Apps Script, paste this, and save.

```javascript
const PHONE_HEADER = 'Phone';
const FLAG_HEADER = 'Flag';
const WINDOW_HOURS = 24;

function normalizePhone_(value) {
  // keep digits only, drop leading zeros: 0501234567 -> 501234567
  const digits = String(value || '').replace(/\D/g, '');
  return digits.replace(/^0+/, '');
}

function sameNumber_(a, b) {
  if (!a || !b) return false;
  // compare the last 8 digits so +971 50... and 050... still match
  return a.slice(-8) === b.slice(-8);
}

function onFormSubmit(e) {
  const sheet = e.range.getSheet();
  const row = e.range.getRow();
  const data = sheet.getDataRange().getValues();
  const headers = data[0];
  const phoneCol = headers.indexOf(PHONE_HEADER);
  const flagCol = headers.indexOf(FLAG_HEADER);
  if (phoneCol < 0 || flagCol < 0) return;

  const current = normalizePhone_(data[row - 1][phoneCol]);
  const now = new Date(data[row - 1][0]).getTime(); // column A = timestamp
  const cutoff = now - WINDOW_HOURS * 3600 * 1000;

  let match = 0;
  for (let i = 1; i < row - 1; i++) {
    const t = new Date(data[i][0]).getTime();
    if (t < cutoff) continue;
    if (sameNumber_(current, normalizePhone_(data[i][phoneCol]))) {
      match = i + 1; // sheet row number
      break;
    }
  }
  if (!match) return;

  sheet.getRange(row, flagCol + 1).setValue('DUPLICATE? see row ' + match);
  sheet.getRange(row, 1, 1, headers.length).setBackground('#fff2a8');
  notify_('Possible duplicate order: row ' + row + ' (' + data[row - 1][phoneCol] +
          ') looks like row ' + match + '.');
}

function notify_(text) {
  const p = PropertiesService.getScriptProperties();
  const token = p.getProperty('BOT_TOKEN');
  const chat = p.getProperty('CHAT_ID');
  if (!token || !chat) return;
  UrlFetchApp.fetch('https://api.telegram.org/bot' + token + '/sendMessage', {
    method: 'post',
    payload: { chat_id: chat, text: text },
    muteHttpExceptions: true
  });
}

function setup() {
  const p = PropertiesService.getScriptProperties();
  p.setProperty('BOT_TOKEN', 'PASTE_TOKEN_HERE');
  p.setProperty('CHAT_ID', 'PASTE_CHAT_ID_HERE');
  ScriptApp.newTrigger('onFormSubmit')
    .forSpreadsheet(SpreadsheetApp.getActive())
    .onFormSubmit()
    .create();
}
```

Put your real token and chat ID inside `setup()`, run it once (Google will ask for permission), then put the placeholders back so the token is not left in the file. If you do not use Telegram, leave the values out and the script simply marks the row. To get a token and chat ID, follow the bot steps in [Google Form orders with a Telegram alert](/blog/google-form-orders-telegram-alert/).

## Step 3: test it

Submit the form twice with the same phone number, once as `0501234567` and once as `+971 50 123 4567`. The second row should turn yellow and say which row it matches. Then submit with a different number to confirm nothing is flagged. Delete your test rows afterwards.

If nothing happens, open Apps Script, click Executions in the left menu, and read the error. The usual causes are a header that is not spelled exactly `Phone` or `Flag`, or the trigger never being created because `setup()` was not run.

## What to do when a row is flagged

Do not delete it automatically. A real repeat customer, such as an office ordering lunch every day, will trip the check. Use this short routine:

1. Look at the two rows side by side. If items and date are identical, it is a double submit: delete the newer row.
2. If the items differ, it is a second order. Remove the flag text and keep both.
3. If you are unsure, send one WhatsApp message: "Hi, we got two orders from you today. Is the second one extra?" A [pre-filled click-to-chat link](/blog/whatsapp-click-to-chat-link-small-business/) makes this a ten-second job.

## Limits worth knowing

- Comparing the last 8 digits is a deliberate shortcut. It handles country codes and leading zeros but could in theory match two different numbers that share the same ending. For a small shop that is rare, and the alert only asks you to look.
- The script only checks responses from the last 24 hours. Change `WINDOW_HOURS` if your orders are booked days ahead.
- It scans the whole sheet on each submission. For a few thousand rows that is fine; archive old months into another tab if it ever feels slow.
- Customers who type a different number each time will not be caught. That is a people problem, not a script problem.

If you also cap daily orders, combine this with the [auto-closing form](/blog/daily-order-limit-google-form-auto-close/) so a sold-out day and a double order never eat your evening. The full Telegram ordering bot sample is open source at [github.com/depo1405/telegram-order-bot](https://github.com/depo1405/telegram-order-bot) if you want orders to skip the form entirely.

Prefer not to wire this yourself? The free demo covers exactly this kind of setup, and I will connect it to your own form and sheet.
