---
title: "Take Cake Orders on WhatsApp Without Missing Any (Bakery Guide)"
description: Stop losing cake orders in WhatsApp chats: an order brief, quick replies, labels, a read-back message and a Google Sheet that reminds you the day before.
slug: whatsapp-cake-orders-bakery
date: 2026-12-05
lang: en
keywords: take cake orders on WhatsApp, WhatsApp cake order form, bakery WhatsApp orders Dubai, WhatsApp Business quick replies bakery
---
If you run a bakery or bake from home, WhatsApp is probably where most of your cake orders start. In Dubai and the rest of the UAE that is almost a given: customers send a photo of the cake they saw on Instagram, a voice note about the date, and a question about eggless sponge two days later. The order arrives in fragments, and the busiest weeks (Eid, Ramadan iftars, school-term birthdays) are exactly when a fragment gets lost.

The good news: you do not need an app or a monthly platform to fix this. The free WhatsApp Business app, one link and one spreadsheet get you most of the way. Here is the setup, step by step.

## Why cake orders go missing on WhatsApp

A coffee order is done in two messages. A custom cake is not. The details arrive over hours or days, some of them change, and nothing in the chat says which version is final. Three things usually go wrong:

- **The brief is incomplete.** You start baking and realise nobody confirmed the wording on top, or whether it is pick-up or delivery to Jumeirah.
- **The chat scrolls away.** A new enquiry pushes the half-finished order down, and you forget to reply.
- **The date lives only in your head.** There is no list of "what is due tomorrow", so you scroll through every chat the night before.

Each step below closes one of these gaps.

## Step 1: Decide your order brief once

Write down the facts you need before you can quote. For most cake orders that is:

1. Occasion and date, plus pick-up or delivery time
2. Pick-up or delivery (and the area, if you deliver)
3. Size or number of servings
4. Sponge and filling flavour
5. Design: a reference photo is ideal
6. The exact wording on the cake (spelling matters)
7. Allergies or dietary needs (eggless, nut-free, gluten-free)
8. Budget, so you can suggest the right size

Keep it to these. Every extra question is a reason for someone to stop replying.

## Step 2: Turn the brief into a quick reply

In WhatsApp Business, go to **Settings → Business tools → Quick replies → Add**. Give it the shortcut `/cake` and paste a message like this:

```text
Thanks for thinking of us! To quote your cake, please reply with:
1) Date + time you need it
2) Pick-up or delivery (which area?)
3) Number of people
4) Flavour
5) A photo of the design you like
6) Exact text on the cake
7) Any allergies?
```

Now, when an enquiry arrives, you type `/cake` and send. Customers answer in one message instead of six. Add a second quick reply, `/deposit`, with your deposit terms and how to pay.

While you are in Business tools, switch on the **Away message** for outside your opening hours ("We reply from 9am. Send your cake details with /cake questions and we will quote first thing"). Nobody gets ignored overnight.

## Step 3: Use labels as your order board

Labels are the cheapest order-management system there is. Create these (Chats → long-press a chat → Label):

- **New enquiry**: brief not complete yet
- **Quoted**: price sent, waiting for a yes
- **Deposit paid**: confirmed, goes on the calendar
- **Ready**: baked, waiting for pick-up or delivery

At the end of each day, open the *New enquiry* and *Quoted* labels. Anything there older than a day gets a short nudge. This single habit is what stops orders from quietly disappearing.

## Step 4: Send a read-back before you bake

When the brief is complete, send the whole order back in one message and ask for a "yes":

```text
Order summary – please check carefully:
Date: Sat 14 Dec, pick-up 4:00 pm
Cake: 1.5 kg chocolate, salted caramel filling
Design: white drip, gold "21" topper (your photo)
Text: "Happy 21st Layla"
Allergies: none
Price: 320 AED, deposit 160 AED
Reply YES to confirm. Changes possible until Wed 11 Dec.
```

That message is now the order. You bake from it, not from forty messages above it. The "changes until" date protects you from last-minute redesigns.

## Step 5: Put a pre-filled order link on Instagram and your website

WhatsApp supports links that open a chat with your number and a message already typed. The format is `https://wa.me/<number>?text=<message>`, with the number in international format and no `+`, spaces or zeros in front. For example, a UAE number 050 123 4567 becomes `971501234567`.

