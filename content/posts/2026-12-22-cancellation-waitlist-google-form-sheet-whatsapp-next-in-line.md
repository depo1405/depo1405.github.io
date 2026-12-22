---
title: "Cancellation Waitlist for Salons and Bakeries: Google Form + Sheet + WhatsApp"
description: Fill cancelled slots instead of losing them. A free waitlist with Google Form, a Status column and a small Apps Script that gives you the next person's WhatsApp link.
slug: cancellation-waitlist-google-form-sheet-whatsapp-next-in-line
date: 2026-12-22
lang: en
keywords: salon cancellation waitlist, google form waitlist, fill cancelled appointments, bakery fully booked waiting list, apps script waitlist whatsapp
---
A client cancels at 9 a.m. for a 2 p.m. slot. Three people asked last week whether you had anything earlier. Nobody connects the two, and the chair stays empty. That is the whole problem a waitlist solves, and you do not need paid software to start one.

The honest limit first. A guide on [Google Forms waitlists](https://gformsapp.com/how-to-use-google-forms-for-a-waitlist.html) puts it clearly: a form can collect a waitlist but cannot run one. Google documents no queue position, no "waiting" state, no automatic promotion of the next person and no "a place opened" notification to responders. So the form is only the door. The list, the order and the message are yours, and that is exactly what we will build in small pieces.

## What you will have at the end

- A short form: "Join the waitlist".
- A Google Sheet that sorts people by who asked first and has a Status column.
- A menu button in the sheet: "Next in line". It finds the first person still waiting for the service you choose and shows a ready WhatsApp link with the message already typed.
- You stay in control. Nothing is sent to a customer without your tap.

## Step 1: The form (keep it short)

Ask only what you will use:

1. Name
2. Service wanted (dropdown with your real services, plus "Any")
3. WhatsApp number with country code, for example 9715XXXXXXXX or 905XXXXXXXXX. Numbers only.
4. Days or times that suit them (short answer)
5. A checkbox: "I understand joining the list does not guarantee a spot."

Link the form to a sheet (Responses tab, Link to Sheets). Write the confirmation message as something you can keep for everyone: "You are on the list. If a place opens we will message you on WhatsApp." Do not promise a position, because the form cannot show one.

## Step 2: Prepare the sheet

Your responses sheet will have Timestamp in column A, then your questions. Assume this layout (adjust the numbers in the script if yours differs):

- A Timestamp
- B Name
- C Service
- D WhatsApp
- E Times that suit them
- F Consent checkbox
- G Status (you add this header: Waiting, Offered, Booked, Withdrawn)

Leave Status empty for new rows. The script treats an empty Status as Waiting. Order is always by the Timestamp, which is the only ordering that matters for fairness.

## Step 3: The script

In the sheet choose Extensions, then Apps Script, and paste:

```javascript
const SHEET_NAME = 'Form responses 1'; // check your tab name
const COL = { TS: 1, NAME: 2, SERVICE: 3, PHONE: 4, TIMES: 5, STATUS: 7 };
const BUSINESS = 'Rose Studio';       // your business name

function onOpen() {
  SpreadsheetApp.getUi()
    .createMenu('Waitlist')
    .addItem('Next in line...', 'nextInLine')
    .addToUi();
}

function nextInLine() {
  const ui = SpreadsheetApp.getUi();
  const service = ui.prompt('Which service opened up? (type it exactly, or Any)').getResponseText().trim();
  const slot = ui.prompt('Which day and time is free? (for example: Thursday 14:00)').getResponseText().trim();
  if (!service || !slot) return;

  const sheet = SpreadsheetApp.getActive().getSheetByName(SHEET_NAME);
  const last = sheet.getLastRow();
  if (last < 2) { ui.alert('The list is empty.'); return; }

  const rows = sheet.getRange(2, 1, last - 1, 7).getValues();
  const waiting = [];
  rows.forEach(function (r, i) {
    const status = String(r[COL.STATUS - 1]).trim().toLowerCase();
    const wants = String(r[COL.SERVICE - 1]).trim().toLowerCase();
    const match = wants === service.toLowerCase() || wants === 'any' || service.toLowerCase() === 'any';
    if ((status === '' || status === 'waiting') && match && r[COL.TS - 1] instanceof Date) {
      waiting.push({ row: i + 2, ts: r[COL.TS - 1], name: r[COL.NAME - 1], phone: String(r[COL.PHONE - 1]).replace(/\D/g, '') });
    }
  });

  if (!waiting.length) { ui.alert('Nobody is waiting for this service.'); return; }
  waiting.sort(function (a, b) { return a.ts - b.ts; });
  const p = waiting[0];

  const text = 'Hi ' + p.name + ', this is ' + BUSINESS + '. A place just opened: ' + slot +
    '. Would you like it? Please reply within 1 hour and it is yours.';
  const link = 'https://wa.me/' + p.phone + '?text=' + encodeURIComponent(text);

  sheet.getRange(p.row, COL.STATUS).setValue('Offered');
  ui.alert('Next in line: ' + p.name + ' (row ' + p.row + ')\n\nOpen this link and press send:\n' + link +
    '\n\nStatus was set to Offered. If they say no, change it back to Waiting (they keep their place) or to Withdrawn.');
}
```

The first time you run it from the new "Waitlist" menu, Google asks you to authorise the script on your own account. That is normal for a script you pasted yourself. Reload the sheet if the menu does not appear.

Why it works this way:

- It sorts by Timestamp every time instead of trusting row order. Google does not document the row order of the linked sheet, so sorting yourself is the safe choice.
- A person is marked Offered immediately, so two staff members never offer the same slot to the same person.
- The link uses the standard `wa.me` format with the message URL-encoded. If it opens WhatsApp Web or the phone app, you only press send.

## Step 4: A clear rule for offers

A waitlist loses trust when offers hang forever. Pick one rule and write it in the message, as the script does: "reply within 1 hour". If the slot is today, make it 30 minutes. When the time passes with no answer, set that row to Waiting again or Withdrawn and run Next in line again. It takes ten seconds.

## Step 5: Tell customers the list exists

The list only fills if people know about it.

- When you are fully booked, put the form link in your WhatsApp auto-reply or Instagram bio. If you also use a link page, see [how to build a simple link page for orders](/blog/instagram-bio-link-sayfasi-whatsapp-siparis/).
- When someone asks "do you have anything earlier?", send the form link instead of "no". That one habit does most of the work.
- For a bakery at peak season, point the closed order form to the waitlist. If you cap orders, [this auto-close script](/blog/daily-order-limit-google-form-auto-close/) shows the closed state, and the waitlist catches the people it turns away.

## Step 6: Keep it clean and respectful

- Collect only name, service, WhatsApp number and a time preference. Do not keep the sheet forever: delete rows for finished weeks.
- Only message people who joined the list, and only about the place they asked for. Do not add them to promotions.
- Share the sheet with as few staff as possible. It contains phone numbers.

## When this is enough, and when it is not

For a salon with a handful of cancellations a week, a bakery with a holiday rush, a clinic that wants to fill same-day gaps or a language school with full classes, the sheet is plenty. You will see the limit when several staff need to work the list at the same time, when you want customers to pick their own slot, or when you want the message sent automatically after a cancellation. At that point a Telegram or WhatsApp bot that watches your calendar is the better tool. A [free open-source Telegram booking bot sample](https://github.com/depo1405/telegram-order-bot) shows how the order and booking side can work, and the reminder side is covered in [the appointment reminder post](/blog/google-sheets-appointment-reminders-telegram/).

If you would rather not paste scripts yourself, I can set this up for your business with your services, your wording and your language, and test it with you before you pay anything. Details are in the box below.
