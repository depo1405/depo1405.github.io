---
title: "Free Digital Stamp Card for Bakeries and Salons: Google Form + Telegram"
description: Replace paper punch cards with a QR code, a Google Form and a short Apps Script that counts visits per phone number and tells you on Telegram when a reward is due.
slug: google-form-stamp-card-loyalty-bakery-salon-telegram
date: 2026-12-26
lang: en
keywords: digital stamp card google form, loyalty card google sheet, bakery loyalty program free, salon loyalty card qr code, apps script count visits telegram
---
Paper stamp cards get lost in wallets, and a friendly cashier can stamp one twice. A small bakery, café or salon does not need a loyalty app to fix this. A QR code, a Google Form and one short script are enough, and you keep the customer list yourself.

This is the same idea described in [QuickQRC's guide to QR loyalty programs](https://quickqrc.com/knowledge/qr-code-loyalty-program): each scan is one form response, and the sheet counts them. That guide also notes that Google Forms does not stop the same person submitting twice, so the checks below matter. Here is a version you can finish in an afternoon, with a Telegram message to you when a customer has earned the reward.

## The flow

1. The customer pays. Your staff then show a card with the QR code (do not leave it on the counter, see the abuse section).
2. The customer scans, types their phone number and sends the form.
3. The script counts how many valid stamps that number has since the last reward.
4. When the count reaches your goal, you get a Telegram message and the row is marked `REWARD`.

## Step 1: the form

Create a Google Form called "Rewards Club" with these questions:

- Phone number (short answer, required). Add the hint "Example: 0501234567".
- Today's word (short answer, required). You change this word each morning and write it on a card behind the register.
- A separate checkbox: "Send me offers on WhatsApp" (optional, unticked by default). Keep marketing permission separate from the stamp itself, and check the rules for your country before you message anyone.

Link the form to a Sheet. Add three columns at the end of the response tab: `Status`, `Stamps`, and `Note`. Create a second tab named `Settings` with these values in column B: B1 = today's word, B2 = stamps needed for a reward (for example 8), B3 = minimum hours between stamps (for example 4).

Pick the goal number yourself. There is no benchmark that fits every shop; choose a number a regular customer reaches in a few weeks, then adjust after a month.

## Step 2: the script

Open Extensions, then Apps Script, paste this, and save. Set your Telegram token and chat id in Project Settings, Script properties, as `BOT_TOKEN` and `CHAT_ID` (never paste them into the code). If you do not have a bot yet, create one with @BotFather and send it any message first.

```javascript
const HEADERS = { time: 0, phone: 1, word: 2, status: 4, stamps: 5, note: 6 }; // 0-based columns

function normalize_(v) {
  const d = String(v || '').replace(/\D/g, '').replace(/^0+/, '');
  return d.slice(-9); // compare the last 9 digits
}

function tg_(text) {
  const p = PropertiesService.getScriptProperties();
  UrlFetchApp.fetch('https://api.telegram.org/bot' + p.getProperty('BOT_TOKEN') + '/sendMessage', {
    method: 'post',
    payload: { chat_id: p.getProperty('CHAT_ID'), text: text },
    muteHttpExceptions: true
  });
}

function onFormSubmit(e) {
  const sheet = e.range.getSheet();
  const row = e.range.getRow();
  const settings = sheet.getParent().getSheetByName('Settings');
  const todayWord = String(settings.getRange('B1').getValue()).trim().toLowerCase();
  const goal = Number(settings.getRange('B2').getValue()) || 8;
  const minHours = Number(settings.getRange('B3').getValue()) || 4;

  const data = sheet.getDataRange().getValues();
  const cur = data[row - 1];
  const phone = normalize_(cur[HEADERS.phone]);
  const when = new Date(cur[HEADERS.time]).getTime();

  const setCell = (col, val) => sheet.getRange(row, col + 1).setValue(val);

  if (String(cur[HEADERS.word]).trim().toLowerCase() !== todayWord) {
    setCell(HEADERS.status, 'REJECTED');
    setCell(HEADERS.note, 'wrong daily word');
    return;
  }

  let stamps = 0;
  let lastValid = 0;
  for (let i = 1; i < row - 1; i++) {
    const r = data[i];
    if (normalize_(r[HEADERS.phone]) !== phone) continue;
    if (r[HEADERS.status] === 'REWARD') { stamps = 0; lastValid = 0; continue; } // new cycle
    if (r[HEADERS.status] === 'OK') {
      stamps++;
      lastValid = new Date(r[HEADERS.time]).getTime();
    }
  }

  if (lastValid && when - lastValid < minHours * 3600 * 1000) {
    setCell(HEADERS.status, 'REJECTED');
    setCell(HEADERS.note, 'too soon after last stamp');
    return;
  }

  stamps++;
  setCell(HEADERS.stamps, stamps);
  if (stamps >= goal) {
    setCell(HEADERS.status, 'REWARD');
    setCell(HEADERS.note, 'give reward, cycle restarts');
    tg_('Reward due: ' + cur[HEADERS.phone] + ' reached ' + goal + ' stamps (row ' + row + ').');
  } else {
    setCell(HEADERS.status, 'OK');
  }
}
```

Then open the clock icon (Triggers), add a trigger for `onFormSubmit`, event source "From spreadsheet", event type "On form submit". Approve the permissions once.

If your form has the questions in a different order, change the numbers in `HEADERS`. Column A is the timestamp, B the phone, C the word, D the marketing checkbox, E `Status`, F `Stamps`, G `Note`.

## Step 3: print the QR code

Copy the form's public link (Send, then the link icon) and paste it into any free QR generator. Print it on a small card, not a poster.

## Stopping fake stamps

Anyone can photograph a QR code that sits on the counter and submit from home. The script above uses two cheap controls, both recommended in the QuickQRC guide linked earlier: a daily word that is only posted at the shop, and a minimum gap between stamps. Also keep the card with staff and show it only after payment. None of this is perfect, and a customer can still tell a friend the word, so glance at the `REJECTED` rows now and then.

## Check it before you print

- Submit the form yourself five times with the right word and a short gap. Set `Settings!B3` to 0 for the test and put it back afterwards.
- Submit once with a wrong word and confirm it says `REJECTED`.
- Set the goal to 2 and confirm you receive the Telegram message, and that the next stamp starts again at 1.
- Open the form on two phones, one Android and one iPhone, to be sure the QR code works on both.

## Be careful with phone numbers

A phone list is personal data. Ask for the minimum (just the number), say on the card what you will use it for, and only send offers to people who ticked the box. If you serve customers in the EU, UK or elsewhere with data protection rules, ask someone qualified what applies to you. This post is a setup guide, not legal advice.

## Where this stops working

A Google Form is fine for a few hundred regulars. If you want customers to see their stamp count on their own phone, or you run several branches, you need a small bot or a proper loyalty system. The same Sheet can feed it, so nothing you built here is wasted. My [Telegram order bot sample](https://github.com/depo1405/telegram-order-bot) shows how a bot can answer "how many stamps do I have?" from a sheet, and the earlier posts on [duplicate orders](/blog/duplicate-orders-google-form-sheet-flag-telegram/) and [low-rating alerts](/blog/low-rating-feedback-alert-telegram-google-form/) use the same Form, Sheet and Telegram pattern, so you can combine them.

If you would rather have this built and tested for your shop, I can set it up and show you a working demo first; details are in the box below.
