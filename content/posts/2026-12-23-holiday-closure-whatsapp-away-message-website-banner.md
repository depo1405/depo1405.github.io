---
title: "Holiday Closure Notice for Small Businesses: WhatsApp Away Message and a Website Banner That Hides Itself"
description: Closing for the holidays? Set a scheduled WhatsApp Business away message and add a copy-paste website banner that appears and disappears on the dates you choose.
slug: holiday-closure-whatsapp-away-message-website-banner
date: 2026-12-23
lang: en
keywords: holiday closing notice small business, whatsapp business away message holiday, website closed banner snippet, bakery closed for holidays message, set holiday hours customers
---
Every year the same thing happens. You close for a few days, a customer messages at 9 p.m. asking if you can deliver tomorrow, gets no answer, and orders from someone else. The next morning you find three unanswered chats and a website that still says "Order now".

A closure notice does not need software. It needs three small things in the same place, set once: your WhatsApp reply, your website, and a short sentence you can paste anywhere. Here is how to do each, with a banner snippet you can copy.

## Step 1: Decide the four facts first

Write these down before touching any app. Every notice you publish will use them.

1. The last day you take orders (not the day you close; these differ for cakes and catering).
2. The first day you are back.
3. What happens to messages in between (answered on your return date, or someone checks once a day).
4. Where urgent requests should go, if anywhere.

Keep the dates in words, not only numbers: "closed from 24 December, back on Monday 29 December". Customers in different countries read 05/06 differently, and a weekday name removes doubt.

## Step 2: A scheduled WhatsApp Business away message

If you use the free WhatsApp Business app, the away message is built in. According to [WhatsApp's own help page on away messages](https://faq.whatsapp.com/2565868990219715), you go to the Tools tab, tap Away message, turn on "Send away message", edit the text, then choose a schedule: Always send, Custom schedule (only during the period you specify), or Outside of business hours (this one only works if you set business hours in your profile). You can also choose recipients, for example everyone, or only people not in your address book. The same page notes that your device needs an active internet connection to send away messages, so keep the phone online during the closure, or it will stay silent exactly when you need it.

For a holiday, pick Custom schedule and enter the closure dates. Then paste a message like this:

```
Hello, and thank you for writing to [Business name].
We are closed from [Wed 24 Dec] and will reply from [Mon 29 Dec].
Last day for orders: [Tue 23 Dec, 12:00].
Orders for after we reopen can be sent now; we will confirm them on [Mon 29 Dec].
```

Two details matter. First, give a return date, not "soon". Second, say what the customer can still do (send the order now), so they do not feel they must go elsewhere.

After you reopen, switch the away message off or change the schedule. A stale "we are closed" reply is worse than none.

## Step 3: Quick replies for the days after

When you return there will be a pile of chats. In the same app, [quick replies](https://faq.whatsapp.com/1791149784551042) let you save frequently used messages and insert them by typing a slash and a shortcut; WhatsApp's page lists a maximum of 50 stored quick replies. Save one called `/back`:

```
Thank you for your patience! We are open again. Please send: date needed, item, quantity, and delivery or pickup. We will confirm within the day.
```

## Step 4: A website banner that shows and hides itself

If your site is plain HTML (GitHub Pages, a simple site builder with a custom-code box, a Linktree-style page that allows HTML), paste this just after the opening `<body>` tag. It shows only between the two dates, so you do not have to remember to remove it.

```html
<div id="closure-banner" style="display:none;background:#fff3cd;color:#664d03;padding:12px 16px;text-align:center;font-family:sans-serif;border-bottom:1px solid #e0c97f">
  We are closed from 24 December and will reply from Monday 29 December.
  Last day for orders: 23 December.
</div>
<script>
(function () {
  var start = new Date("2026-12-23T12:00:00"); // banner appears
  var end   = new Date("2026-12-29T00:00:00"); // banner disappears
  var now = new Date();
  if (now >= start && now < end) {
    document.getElementById("closure-banner").style.display = "block";
  }
})();
</script>
```

The times use the visitor's own clock and timezone, which is fine for a notice that is shown for several days. Change the text and the two dates. Test it by temporarily setting `start` to yesterday and reloading; then set it back.

If your order button is a link, you can also change its text during the period. Add an `id` to the button and, inside the `if`, set `document.getElementById("order-btn").textContent = "Pre-order for 29 Dec";`. This keeps the sales path open while being honest about timing.

## Step 5: Do not forget the places people actually see

Customers often meet you somewhere other than your site. A quick list to go through:

- Instagram or Facebook: a pinned post or story with the same four facts.
- Google Business Profile: it has a place for special hours, so the listing shows the closure instead of "open". Check how your own dashboard words it, since the menu names change.
- Email signature or auto-reply: one line with the return date.
- Phone voicemail, if you use one.

Use the same wording everywhere. When a customer sees one date on Instagram and another on WhatsApp, they trust neither.

## A short checklist

- Facts written: last order day, return day, how messages are handled.
- WhatsApp away message set with Custom schedule, phone kept online.
- Banner pasted, tested with a past start date, then reset.
- Social posts and Google listing updated.
- Away message switched off on the day you return.

If you would like a closure setup that also collects pre-orders into a sheet and alerts you on Telegram, there is an open-source example of an order bot at [telegram-order-bot](https://github.com/depo1405/telegram-order-bot). And if orders are the part that overflows, the earlier post on [closing a form automatically at your daily limit](/blog/daily-order-limit-google-form-auto-close/) pairs well with the pre-order idea above.

I can set any of this up for you, so your next holiday takes ten minutes instead of an evening.
