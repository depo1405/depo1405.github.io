---
title: "Bank Transfer Orders: Track Who Has Actually Paid with a Google Sheet and Telegram Reminders"
description: Customers say "I already transferred". Here is a free Google Sheet and Apps Script setup that marks orders Pending or Paid and reminds you on Telegram about unpaid ones.
slug: bank-transfer-payment-tracking-google-sheet-telegram-reminder
date: 2026-12-27
lang: en
keywords: track bank transfer payments google sheet, payment proof google form, unpaid orders reminder telegram, bakery pay by bank transfer, apps script unpaid orders alert
---
Many small bakeries, caterers and salons take payment by bank transfer, a payment link or a wallet app, not through a card checkout on a website. That works fine until you have forty orders in a sheet and cannot answer one question quickly: who has paid and who has only said they will?

Google Forms has no payment feature of its own. Guides that explain the usual workaround, such as [this one on adding UPI and bank payment to Google Forms](https://www.techiseasy.co.in/blog/how-to-add-payment-option-in-google-forms), say the same: people pay through their own banking app, then send proof, and you check it yourself. The missing part is the follow-up. This post adds it: a `Payment` column, a Telegram alert for each new order, and an hourly reminder for orders still unpaid.

## The idea in one minute

- Every new form response gets `Payment = PENDING` automatically.
- You get a Telegram message: name, phone, total, and the transfer reference the customer typed.
- You compare the reference with your bank app, then change the cell to `PAID` from a dropdown.
- Once an hour, the script checks for orders still `PENDING` after a set number of hours and sends you a single list.

Nothing here moves money or touches your bank. The customer's claim is only a claim until you see the transfer arrive in your own account, so the status stays yours to change.

## Step 1: shape the form

Add these questions to your order form, in this order near the end:

1. A line of text explaining how to pay: bank name, account holder, IBAN or account number, and the exact amount rule ("pay the total shown, then fill in the reference below").
2. `Transfer reference` as a short-answer question. Ask for the last digits of the transaction ID or the time and date of the transfer.
3. `Total` if you calculate it in the form or the sheet.

A word on file uploads: Google Forms has a file upload question, but when you add one it tells you that people must sign in to Google to answer. Many customers will not do that to order a cake. A typed reference, plus a WhatsApp screenshot only when you are unsure, loses far fewer orders.

## Step 2: prepare the sheet

Open the linked response sheet and add two columns at the end named exactly `Payment` and `Reminded`. Select the whole `Payment` column below the header, choose Data, then Data validation, and add a dropdown with `PENDING`, `PAID`, `CANCELLED`. Add conditional formatting (Format, then Conditional formatting) so `PAID` is green and `PENDING` is orange. Now the sheet reads like a dashboard.

The script expects these headers: `Name`, `Phone`, `Total`, `Transfer reference`. Rename the constants if your questions are worded differently.

## Step 3: the script

Open Extensions, then Apps Script, paste this, and save.

```javascript
const H = {
  name: 'Name',
  phone: 'Phone',
  total: 'Total',
  ref: 'Transfer reference',
  pay: 'Payment',
  reminded: 'Reminded'
};
const REMIND_AFTER_HOURS = 3;

function col_(headers, title) {
  const i = headers.indexOf(title);
  if (i < 0) throw new Error('Missing column: ' + title);
  return i;
}

function onFormSubmit(e) {
  const sheet = e.range.getSheet();
  const row = e.range.getRow();
  const headers = sheet.getRange(1, 1, 1, sheet.getLastColumn()).getValues()[0];
  const values = sheet.getRange(row, 1, 1, headers.length).getValues()[0];

  sheet.getRange(row, col_(headers, H.pay) + 1).setValue('PENDING');

  const ref = values[col_(headers, H.ref)] || 'no reference given';
  notify_('New order, row ' + row + '\n' +
    values[col_(headers, H.name)] + ' / ' + values[col_(headers, H.phone)] + '\n' +
    'Total: ' + values[col_(headers, H.total)] + '\n' +
    'Transfer ref: ' + ref + '\nStatus: PENDING');
}

function remindUnpaid() {
  const sheet = SpreadsheetApp.getActive().getSheets()[0];
  const data = sheet.getDataRange().getValues();
  const headers = data[0];
  const pay = col_(headers, H.pay);
  const rem = col_(headers, H.reminded);
  const now = Date.now();
  const lines = [];

  for (let r = 1; r < data.length; r++) {
    if (data[r][pay] !== 'PENDING' || data[r][rem]) continue;
    const ageHours = (now - new Date(data[r][0]).getTime()) / 3600000;
    if (ageHours < REMIND_AFTER_HOURS) continue;
    lines.push('Row ' + (r + 1) + ': ' + data[r][col_(headers, H.name)] +
      ' ' + data[r][col_(headers, H.phone)] + ' (' + data[r][col_(headers, H.total)] + ')');
    sheet.getRange(r + 1, rem + 1).setValue('yes');
  }
  if (lines.length) notify_('Still unpaid:\n' + lines.join('\n'));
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
  ScriptApp.newTrigger('remindUnpaid').timeBased().everyHours(1).create();
}
```

Paste your real bot token and chat ID into `setup()`, run it once and accept the permission screen, then change the placeholders back so the token is not sitting in the file. The token and chat ID steps are in [Google Form orders with a Telegram alert](/blog/google-form-orders-telegram-alert/).

Each unpaid order is reminded once, because the script writes `yes` into `Reminded`. If you would rather be nagged again, clear that cell.

## Step 4: test it

1. Submit the form with a fake name and a fake reference. The row should show `PENDING` and Telegram should ping you within a few seconds.
2. Set `REMIND_AFTER_HOURS` to `0`, open Apps Script, run `remindUnpaid` by hand, and check the message lists your test row.
3. Change the cell to `PAID`, run it again, and confirm the row is no longer listed.
4. Put `REMIND_AFTER_HOURS` back to a real value and delete the test rows.

If nothing arrives, open Executions in the left menu of Apps Script. The usual causes are a header spelled differently from the constants, or `setup()` never having been run.

## How to use it day to day

Open your bank app once or twice a day, match the transfers to the references in Telegram, and flip the rows to `PAID`. Anything still `PENDING` the next morning is one WhatsApp message away: a [pre-filled click-to-chat link](/blog/whatsapp-click-to-chat-link-small-business/) with "Hi, we have not seen the transfer for your order yet" saves typing. If a day is nearly full, pair this with the [daily order limit](/blog/daily-order-limit-google-form-auto-close/) so unpaid orders do not hold slots from paying customers.

## Limits worth knowing

- The sheet cannot see your bank. Only you can confirm a payment, which is the safe way to do it.
- Customers can type any reference they like. Use it as a hint to search your bank app, not as proof.
- The reminder reads the first tab of the spreadsheet, so keep your form responses there.
- Free Google accounts have daily Apps Script quotas. For a small shop with a few dozen orders a day this is not a concern.

If you want orders, payment status and reminders inside one chat instead of a form, the open-source sample at [github.com/depo1405/telegram-order-bot](https://github.com/depo1405/telegram-order-bot) shows how a bot can do it. And if you would rather not wire any of this yourself, the free demo is the easy way to see it running on your own form first.
