---
title: "Free Appointment Reminders From Google Sheets to Telegram (Salons, Clinics, Tutors)"
description: Cut no-shows with a free Google Sheet that messages clients on Telegram 24 hours before their appointment. Copy-paste Apps Script, sheet layout and a 30-minute setup.
slug: google-sheets-appointment-reminders-telegram
date: 2026-12-07
lang: en
keywords: appointment reminder google sheets telegram, reduce no-shows salon, clinic appointment reminder free, apps script telegram reminder, language school class reminder bot
---
A missed appointment is an empty chair you still pay for. Salons, small clinics, language tutors and nail studios all know the pattern: the client booked a week ago, forgot, and the slot can't be resold at the last minute. A reminder the day before fixes a lot of that, and you don't need a paid SMS platform to send one.

This guide builds a reminder system out of three free pieces: a Google Sheet that holds your appointments, a Telegram bot that sends the message, and a short Google Apps Script that runs by itself every hour on Google's servers. Setup takes about 30 minutes.

## Who this fits (and who it doesn't)

It fits you if your clients already use Telegram, which is common for diaspora communities, Turkey, and many Gulf and Central Asian customer bases. Telegram bots can only message a person who has pressed Start on your bot first, so you need that one-time step from each client. If most of your clients live on WhatsApp only, read [how a small bakery can take orders over WhatsApp](/blog/whatsapp-cake-orders-bakery/) first, since WhatsApp's business messaging has its own rules and costs.

## Step 1: Create the bot

1. In Telegram, open @BotFather and send `/newbot`. Choose a name and a username ending in `bot`.
2. Copy the token it gives you. Treat it like a password.
3. Put your bot link, `https://t.me/YOUR_BOT_USERNAME`, on your Instagram bio, booking page or business card.

## Step 2: Let clients register their chat

The bot needs each client's numeric chat ID. The simplest honest method: when someone presses Start, the bot replies asking for the phone number they used to book, and your script stores the match. Below, the script writes every new chat to a second sheet tab named `Chats` (columns: `chat_id`, `name`, `phone`), and you match the phone number to the appointment row.

## Step 3: The sheet layout

Make a Google Sheet with a tab called `Appointments` and these columns in row 1:

| A | B | C | D | E | F |
|---|---|---|---|---|---|
| name | phone | service | start | chat_id | reminded |

Put `start` in a real date-time format, for example `2026-12-10 15:30`. Leave `reminded` empty; the script fills it in so nobody gets two reminders.

Add a second tab called `Chats` with the headers `chat_id`, `name`, `phone`.

## Step 4: The script

In the sheet choose Extensions, then Apps Script, delete the sample code and paste this. Replace the token and set your own time zone in the project settings (the gear icon) so "tomorrow" means your tomorrow.

```javascript
const TOKEN = 'PASTE_BOT_TOKEN_HERE';
const HOURS_BEFORE = 24;      // send the reminder about this long before

function tg(method, payload) {
  const res = UrlFetchApp.fetch(
    'https://api.telegram.org/bot' + TOKEN + '/' + method,
    { method: 'post', contentType: 'application/json',
      payload: JSON.stringify(payload), muteHttpExceptions: true });
  return JSON.parse(res.getContentText());
}

// 1) Collect chats: run on a trigger every 5 minutes
function collectChats() {
  const sh = SpreadsheetApp.getActive().getSheetByName('Chats');
  const props = PropertiesService.getScriptProperties();
  const offset = Number(props.getProperty('offset') || 0);
  const r = tg('getUpdates', { offset: offset, timeout: 0 });
  if (!r.ok) return;
  const known = sh.getDataRange().getValues().map(x => String(x[0]));
  r.result.forEach(u => {
    props.setProperty('offset', String(u.update_id + 1));
    const m = u.message;
    if (!m) return;
    const id = String(m.chat.id);
    const text = (m.text || '').trim();
    if (text === '/start') {
      tg('sendMessage', { chat_id: id,
        text: 'Hello! Please reply with the phone number you booked with, so we can send your reminders.' });
    } else if (/^[+\d][\d\s-]{6,}$/.test(text)) {
      if (!known.includes(id)) sh.appendRow([id, m.from.first_name || '', "'" + text]);
      tg('sendMessage', { chat_id: id, text: 'Thank you, you are registered for reminders.' });
    }
  });
  linkChats();
}

// 2) Fill chat_id on appointment rows by matching phone digits
function linkChats() {
  const ss = SpreadsheetApp.getActive();
  const ap = ss.getSheetByName('Appointments');
  const chats = ss.getSheetByName('Chats').getDataRange().getValues().slice(1);
  const digits = s => String(s).replace(/\D/g, '');
  const rows = ap.getDataRange().getValues();
  for (let i = 1; i < rows.length; i++) {
    if (rows[i][4]) continue;
    const hit = chats.find(c => digits(c[2]) && digits(c[2]) === digits(rows[i][1]));
    if (hit) ap.getRange(i + 1, 5).setValue(hit[0]);
  }
}

// 3) Send reminders: run on an hourly trigger
function sendReminders() {
  const ap = SpreadsheetApp.getActive().getSheetByName('Appointments');
  const rows = ap.getDataRange().getValues();
  const now = new Date().getTime();
  for (let i = 1; i < rows.length; i++) {
    const [name, phone, service, start, chatId, reminded] = rows[i];
    if (!chatId || reminded || !(start instanceof Date)) continue;
    const hoursLeft = (start.getTime() - now) / 3600000;
    if (hoursLeft <= HOURS_BEFORE && hoursLeft > 2) {
      const when = Utilities.formatDate(start, Session.getScriptTimeZone(), 'EEE d MMM, HH:mm');
      const r = tg('sendMessage', { chat_id: String(chatId),
        text: 'Hi ' + name + ', a reminder of your ' + service + ' appointment on ' + when +
              '. Reply here if you need to change it.' });
      if (r.ok) ap.getRange(i + 1, 6).setValue(new Date());
    }
  }
}
```

The `reminded` column is the safety net: if the script runs late, a client still gets one message as long as the appointment is more than two hours away, and never two.

## Step 5: Turn on the triggers

1. In Apps Script click the clock icon (Triggers), then Add Trigger.
2. Choose `sendReminders`, time-driven, hour timer, every hour.
3. Add another for `collectChats`, time-driven, minutes timer, every 5 minutes.
4. Run each function once by hand and accept the permission prompts.

Test with a row for yourself: put your own phone number, set `start` a few hours ahead, press Start on the bot, send your number, and run `sendReminders`. You should get the message within seconds.

## Things that go wrong

- **Nothing arrives:** the client never pressed Start. Telegram refuses to message them. Check that `chat_id` is filled in column E.
- **Wrong hour:** the script time zone is not your local one. Fix it under Project Settings.
- **Phone numbers don't match:** one row has `+90 555...` and the other `0555...`. Keep one format, with the country code, everywhere.
- **Duplicate reminders:** don't clear the `reminded` column when you copy rows.

## Make it better

Once reminders work, the natural next steps are adding a "Confirm / Cancel" button so cancellations free the slot, and a morning message to you listing the day's bookings. The same Sheet approach powers the order alerts in [Google Form orders to Telegram](/blog/google-form-orders-telegram-alert/), and if you'd rather your clients book directly inside Telegram, the open-source [telegram-order-bot](https://github.com/depo1405/telegram-order-bot) shows one way to do it. For restaurants weighing the options, see [what a Telegram ordering bot costs](/blog/telegram-ordering-bot-restaurant-cost/).

If you'd like this set up for your own business, I can do it and send you a free demo first; details are below.
