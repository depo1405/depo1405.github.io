---
title: "Auto-Confirmation Emails for Google Form Bookings (Language Schools, Clinics, Caterers)"
description: Send customers an instant confirmation email after they fill your Google Form booking. Copy-paste Apps Script, quota check and fixes for the errors small businesses hit.
slug: google-form-booking-confirmation-email-apps-script
date: 2026-12-12
lang: en
keywords: google form confirmation email, auto reply google form booking, apps script send email form submit, language school registration form, clinic booking form confirmation, catering order form email
---
You built a Google Form for bookings, trial lessons or catering orders. People fill it in, and then... silence. The customer wonders whether it worked, and sends the same request again on WhatsApp. A confirmation email within seconds removes that doubt, and you can set it up for free in about 20 minutes.

This guide uses a short Google Apps Script attached to your form. It sends a personalised email the moment someone submits, and it stays inside Google's free limits if you respect a couple of rules covered below.

## What you need

- A Google Form that has an **email address** question (make it required).
- The Google Sheet linked to the form (Responses, then the green Sheets icon).
- About 20 minutes.

Questions in the form are matched by their exact title, so decide the names now. In this example: `Full name`, `Email`, `Service`, `Preferred date`, `Notes`.

## Step 1: Open the script editor

Open the linked Sheet, then **Extensions, Apps Script**. Delete the sample code and paste the script below.

## Step 2: The script

```javascript
const BUSINESS_NAME = 'Your Business Name';
const REPLY_TO = 'you@example.com';      // where customers' replies go
const SUPPORT_LINE = 'Reply to this email or message us on WhatsApp to change anything.';

function onFormSubmit(e) {
  const answers = e.namedValues;          // { 'Full name': ['Sara'], ... }
  const get = (k) => (answers[k] && answers[k][0] ? String(answers[k][0]).trim() : '');

  const name = get('Full name');
  const email = get('Email');
  const service = get('Service');
  const date = get('Preferred date');
  const notes = get('Notes');

  if (!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(email)) {
    Logger.log('Skipped: invalid email "' + email + '"');
    return;
  }
  if (MailApp.getRemainingDailyQuota() < 2) {
    Logger.log('Quota exhausted, not sending to ' + email);
    return;
  }

  const subject = 'We received your request: ' + service;
  const body =
    'Hello ' + (name || '') + ',\n\n' +
    'Thank you for contacting ' + BUSINESS_NAME + '. This is an automatic confirmation of what we received:\n\n' +
    '  Service: ' + service + '\n' +
    '  Preferred date: ' + date + '\n' +
    (notes ? '  Notes: ' + notes + '\n' : '') +
    '\nThis is a request, not a final booking. We will confirm the exact time personally within one working day.\n\n' +
    SUPPORT_LINE + '\n\n' + BUSINESS_NAME;

  MailApp.sendEmail({
    to: email,
    subject: subject,
    body: body,
    replyTo: REPLY_TO,
    name: BUSINESS_NAME
  });

  // Also alert yourself
  MailApp.sendEmail(REPLY_TO, 'New request from ' + name, service + ' / ' + date + ' / ' + email);
}
```

Two details matter here. First, the script says "this is a request, not a final booking" because a form cannot know whether the slot is free. Promising a slot you have not checked is how double bookings start. Second, `MailApp.getRemainingDailyQuota()` is checked before sending, so the script does not crash when the daily allowance is gone.

## Step 3: Add the trigger

1. In the Apps Script editor, click the clock icon (**Triggers**).
2. **Add Trigger**. Function: `onFormSubmit`. Event source: **From spreadsheet**. Event type: **On form submit**.
3. Save, and accept the permission screen. Google shows a warning for unverified scripts; that is normal for your own script. Choose Advanced, then continue.

Submit a test response with your own email. The confirmation should arrive within a few seconds. If nothing arrives, open **Executions** in the left menu and read the error.

## The limit you must know about

Google counts email **recipients**, not messages. According to [Google's Apps Script quotas page](https://developers.google.com/apps-script/guides/services/quotas), a consumer account (gmail.com) can send to 100 recipients per day with MailApp, and a Google Workspace account to 1,500 (the page marks these with an asterisk and says quotas can change). Our script sends two emails per submission (customer plus you), so on a free Gmail account that is roughly 50 submissions a day. For a small school or clinic that is usually plenty. For a busy catering season, remove the alert-to-yourself line, or use a Workspace account.

The same page lists 50 recipients per message, so never put your whole customer list in one `to` field.

## Things that go wrong

**"Cannot read properties of undefined" in Executions.** You are running `onFormSubmit` by pressing Run in the editor. It needs a real submission to fill `e`. Test by submitting the form instead.

**Question titles do not match.** `get('Email')` returns an empty string if the question is called "Your email". Copy the exact titles from the first row of the Sheet.

**Emails land in spam.** Keep the subject plain, no all-caps, no multiple exclamation marks, and do not paste large images. Ask customers to add your address to contacts in the form's confirmation message.

**The customer typed their email wrong.** Add a regular-expression validation to the Email question in Google Forms (Response validation, Regular expression, Matches). The script also skips clearly invalid addresses.

**It stopped working after months.** Open Triggers. If the account that owns the script changed password or revoked access, the trigger shows a failure. Re-authorise by running any function once from the editor.

## A message in the customer's language

If your customers speak Arabic, Turkish or Persian, add a "Language" dropdown to the form and choose the subject and body from an object:

```javascript
const TEXT = {
  English: { subject: 'We received your request', hello: 'Hello' },
  'العربية': { subject: 'استلمنا طلبك', hello: 'مرحباً' },
  'Türkçe': { subject: 'Talebinizi aldık', hello: 'Merhaba' }
};
const t = TEXT[get('Language')] || TEXT.English;
```

Then use `t.subject` and `t.hello` in place of the English strings. Test right-to-left text in your own inbox before going live.

## Next steps

Email is slow if the owner lives in Telegram. You can send yourself an instant message too; see [Google Form Orders to a Telegram Alert](/blog/google-form-orders-telegram-alert/), or for appointment reminders the day before, [Free Appointment Reminders From Google Sheets to Telegram](/blog/google-sheets-appointment-reminders-telegram/). If you outgrow forms and want a full chat-based ordering flow, the open-source [telegram-order-bot](https://github.com/depo1405/telegram-order-bot) is a starting point.

Prefer not to set this up yourself? I can do it for you, with a free demo first; details below.
