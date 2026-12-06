---
title: "Google Form Orders to Telegram: Free Alerts for Bakeries and Caterers"
description: Get every Google Form order as a Telegram message in seconds, plus an evening list of tomorrow's pickups. Free Apps Script, copy-paste code, 20-minute setup.
slug: google-form-orders-telegram-alert
date: 2026-12-06
lang: en
keywords: google form order notification telegram, google form to telegram bot, bakery order form alert, catering order form notification, google sheets telegram reminder tomorrow orders
---
A Google Form is one of the easiest ways for a small bakery, home kitchen or caterer to take orders: it's free, customers can fill it in on their phone, and every answer lands in a Google Sheet. The weak spot is the alert. Google's built-in notification is an email, and if you check orders from your phone between batches of dough, an email is easy to miss.

This guide connects your order form to Telegram, with no paid add-on or middleman service. You'll get two things:

1. **An instant message** in Telegram for every new order, with the customer's answers laid out clearly.
2. **An evening list** of everything due for pickup or delivery tomorrow, so nothing gets forgotten in the fridge.

It runs on Google Apps Script, which is free and already part of your Google account. Setup takes about 20 minutes, and you don't need to know how to code; you only paste and edit three values.

## What you need

- A Google Form for orders, with its responses linked to a Google Sheet (in the form, open **Responses → Link to Sheets**).
- A question in the form called **Pickup date** using the *Date* question type. If yours has a different name, you'll change one line.
- The Telegram app on your phone.

## Step 1: Create your Telegram bot (3 minutes)

1. In Telegram, search for **@BotFather** (it has the blue verified tick) and press Start.
2. Send `/newbot`, choose a display name (e.g. "Sweet Crumb Orders") and a username ending in `bot`.
3. BotFather replies with a **token** that looks like `123456789:AAH...`. Treat it like a password: anyone with it can control the bot.
4. Open your new bot and press **Start**, then send it any message, such as "hi". A bot can't message you until you've written to it first.

## Step 2: Find your chat ID (2 minutes)

On a computer, open this address in the browser, replacing `YOUR_TOKEN` with the token from BotFather:

```text
https://api.telegram.org/botYOUR_TOKEN/getUpdates
```

You'll see some text. Find the part that says `"chat":{"id":` followed by a number. That number is your **chat ID**. If the page shows an empty list, send the bot another message and refresh.

Want alerts in a staff group instead? Add the bot to the group, send a message there, and refresh the page; a group's chat ID starts with a minus sign, e.g. `-1001234567890`. Keep the minus sign.

## Step 3: Paste the script (5 minutes)

Open the **Google Sheet** that collects your form responses (not the form itself), then go to **Extensions → Apps Script**. Delete whatever is in the editor and paste this:

```javascript
// ===== Edit these three lines =====
const TOKEN = 'PASTE_YOUR_BOT_TOKEN';
const CHAT_ID = 'PASTE_YOUR_CHAT_ID';
const DATE_QUESTION = 'Pickup date'; // exact title of your date question
// ==================================

// Runs on every new form response
function onOrder(e) {
  const answers = e.namedValues; // { "Question": ["answer"] }
  let text = '<b>New order</b>\n';
  for (const question in answers) {
    const value = answers[question].join(', ').trim();
    if (value && question !== 'Timestamp') {
      text += '<b>' + esc(question) + ':</b> ' + esc(value) + '\n';
    }
  }
  send(text);
}

// Runs every evening: lists orders due tomorrow
function tomorrowList() {
  const sheet = SpreadsheetApp.getActive().getSheets()[0];
  const rows = sheet.getDataRange().getValues();
  const head = rows.shift();
  const col = head.indexOf(DATE_QUESTION);
  if (col < 0) { send('Column "' + DATE_QUESTION + '" not found.'); return; }

  const tz = Session.getScriptTimeZone();
  const tomorrow = new Date(Date.now() + 24 * 60 * 60 * 1000);
  const target = Utilities.formatDate(tomorrow, tz, 'yyyy-MM-dd');

  const due = rows.filter(r => r[col] instanceof Date &&
    Utilities.formatDate(r[col], tz, 'yyyy-MM-dd') === target);

  if (!due.length) { send('No orders due tomorrow (' + target + ').'); return; }

  let text = '<b>Tomorrow, ' + target + ': ' + due.length + ' order(s)</b>\n\n';
  due.forEach((r, i) => {
    const parts = [];
    head.forEach((h, j) => {
      if (j !== 0 && j !== col && r[j] !== '') parts.push(esc(String(r[j])));
    });
    text += (i + 1) + '. ' + parts.join(' | ') + '\n';
  });
  send(text);
}

function send(text) {
  UrlFetchApp.fetch('https://api.telegram.org/bot' + TOKEN + '/sendMessage', {
    method: 'post',
    contentType: 'application/json',
    payload: JSON.stringify({ chat_id: CHAT_ID, text: text.slice(0, 4000), parse_mode: 'HTML' })
  });
}

function esc(s) {
  return s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
}

// Run once by hand to check the connection
function test() { send('Order alerts are connected ✅'); }
```

