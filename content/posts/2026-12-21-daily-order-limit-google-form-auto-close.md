---
title: "Daily Order Limit: Make Your Google Form Close Itself When You Are Full"
description: Stop overselling cakes, bread or catering slots. A free Apps Script that closes your Google Form at your daily limit, alerts you on Telegram and reopens it tomorrow.
slug: daily-order-limit-google-form-auto-close
date: 2026-12-21
lang: en
keywords: google form order limit per day, close google form automatically, bakery daily order cap, stop overselling home bakery, google form sold out message, apps script setAcceptingResponses
---
You can bake 12 cakes on a Thursday. The form on your Instagram bio keeps taking orders, and by Wednesday night there are 17. Now you either work until 3 a.m. or send five apologies, and the apologies cost you more customers than the cakes would have earned.

Google Forms has no "stop after N orders" setting for this. A published guide on order forms in Google Forms says the same: [there is no built-in stock limit](https://formester.com/blog/how-to-create-an-order-form-in-google-form/), and the closest workaround is an Apps Script that reads the linked sheet and disables the form once a threshold is hit. That workaround is small. This post gives you a working version for a daily cap that reopens by itself.

## What you will build

- Your order form is open each morning.
- Every submission is counted in the linked Google Sheet.
- When today's count reaches your cap, the form closes and shows a friendly "fully booked today" message.
- You get a Telegram message saying the cap was reached.
- At 00:05 the next day, the form reopens.

It works for cake pre-orders, catering slots, a limited lunch menu, or a clinic that sees a fixed number of walk-in requests per day.

## Step 1: Decide the number honestly

Count the bottleneck, not your hopes. For a bakery it is usually the oven or the decorator. For a caterer it is the number of trays you can pack and deliver. Write the number down: "12 orders per day". Keep a small buffer, because one order can contain several items. If your orders vary a lot in size, count items instead of orders (see the upgrade section below).

## Step 2: Prepare the form and sheet

Create your Google Form as usual and link it to a Google Sheet (Responses tab, green Sheets icon). Column A of the responses sheet is always the timestamp, and that is the only column this script reads. Open the form, click the three dots, then Settings, and note the form's ID in the URL: it is the long text between `/d/` and `/edit`.

In the form, open Settings and Responses, and write a closing message in "Message for closed form", for example: "We are fully booked for today. The form reopens at midnight. For urgent orders message us on WhatsApp."

## Step 3: The script

In the linked sheet choose Extensions, then Apps Script. Paste this:

```javascript
const DAILY_CAP = 12;            // orders per day
const SHEET_NAME = 'Form responses 1'; // check the tab name at the bottom of your sheet

function props_() { return PropertiesService.getScriptProperties(); }

function countToday_() {
  const sheet = SpreadsheetApp.getActive().getSheetByName(SHEET_NAME);
  const last = sheet.getLastRow();
  if (last < 2) return 0;
  const tz = Session.getScriptTimeZone();
  const today = Utilities.formatDate(new Date(), tz, 'yyyy-MM-dd');
  const stamps = sheet.getRange(2, 1, last - 1, 1).getValues();
  let n = 0;
  stamps.forEach(function (row) {
    if (row[0] instanceof Date &&
        Utilities.formatDate(row[0], tz, 'yyyy-MM-dd') === today) n++;
  });
  return n;
}

function onFormSubmit() {
  const lock = LockService.getScriptLock();
  lock.waitLock(20000);
  try {
    if (countToday_() >= DAILY_CAP) {
      FormApp.openById(props_().getProperty('FORM_ID')).setAcceptingResponses(false);
      notify_('Daily limit of ' + DAILY_CAP + ' orders reached. Form closed until midnight.');
    }
  } finally {
    lock.releaseLock();
  }
}

function reopenForm() {
  FormApp.openById(props_().getProperty('FORM_ID')).setAcceptingResponses(true);
}

function notify_(text) {
  const token = props_().getProperty('BOT_TOKEN');
  const chatId = props_().getProperty('CHAT_ID');
  if (!token || !chatId) return;
  UrlFetchApp.fetch('https://api.telegram.org/bot' + token + '/sendMessage', {
    method: 'post',
    contentType: 'application/json',
    payload: JSON.stringify({ chat_id: chatId, text: text }),
    muteHttpExceptions: true
  });
}

function setup() {
  // Run once, then replace the values with placeholders again
  props_().setProperties({
    FORM_ID: 'PASTE_FORM_ID_HERE',
    BOT_TOKEN: 'PASTE_TOKEN_HERE',
    CHAT_ID: 'PASTE_CHAT_ID_HERE'
  });
}
```

Put your real values inside `setup()`, run it once, then put the placeholders back so the token is not left in the file. If you do not use Telegram, leave `BOT_TOKEN` and `CHAT_ID` out; the script skips the alert. To get a token and chat ID, follow the bot steps in [Google Form orders with a Telegram alert](/blog/google-form-orders-telegram-alert/).

The lock line matters on busy days. Without it, two customers submitting in the same second can both be counted before the form closes.

## Step 4: Two triggers

In Apps Script click the clock icon (Triggers), then Add Trigger, twice:

1. Function `onFormSubmit`, event source "From spreadsheet", event type "On form submit".
2. Function `reopenForm`, event source "Time-driven", type "Day timer", between midnight and 1 a.m.

Accept the permission prompts. The first run asks for access to your forms, sheets and external requests; that is expected.

## Step 5: Test it with a cap of 2

Set `DAILY_CAP = 2`, submit the form twice yourself, and check three things: the form shows your closed message, Telegram sends the alert, and the sheet has two rows. Then run `reopenForm` by hand from the editor, confirm the form accepts answers again, delete the test rows, and set the real cap.

If it does not work:

- If you see "Cannot read properties of null", the `SHEET_NAME` does not match the tab name. Copy it exactly.
- If the form never closes, open Executions in Apps Script. A missing trigger is the usual cause.
- If the count is wrong around midnight, check the script's time zone under Project Settings. It should be your own.

## Limits you should know

This version limits by the day the order was placed, not by the pickup date. If customers choose a pickup date in the form, you may want a cap per pickup date instead. That needs a different approach: put the dates in a dropdown, and remove a date from the dropdown when it fills up. The Apps Script can edit dropdown choices on the form, and that is a bigger script than this post. Keep one more point in mind: the form is closed for everyone, so if you take orders for several future days, a daily cap on placing orders may be the wrong rule.

Also, a form that is closed gives customers no way to join a waiting list. A simple fix is to add a WhatsApp link to your closed message so people can ask for tomorrow's slot; the [click-to-chat link guide](/blog/whatsapp-click-to-chat-link-small-business/) shows how to make one with a pre-filled message.

## Counting items instead of orders

If one order can be 1 cake or 6, add a number question for quantity (say, column C) and sum it instead of counting rows. In `countToday_`, read columns A and C together and add `Number(row[2])` for today's rows. Everything else stays the same.

## Where this stops being enough

If you need payments, per-product stock, or changing caps by weekday, a plain form will fight you. At that point a small custom bot or a dedicated tool is the cleaner choice. An open-source example of a custom order bot is on GitHub: [telegram-order-bot](https://github.com/depo1405/telegram-order-bot).

If you would rather have a cap like this set up and tested for you, in your language and with your own closed message, I can do that as a small fixed job.
