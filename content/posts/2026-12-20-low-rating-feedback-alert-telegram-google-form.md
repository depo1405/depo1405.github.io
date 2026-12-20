---
title: "Get a Telegram Alert When a Customer Leaves a Low Rating"
description: A simple Google Form feedback card for your restaurant, salon or clinic that pings your Telegram the moment someone rates 1 or 2 stars. Free Apps Script included.
slug: low-rating-feedback-alert-telegram-google-form
date: 2026-12-20
lang: en
keywords: customer feedback form low rating alert, google form telegram notification, restaurant feedback QR code, salon feedback form, apps script on form submit, handle bad reviews small business
---
Most unhappy customers never complain to your face. They say "it was fine", leave, and tell their friends or write a public review that night. A short feedback form on a table card or receipt, plus an instant alert for low ratings, gives you one chance to fix things while the customer is still nearby or still willing to answer a message.

This guide builds that in about 20 minutes with a Google Form, a Google Sheet and a Telegram bot. No paid tools. It suits restaurants, cafes, bakeries, salons, clinics and language schools.

## What you will build

1. A QR code on the receipt, table or counter opens a four-question form.
2. Every answer is saved in a Google Sheet.
3. If the rating is 1 or 2 (out of 5), you get a Telegram message with the comment and the customer's phone number, if they left one.
4. Ratings 3 to 5 are only saved, so you are not interrupted all day.

## Step 1: Make the form

Create a Google Form with exactly these questions. Fewer questions means more answers.

1. **How was your visit?** Type: Linear scale, 1 to 5.
2. **What should we improve or repeat?** Type: Paragraph, optional.
3. **Phone or WhatsApp, only if you want us to reply** Type: Short answer, optional.
4. **Which branch or service?** Type: Dropdown, optional. Skip it if you have one location.

Then open the Responses tab and click the green Sheets icon to link a spreadsheet. Note the column order: A is the timestamp, B the rating, C the comment, D the contact, E the branch.

## Step 2: Create the Telegram bot

1. In Telegram open @BotFather, send `/newbot`, and follow the prompts. Save the token.
2. Open your new bot and send it "hi".
3. Visit `https://api.telegram.org/bot<TOKEN>/getUpdates` and copy the number after `"chat":{"id":`.

If several people should receive alerts (owner and manager), create a Telegram group, add the bot, send a message in the group, and use the group's chat ID, which starts with a minus sign.

## Step 3: Add the script

Open the linked sheet, choose Extensions, then Apps Script, and paste this:

```javascript
const LOW_RATING = 2; // alert when rating is this or lower

function onFormSubmit(e) {
  const props = PropertiesService.getScriptProperties();
  const token = props.getProperty('BOT_TOKEN');
  const chatId = props.getProperty('CHAT_ID');

  // e.values = [timestamp, rating, comment, contact, branch]
  const v = e.values;
  const rating = Number(v[1]);
  if (!rating || rating > LOW_RATING) return;

  const lines = [
    '\u26A0\uFE0F Low rating: ' + rating + '/5',
    v[4] ? 'Where: ' + v[4] : '',
    v[2] ? 'Comment: ' + v[2] : 'No comment left',
    v[3] ? 'Contact: ' + v[3] : 'No contact left'
  ].filter(Boolean);

  const res = UrlFetchApp.fetch('https://api.telegram.org/bot' + token + '/sendMessage', {
    method: 'post',
    contentType: 'application/json',
    payload: JSON.stringify({ chat_id: chatId, text: lines.join('\n') }),
    muteHttpExceptions: true
  });
  if (res.getResponseCode() !== 200) {
    console.error('Telegram error: ' + res.getContentText());
  }
}

function setup() {
  // Run once, then delete the token from this file
  PropertiesService.getScriptProperties().setProperties({
    BOT_TOKEN: 'PASTE_TOKEN_HERE',
    CHAT_ID: 'PASTE_CHAT_ID_HERE'
  });
}
```

Put your real token and chat ID inside `setup()`, run it once, then replace them with the placeholders again so the token is not left in the file. Anyone with the token can send messages as your bot.

## Step 4: Add the trigger

In Apps Script click the clock icon (Triggers), then Add Trigger. Choose function `onFormSubmit`, event source "From spreadsheet", event type "On form submit". Save and accept the permission prompts.

Submit a test answer with rating 1. A message should arrive within seconds. If nothing comes:

- Check Executions in Apps Script for an error line.
- If `e` is undefined, you ran the function by hand instead of submitting the form. Test by submitting the form.
- If the rating arrives as text with other characters, make sure question 1 is a linear scale and stays in column B.
- If Telegram returns 400 "chat not found", send your bot a message again and recopy the chat ID.

## Step 5: Put the QR code where people are

In the form click Send, then the link tab, and copy the link. Any free QR generator works; paste the link and print the code on a small card. Good places: the bill folder, the mirror at a salon, the clinic reception desk, the last page of the menu. Add one sentence: "30 seconds, tell us how we did." Do not offer a discount for a good score, since that skews your results.

## Step 6: What to do when the alert arrives

The alert only helps if someone acts on it. A short routine:

- Reply within the same day, and the same hour if you can.
- Start with thanks and an apology that does not argue. Example: "Thank you for telling us. I am sorry the food was cold. May I send you a replacement or a discount for your next visit?"
- Fix the cause, not just the customer. If three alerts mention waiting time, change the schedule, not the wording of your apology.
- Mark the row in the sheet: add a column F "Handled" and write the date.

A weekly look at the sheet with a simple average formula, `=AVERAGE(B2:B)`, shows whether things are improving.

## Optional upgrades

- Send positive ratings (5) a thank-you message with your Google Maps review link, by hand or by a second script. Never block or hide low ratings from public review sites; this setup is only to hear problems early.
- Arabic or Turkish forms work the same way. Only the question text and your alert text change.
- If your orders already go to a sheet, combine this with [Google Form orders with a Telegram alert](/blog/google-form-orders-telegram-alert/) and the [daily orders summary](/blog/google-sheet-daily-orders-summary-telegram/).
- For a full custom bot that talks to customers directly, see the open-source [telegram-order-bot](https://github.com/depo1405/telegram-order-bot).

## Limits to know

Apps Script has daily quotas, but a small business sending a few alerts a day is far below them. Telegram messages go to your chat only, so if you want replies to land in WhatsApp you still copy the number manually. And a tiny form tells you how people felt, not why; the comment field is where the value is, so keep it visible.

If you would rather have this running without touching code, I can set it up for you, including the QR card text in your language.
