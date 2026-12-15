---
title: "Language School Trial Lesson Form With Instant Telegram Alert"
description: Stop losing trial-lesson leads. A free Google Form, a Sheet and a short Apps Script that pings you on Telegram with a one-tap WhatsApp reply link.
slug: language-school-trial-lesson-form-telegram-whatsapp-reply
date: 2026-12-15
lang: en
keywords: language school trial lesson form, trial class sign up google form, telegram notification new student, whatsapp reply link, language school lead follow up, free class booking form
---
A person who asks for a trial lesson at a language school is usually comparing three or four schools at the same moment. The school that answers first, with a clear next step, tends to get the booking. The problem in small schools is rarely the teaching. It is that the request lands in an inbox, a DM or a form nobody opens until the evening.

This guide builds a small system that costs nothing: a trial-request form, a Google Sheet that keeps every lead, an instant Telegram message to the person who handles enrolments, and a prepared WhatsApp reply link so answering takes one tap. It works for English, Turkish, Arabic or any other language school, and for tutors who work alone.

## What you will have at the end

1. A Google Form with six questions.
2. A Sheet with every request plus a "status" column.
3. A Telegram message within seconds of each submission, showing the name, language, level, preferred time and phone.
4. In that message, a link that opens WhatsApp with a friendly reply already typed for that student.

## Step 1: Write the form

Keep it short. Every extra question loses people. Use exactly these, in this order:

- Full name (short answer, required)
- WhatsApp number with country code (short answer, required)
- Language you want to learn (dropdown: the languages you teach)
- Your level (dropdown: Beginner, Elementary, Intermediate, Advanced, Not sure)
- Best time for a trial (checkboxes: Weekday morning, Weekday evening, Weekend)
- Anything we should know? (paragraph, optional)

Ask for the phone number with country code, because the reply link in step 4 needs digits only. Add a line in the form description such as "We will message you on WhatsApp within a few hours." Only promise what you can keep.

In the form's Responses tab, click the green Sheets icon to link it to a new spreadsheet. Then add two columns at the far right of the response tab: `status` and `notified`.

## Step 2: Create a Telegram bot and find your chat id

Open Telegram, talk to @BotFather, send `/newbot`, and copy the token it gives you. Start a chat with your new bot and send it any message. Then open this address in a browser, replacing the token:

`https://api.telegram.org/bot<TOKEN>/getUpdates`

Find `"chat":{"id":123456789` in the answer. That number is your chat id. If you want the whole front-desk team to be alerted, create a Telegram group, add the bot, send a message in the group and repeat; group ids start with a minus sign.

## Step 3: Add the script

In the spreadsheet choose Extensions, then Apps Script, and paste this. Put your token and chat id at the top. The column names must match your form question titles; if you edit a question, edit the script as well.

```javascript
const TOKEN = 'PASTE_BOT_TOKEN';
const CHAT_ID = 'PASTE_CHAT_ID';
const SCHOOL = 'Your School Name';

function onFormSubmit(e) {
  const v = e.namedValues; // each value is an array
  const get = k => (v[k] && v[k][0] ? String(v[k][0]).trim() : '');

  const name = get('Full name');
  const phone = get('WhatsApp number with country code').replace(/\D/g, '');
  const lang = get('Language you want to learn');
  const level = get('Your level');
  const times = get('Best time for a trial');
  const note = get('Anything we should know?');

  const reply = 'Hello ' + name + ', this is ' + SCHOOL +
    '. Thanks for asking about a ' + lang + ' trial lesson. ' +
    'You mentioned: ' + times + '. Which day suits you best?';
  const waLink = 'https://wa.me/' + phone + '?text=' + encodeURIComponent(reply);

  const text = 'New trial request\n' +
    'Name: ' + name + '\n' +
    'Language: ' + lang + ' (' + level + ')\n' +
    'Time: ' + times + '\n' +
    (note ? 'Note: ' + note + '\n' : '') +
    'Reply on WhatsApp: ' + waLink;

  const res = UrlFetchApp.fetch('https://api.telegram.org/bot' + TOKEN + '/sendMessage', {
    method: 'post',
    contentType: 'application/json',
    payload: JSON.stringify({ chat_id: CHAT_ID, text: text, disable_web_page_preview: true }),
    muteHttpExceptions: true
  });

  const sheet = e.range.getSheet();
  const row = e.range.getRow();
  const headers = sheet.getRange(1, 1, 1, sheet.getLastColumn()).getValues()[0];
  const notifiedCol = headers.indexOf('notified') + 1;
  const statusCol = headers.indexOf('status') + 1;
  if (notifiedCol) sheet.getRange(row, notifiedCol).setValue(res.getResponseCode() === 200 ? 'yes' : 'FAILED');
  if (statusCol) sheet.getRange(row, statusCol).setValue('new');
}
```

Now click the clock icon (Triggers), add a trigger: function `onFormSubmit`, event source "From spreadsheet", event type "On form submit". Google will ask you to authorise the script the first time; this is normal because it sends a web request and edits your sheet.

## Step 4: Test it properly

Submit the form yourself with a real number, then check three things. The Telegram message arrived. The WhatsApp link opens a chat with the right person and the typed message. The `notified` column says `yes`. If it says `FAILED`, the usual causes are a wrong token, a chat id missing its minus sign for a group, or the bot never having received a first message from you.

A second test worth doing: put an apostrophe or an Arabic or Turkish name in the form. The script uses UTF-8 and `encodeURIComponent`, so characters like ş, ğ or Arabic letters should come through intact. If a phone number was typed with spaces or a plus sign, the `replace(/\D/g, '')` part removes them.

## Step 5: Use the status column

Telegram tells you; the Sheet remembers. Change `status` by hand as you go: new, contacted, trial booked, trial done, enrolled, not interested. Once a week, filter for `contacted` older than three days. Those are the leads worth one more message. Do not message anyone more than twice without a reply.

You can also colour-code the column with conditional formatting: red for `new` rows older than one day. It is a thirty-second job and it turns the sheet into a to-do list.

## Common problems

**Two people answer the same lead.** Agree that whoever replies types their name into `status` ("contacted - Sara"). In a group chat, react to the message with a thumbs-up when you take it.

**Alerts arrive at night.** Telegram lets you mute a chat for a schedule, so the bot does not wake anyone. The message waits and is still the first thing you see in the morning. That is already faster than an unread email.

**Spam submissions.** Google Forms has no captcha of its own. If you get junk, publish the form link only on your page or social bio rather than in ads, and delete the rows. For heavy spam, limit responses to one per signed-in user, at the cost of making students log in.

**Privacy.** The sheet holds names and phone numbers. Share it only with staff, never with "anyone with the link", and mention on the form what you use the number for. If your students are in the EU or UK, add a short consent line.

## When this is not enough

This setup handles requests well. It does not check teacher availability, take deposits, or send class reminders. For reminders, the same Sheet can drive a daily Telegram or WhatsApp list; see our guide to [appointment reminders from Google Sheets](/blog/google-sheets-appointment-reminders-telegram/). For a version of the same idea for orders, read [Google Form orders with a Telegram alert](/blog/google-form-orders-telegram-alert/), and the open-source [Telegram ordering bot sample](https://github.com/depo1405/telegram-order-bot) shows how a chat bot can collect details instead of a form.

If you would rather have this installed with your school's name, your languages and your reply wording, I can do it and show you a working demo first.