Fill in the three lines at the top, then press **Save** (the disk icon).

A few notes on the code, so you know what it does:

- `esc()` makes sure a customer typing `<3` or `&` in "Message on the cake" doesn't break the message.
- Telegram limits a message to 4,096 characters, so the script trims at 4,000. For a busy day with very long orders, that's the one thing to watch.
- The evening list skips the timestamp column and shows every other answer on one line per order.

## Step 4: Test and allow access (2 minutes)

In the toolbar, pick the function **test** from the drop-down and press **Run**. Google will ask you to authorize the script. Because you wrote it yourself, Google shows a warning screen: click **Advanced → Go to (project name)** and allow it. The script only needs permission to read this sheet and to connect to Telegram.

You should get "Order alerts are connected ✅" in Telegram. If nothing arrives, check that the token has no spaces and that you pressed Start in the bot.

## Step 5: Turn on the two triggers (3 minutes)

In the Apps Script editor, click the **clock icon (Triggers)** on the left, then **Add Trigger** twice:

| Function | Event source | Type | Setting |
| --- | --- | --- | --- |
| `onOrder` | From spreadsheet | On form submit | — |
| `tomorrowList` | Time-driven | Day timer | 6pm to 7pm |

Pick the evening hour that suits your kitchen. Google runs day timers at some point inside the hour you choose, not at an exact minute.

**Check the time zone:** go to **Project Settings** (the gear icon) and make sure the time zone is yours, e.g. Dubai or Istanbul. "Tomorrow" is worked out in that zone, so a wrong setting can shift the list by a day.

Now submit a test order through your form. The Telegram message should arrive within a few seconds.

## Make it fit your business

- **Bakery / cakes:** add questions for *Flavour*, *Size*, *Message on the cake* and *Allergies*. They'll show up in the alert automatically, in the order of the form.
- **Catering:** add *Number of guests* and *Delivery address*. Change the trigger to run at 9am if your team plans the day in the morning, and change `24 * 60 * 60 * 1000` to `2 * 24 * 60 * 60 * 1000` to see orders two days ahead.
- **Restaurant pre-orders or tables:** rename the date question to *Reservation date* and update `DATE_QUESTION`.
- **Several staff:** use a group chat ID so the whole team sees each order, and pin the evening list in the group.

If you take orders on WhatsApp as well, the same sheet can hold both; see [how to take cake orders on WhatsApp without missing messages](/blog/whatsapp-cake-orders-bakery/).

## When to go beyond a form

This setup is great for up to a few dozen orders a day. It starts to creak when customers want to see the menu with photos, change an order themselves, or get a confirmation and a reminder in their own chat. That's when a proper ordering bot makes sense: customers order inside Telegram, the bot asks each question in turn, and you confirm with one tap. There's a full breakdown of [what a Telegram ordering bot for a restaurant costs](/blog/telegram-ordering-bot-restaurant-cost/), and you can see a working example in the open-source [Telegram order bot](https://github.com/depo1405/telegram-order-bot) on GitHub.

## Quick troubleshooting

- **The alert doesn't arrive, but `test` works:** the trigger is probably on the wrong function or set to "On edit" instead of "On form submit". Delete it and add it again.
- **The evening list says the column wasn't found:** the date question was renamed in the form. Copy its exact title from row 1 of the sheet into `DATE_QUESTION`.
- **The list is empty but there are orders:** make sure the question type is *Date*, not *Short answer*, so the sheet stores a real date.
- **You shared the token by mistake:** send `/revoke` to BotFather, then paste the new token into the script.

## Want it set up for you?

If you'd rather not touch code, I can set this up on your own form, or build a full Telegram or WhatsApp ordering bot with your menu, as a free demo first. You pay 50% only after you've approved the demo and 50% on delivery. Automations start from $150 and website fixes from $50. Email [mojtabamaniya2@gmail.com](mailto:mojtabamaniya2@gmail.com) with your business name and how you take orders today.
