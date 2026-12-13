---
title: "Daily Orders Summary to Telegram From a Google Sheet (Bakery, Cafe, Caterer)"
description: Get one Telegram message every evening with today's orders, totals and what to prepare tomorrow, straight from your order Google Sheet. Free copy-paste Apps Script.
slug: google-sheet-daily-orders-summary-telegram
date: 2026-12-13
lang: en
keywords: google sheets daily summary telegram, apps script telegram message, bakery daily orders report, catering orders summary, time driven trigger google sheets, small business order tracking
---
If your orders land in a Google Sheet (from a Google Form, WhatsApp copy-paste, or typed by hand), you probably open it several times a day just to answer one question: "What do I need to make tomorrow?" This guide turns that into a single Telegram message that arrives every evening, with today's count and tomorrow's list. It needs no paid tools and about 20 minutes.

If you do not yet have orders flowing into a sheet, start with [Google Form orders with a Telegram alert](/blog/google-form-orders-telegram-alert/). This post is the next step: a summary instead of one ping per order.

## What you will build

Every day at around 8 PM, a script reads your sheet, picks the rows whose delivery date is tomorrow, and sends you something like:

```
Tomorrow: 7 orders
- Sara: 2x chocolate cake, 10:00
- Ali: 1x baklava box, 14:30
Total items: 9
```

## Step 1: Shape the sheet

You need one row per order and a real date column. Use these headers in row 1:

| A: Name | B: Item | C: Qty | D: Delivery date | E: Time | F: Notes |

Format column D as a date (Format, Number, Date). If dates are stored as plain text, comparison fails and the summary will be empty, which is the most common problem with this kind of script.

## Step 2: Create a Telegram bot and find your chat ID

1. In Telegram open @BotFather, send `/newbot`, and follow the prompts. You receive a token.
2. Open your new bot and send it any message, such as "hi".
3. Visit `https://api.telegram.org/bot<TOKEN>/getUpdates` in a browser. Find `"chat":{"id":123456789` in the answer. That number is your chat ID.

Keep the token private. Anyone who has it can send messages as your bot.

## Step 3: Add the script

In the sheet choose Extensions, Apps Script, delete the sample code, and paste:

```javascript
const SHEET_NAME = 'Orders'; // change to your tab name

function sendTomorrowSummary() {
  const props = PropertiesService.getScriptProperties();
  const token = props.getProperty('BOT_TOKEN');
  const chatId = props.getProperty('CHAT_ID');
  const sheet = SpreadsheetApp.getActive().getSheetByName(SHEET_NAME);
  const rows = sheet.getDataRange().getValues().slice(1);

  const tz = Session.getScriptTimeZone();
  const t = new Date();
  t.setDate(t.getDate() + 1);
  const tomorrow = Utilities.formatDate(t, tz, 'yyyy-MM-dd');

  const lines = [];
  let items = 0;
  rows.forEach(r => {
    const d = r[3];
    if (!(d instanceof Date)) return;
    if (Utilities.formatDate(d, tz, 'yyyy-MM-dd') !== tomorrow) return;
    const qty = Number(r[2]) || 1;
    items += qty;
    lines.push('- ' + r[0] + ': ' + qty + 'x ' + r[1] + (r[4] ? ', ' + r[4] : ''));
  });

  const text = lines.length
    ? 'Tomorrow: ' + lines.length + ' orders\n' + lines.join('\n') + '\nTotal items: ' + items
    : 'Tomorrow: no orders yet.';

  const res = UrlFetchApp.fetch('https://api.telegram.org/bot' + token + '/sendMessage', {
    method: 'post',
    contentType: 'application/json',
    payload: JSON.stringify({ chat_id: chatId, text: text }),
    muteHttpExceptions: true
  });
  if (res.getResponseCode() !== 200) {
    throw new Error('Telegram error: ' + res.getContentText());
  }
}

function createDailyTrigger() {
  ScriptApp.newTrigger('sendTomorrowSummary')
    .timeBased().everyDays(1).atHour(20).create();
}
```

Then store the secrets: Project Settings (gear icon), Script properties, Add property. Create `BOT_TOKEN` and `CHAT_ID`. This keeps the token out of the code, so it is safe if you ever share the sheet.

## Step 4: Run it once and approve

Pick `sendTomorrowSummary` in the toolbar and press Run. Google asks for permission to access your spreadsheet and to connect to an external service; that is the call to Telegram. Approve it. Add one test row dated tomorrow first, so you see a real message.

## Step 5: Schedule it

Run `createDailyTrigger` once. Per Google's documentation on [installable triggers](https://developers.google.com/apps-script/guides/triggers/installable), time-driven triggers can run as often as every minute or as rarely as monthly, and the exact time is slightly randomized: a 9 AM trigger fires sometime between 9 and 10. So "8 PM" means 8 to 9 PM. Do not run `createDailyTrigger` twice or you will get two messages; check Triggers in the left menu if you are unsure.

The same page notes that if a trigger fails, Google emails you a failure summary, so a broken token will not fail silently forever.

## Common problems

- Empty summary although there are orders: column D is text, not a date. Re-enter one date or use Format, Number, Date.
- Wrong day: the script uses the project's time zone. Set it in Project Settings.
- Error 401 or 404 from Telegram: the token has a typo or an extra space.
- Error 400 "chat not found": you never sent your bot a first message, or the chat ID is wrong.
- Want it sent to a team group: add the bot to the group, send a message there, and use the group's (negative) chat ID from getUpdates.

## Ideas to extend it

- Add a morning version that lists today's orders, with a second trigger.
- Add a column G "Status" and skip rows marked Cancelled.
- Add a total-price line if you keep prices in the sheet.
- Send the same text to a second person, such as the person who delivers.

For orders that arrive directly in chat, a bot can write rows into the sheet for you; the open-source [telegram-order-bot](https://github.com/depo1405/telegram-order-bot) shows one way. And if your customers keep asking about appointments, see [Google Sheets appointment reminders on Telegram](/blog/google-sheets-appointment-reminders-telegram/).

Prefer not to set this up yourself? A free demo on your own sheet is available, and the contact details are below.
