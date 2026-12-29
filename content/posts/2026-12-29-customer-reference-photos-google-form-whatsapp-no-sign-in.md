---
title: "Customer Photos for Cake Orders: Skip Google Form Upload"
description: Google Forms file upload makes customers sign in to Google. Collect cake and salon reference photos on WhatsApp instead, with a free Apps Script.
slug: customer-reference-photos-google-form-whatsapp-no-sign-in
date: 2026-12-29
lang: en
keywords: google form file upload without sign in, collect photos from customers whatsapp, custom cake order reference photo, salon inspiration photo booking, apps script whatsapp link order id
---
A customer wants a custom cake "like this one" and has a screenshot from Instagram. A client wants a hair colour "like this photo". The photo is the most useful part of the order, and it is the part small-business order forms handle worst.

The obvious fix is to add a file upload question to your Google Form. Before you do, read the fine print, because it can quietly cost you orders.

## The catch with Google Forms file upload

Google's own help page for question types says it plainly: to answer a file upload question, responders need to sign in to a Google Account, and the uploaded files are stored in a new folder on your Google Drive. You can read it here: [Choose a type of question for your form](https://support.google.com/docs/answer/7322334). It also notes the question type is unavailable if your administrator turns on Data Loss Prevention.

For an internal team that is fine. For a bakery, a salon or a caterer whose customers arrive from an Instagram link on a phone, a sign-in screen in the middle of an order is a reason to leave. Some will not have a Google account at all, and one optional upload question still puts the sign-in wall in front of the whole form.

Your customers already know how to send a photo: WhatsApp. So the better design is to let the form collect the order and let WhatsApp carry the picture, tied together by an order number.

## The idea

1. The customer fills the normal form (no upload question, no sign-in).
2. The form's confirmation message tells them their order number and gives one tap to send the photo on WhatsApp, with the number already typed in the message.
3. Your sheet gets a row with the order number, so when the photo arrives you know exactly which order it belongs to.

No new tools, no cost, and the photo lands in the app you already check all day.

## Step 1: add an Order ID column

In the response sheet, add two columns at the end: `Order ID` and `Photo link`. The script fills both.

## Step 2: the script

Open Extensions, then Apps Script in the response sheet, paste this and save. Change `WA_NUMBER` to your WhatsApp number in international format, digits only, no plus sign.

```javascript
const WA_NUMBER = '971500000000';      // your WhatsApp number, digits only
const ID_HEADER = 'Order ID';
const LINK_HEADER = 'Photo link';
const NAME_HEADER = 'Name';
const PREFIX = 'A';                    // order numbers look like A-0042

function onFormSubmit(e) {
  const sheet = e.range.getSheet();
  const row = e.range.getRow();
  const headers = sheet.getRange(1, 1, 1, sheet.getLastColumn()).getValues()[0];
  const idCol = headers.indexOf(ID_HEADER) + 1;
  const linkCol = headers.indexOf(LINK_HEADER) + 1;
  const nameCol = headers.indexOf(NAME_HEADER) + 1;
  if (!idCol || !linkCol) return;

  const id = PREFIX + '-' + String(row - 1).padStart(4, '0');
  const name = nameCol ? String(sheet.getRange(row, nameCol).getValue()) : '';

  const text = 'Hi, this is ' + name + '. Photo for order ' + id + ':';
  const link = 'https://wa.me/' + WA_NUMBER + '?text=' + encodeURIComponent(text);

  sheet.getRange(row, idCol).setValue(id);
  sheet.getRange(row, linkCol).setValue(link);

  notify_('New order ' + id + ' from ' + name + '. Photo may follow on WhatsApp.');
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

Run `setup()` once and approve the permissions, then replace the token placeholders again so the secret is not left in the file. Telegram is optional: without a token the script still fills the columns. To create a bot token and find your chat ID, follow the steps in [Google Form orders with a Telegram alert](/blog/google-form-orders-telegram-alert/).

The order number is the row number minus one. That is simple and unique as long as nobody deletes rows. If you delete test rows, delete them before real orders start, or archive old rows instead of deleting them.

## Step 3: tell the customer what to do next

Google Forms lets you edit the confirmation message under Settings, then Presentation. The confirmation text is the same for everyone and cannot contain the personal order number, so write it as an instruction, and send the personalised link yourself in one tap when you confirm the order:

```text
Thank you! We have your order.
Have a reference photo? Just send it to us on WhatsApp at +971 50 000 0000
and mention your name and delivery date. We will reply to confirm.
```

Then, when you confirm the order, open the `Photo link` cell, copy it and paste it into your reply: "Please send your reference photo here". The customer taps once, WhatsApp opens with "Hi, this is Sara. Photo for order A-0042:" already typed, and they only attach the picture. If you want to understand how these links work, see [WhatsApp click-to-chat links for small businesses](/blog/whatsapp-click-to-chat-link-small-business/).

Why not email the link automatically? You can, if your form collects an email address, using `MailApp.sendEmail` in the same function. Many customers of small food and beauty businesses do not check email, so a WhatsApp reply from you is the more reliable channel.

## Step 4: test it

Submit the form with your own name. Check that the sheet row gets an `Order ID` like `A-0001` and a link, tap the link on your phone and confirm WhatsApp opens with the text. If the columns stay empty, open Apps Script, choose Executions and read the error. The usual causes are a header not spelled exactly like the constants at the top, or `setup()` never run so the trigger does not exist.

## Keep the photos organised

Photos that arrive in a chat get buried within a day. Three habits that cost nothing:

- When a photo arrives, reply "Received for A-0042" so the thread shows which order it is.
- For cakes, add a column `Photo received?` and a checkbox. Filter for unticked rows on the day before delivery.
- Save the photo to a Drive folder named by order number only if you need it for a repeat order. Otherwise the chat is enough.

## When a real upload is the right choice

Google's file upload is still good when the people uploading already have Google accounts and you want files in Drive automatically: staff submitting receipts, a school collecting documents from parents who use Gmail. The rule of thumb: if the person filling the form is a stranger arriving from social media, avoid anything that asks them to log in.

If you would rather skip forms entirely, the open-source [Telegram ordering bot sample](https://github.com/depo1405/telegram-order-bot) takes the order and the photo in the same chat, and the [duplicate order check](/blog/duplicate-orders-google-form-sheet-flag-telegram/) works well alongside this script.

Want this wired to your own form and sheet? The free demo covers exactly this setup, and you only pay after you approve it.