Better still, a tiny form on your website can build that message from the customer's answers, so the first message you receive is a complete brief:

```html
<form id="cake">
  <input name="date" type="date" required>
  <input name="people" type="number" min="1" placeholder="People" required>
  <input name="flavour" placeholder="Flavour" required>
  <input name="text" placeholder="Text on the cake">
  <input name="allergies" placeholder="Allergies (or none)">
  <button>Send on WhatsApp</button>
</form>
<script>
document.getElementById('cake').addEventListener('submit', function (ev) {
  ev.preventDefault();
  var f = new FormData(this), lines = ['New cake order'];
  f.forEach(function (v, k) { lines.push(k + ': ' + v); });
  var url = 'https://wa.me/971501234567?text=' + encodeURIComponent(lines.join('\n'));
  window.location.href = url;
});
</script>
```

Replace the number with yours. The customer still presses send from their own WhatsApp, so it costs you nothing and works with the free app.

## Step 6: Log confirmed orders in a Google Sheet that reminds you

Once a deposit is paid, add one row to a Google Sheet with the columns **Date, Time, Customer, Phone, Cake, Text, Allergies, Paid, Balance**. Then let the sheet email you tomorrow's orders every evening. Open the sheet, choose **Extensions → Apps Script**, and paste:

```javascript
function emailTomorrowsOrders() {
  var sheet = SpreadsheetApp.getActive().getSheetByName('Orders');
  var rows = sheet.getDataRange().getValues().slice(1); // skip header
  var t = new Date(); t.setDate(t.getDate() + 1);
  var key = Utilities.formatDate(t, Session.getScriptTimeZone(), 'yyyy-MM-dd');
  var due = rows.filter(function (r) {
    return r[0] && Utilities.formatDate(new Date(r[0]), Session.getScriptTimeZone(), 'yyyy-MM-dd') === key;
  });
  if (!due.length) return;
  var body = due.map(function (r) {
    return r[1] + ' – ' + r[2] + ' (' + r[3] + '): ' + r[4] + ' | "' + r[5] + '" | allergies: ' + r[6];
  }).join('\n');
  MailApp.sendEmail(Session.getActiveUser().getEmail(), 'Cakes due tomorrow (' + due.length + ')', body);
}
```

Name the tab `Orders`, then go to **Triggers → Add trigger**, pick `emailTomorrowsOrders`, "Time-driven", "Day timer", 6–7 pm. Every evening you get one email with everything due the next day, including allergies and the exact text. Set the spreadsheet time zone (File → Settings) to Dubai so "tomorrow" means your tomorrow.

## When to go further: a real ordering bot

The setup above is enough for a handful of orders a day. Consider a proper bot when you notice any of these:

- You spend more than an hour a day answering "what flavours do you have?" and "how much is 2 kg?"
- Two people answer the same WhatsApp and orders get answered twice, or not at all.
- You want a reminder message to go to the customer automatically the day before pick-up.

A bot can show your menu and prices, collect the brief in order, add the confirmed order to your sheet and send reminders, while you only press **Accept**. On WhatsApp that usually means the WhatsApp Business Platform (Cloud API) instead of the free app, and Meta charges for some message types, so check current rates for the UAE before you decide. Telegram bots have no per-message fee, which is why some bakeries use Telegram for regulars and keep WhatsApp for first contact.

## Quick checklist

- [ ] One order brief, saved as a `/cake` quick reply
- [ ] Away message switched on
- [ ] Four labels, checked every evening
- [ ] Read-back message with a "changes until" date
- [ ] wa.me order link on Instagram and your site
- [ ] Orders sheet that emails you tomorrow's cakes

Do these six things this week and you will stop finding half-answered cake orders at the bottom of your chats.

## Keep going

- Make the order link in your bio: [WhatsApp click-to-chat link with a pre-filled message](/blog/whatsapp-click-to-chat-link-small-business/).
- Stop overselling a busy day: [auto-close your form at a daily limit](/blog/daily-order-limit-google-form-auto-close/).
- Catch double submissions: [flag duplicate orders by phone number](/blog/duplicate-orders-google-form-sheet-flag-telegram/).
- Know which flyer or table brings orders: [QR codes that open your Telegram bot with a label](/blog/qr-code-table-number-telegram-bot-deep-link/).
