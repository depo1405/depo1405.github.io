---
title: "رزرو میز رستوران با Google Form: پر شدن ظرفیت هر ساعت به‌صورت خودکار (اسکریپت آماده)"
description: فرم رزرو میز که ظرفیت هر ساعت را می‌شمارد، تعداد صندلی خالی را کنار گزینه نشان می‌دهد و ساعت پر را خودش از فرم حذف می‌کند. اسکریپت Apps Script کپی‌کردنی.
slug: restaurant-table-reservation-google-form-slot-capacity-fa
date: 2026-12-30
lang: fa
keywords: رزرو میز رستوران با گوگل فرم, ظرفیت ساعت رزرو گوگل فرم, جلوگیری از رزرو بیش از ظرفیت, Apps Script رزرو, فرم رزرو کافه و رستوران
---
رستوران کوچکی دارید که جمعه‌شب‌ها بیست صندلی دارد. فرم رزرو را در اینستاگرام گذاشته‌اید و ساعت ۲۰ سی نفر ثبت‌نام کرده‌اند. حالا باید به ده نفر زنگ بزنید و عذرخواهی کنید. مشکل از Google Form است: گزینه‌ها را می‌شود نوشت، ولی خود فرم نمی‌داند هر ساعت چند صندلی دارد. در این مطلب با یک اسکریپت کوتاه این را درست می‌کنیم: کنار هر ساعت تعداد صندلی خالی نوشته می‌شود و ساعتی که پر شد از فرم برداشته می‌شود. هزینه‌ای ندارد و سرور نمی‌خواهد.

یک نکته صادقانه: این روش برای رستوران‌های کوچک عالی است، ولی اگر دو نفر در یک ثانیه فرم را بفرستند، ممکن است هر دو جا بگیرند. برای همین در آخر یک پیام تأیید دستی هم پیشنهاد می‌دهیم.

## قدم ۱: فرم را بسازید

یک Google Form بسازید با این سؤال‌ها، دقیقاً با همین عنوان‌ها (اسکریپت با عنوان کار می‌کند):

- `Name` (پاسخ کوتاه)
- `Phone` (پاسخ کوتاه)
- `Party size` (کشویی یا چندگزینه‌ای: ۱ تا ۸)
- `Slot` (چندگزینه‌ای، اجباری)

برای `Slot` فعلاً ساعت‌ها را بنویسید، مثلاً `Fri 19:00`، `Fri 20:30`، `Sat 19:00`. فرم را به یک Google Sheet وصل کنید (برگه Responses → Link to Sheets).

## قدم ۲: ظرفیت هر ساعت

در همان Sheet از منوی Extensions گزینه Apps Script را باز کنید. ظرفیت هر ساعت را در بالای کد می‌نویسید، نه در شیت، تا کسی اشتباهاً پاکش نکند. نام ساعت‌ها باید با گزینه‌های فرم یکی باشد.

## قدم ۳: اسکریپت

کل محتوای `Code.gs` را با این کد عوض کنید. `FORM_ID` را از آدرس ویرایش فرم بردارید (بخش بین `/d/` و `/edit`).

```javascript
const FORM_ID = 'PASTE_FORM_ID_HERE';
const SHEET_NAME = 'Form Responses 1';

// ظرفیت هر ساعت (تعداد صندلی)
const CAPACITY = {
  'Fri 19:00': 20,
  'Fri 20:30': 20,
  'Sat 19:00': 24,
};

function updateSlots() {
  const sheet = SpreadsheetApp.getActive().getSheetByName(SHEET_NAME);
  const rows = sheet.getDataRange().getValues();
  const head = rows.shift();
  const iSlot = head.indexOf('Slot');
  const iSize = head.indexOf('Party size');
  if (iSlot < 0 || iSize < 0) throw new Error('Column Slot or Party size not found');

  // صندلی‌های رزروشده در هر ساعت
  const used = {};
  rows.forEach(r => {
    const slot = String(r[iSlot]).split(' (')[0].trim();
    const n = Number(r[iSize]) || 0;
    used[slot] = (used[slot] || 0) + n;
  });

  const form = FormApp.openById(FORM_ID);
  const item = form.getItems(FormApp.ItemType.MULTIPLE_CHOICE)
    .map(i => i.asMultipleChoiceItem())
    .find(i => i.getTitle() === 'Slot');
  if (!item) throw new Error('Question "Slot" not found');

  const choices = [];
  Object.keys(CAPACITY).forEach(slot => {
    const left = CAPACITY[slot] - (used[slot] || 0);
    if (left > 0) choices.push(item.createChoice(slot + ' (' + left + ' seats left)'));
  });

  if (choices.length === 0) {
    form.setAcceptingResponses(false);
    form.setCustomClosedFormMessage('All slots are full. Please message us for the next available time.');
    return;
  }
  form.setAcceptingResponses(true);
  item.setChoices(choices);
}
```

حالا از منوی Triggers (آیکن ساعت) یک تریگر بسازید: تابع `updateSlots`، منبع From spreadsheet، رویداد On form submit. یک بار هم تابع را دستی Run کنید و دسترسی‌ها را تأیید کنید. بعد از اولین اجرا، کنار هر ساعت «(20 seats left)» می‌بینید و هر رزرو که ثبت شود عدد کم می‌شود.

## چرا این روش کار می‌کند

اسکریپت هر بار کل شیت را می‌خواند و تعداد نفرات هر ساعت را جمع می‌زند، به‌جای اینکه یک عدد جداگانه نگه دارد. پس اگر ردیفی را دستی پاک کنید (لغو رزرو)، دفعه بعد صندلی آن خودکار برمی‌گردد. اگر نام ساعت در شیت با اسکریپت بخواند، حتی با پسوند «(… seats left)» هم درست شمرده می‌شود، چون با `split(' (')` پسوند را جدا می‌کنیم.

## خطاهای رایج

- **عنوان سؤال را عوض کردید:** اسکریپت خطای `Question "Slot" not found` می‌دهد. عنوان را به حالت اول برگردانید.
- **اسم برگه فارسی شده:** اگر زبان حساب گوگل فارسی است، اسم برگه پاسخ‌ها ممکن است «پاسخ‌های فرم ۱» باشد. `SHEET_NAME` را مطابق آن بنویسید.
- **مشتری یک ساعت پر را از قبل باز کرده بود:** گزینه‌ها فقط وقتی تازه می‌شوند که صفحه دوباره باز شود. در سناریوی نادر، بعد از ثبت، خودتان بررسی کنید که ظرفیت منفی نشده باشد.
- **نفرات بیشتر از صندلی خالی:** فرم نمی‌داند کسی ۸ نفره روی ساعتی با ۳ صندلی خالی ثبت می‌کند. ساده‌ترین راه: در توضیح سؤال بنویسید «اگر گروه شما از صندلی‌های خالی بیشتر است، پیام بدهید». یا ستونی در شیت بگذارید که اگر `Party size` از باقی‌مانده بیشتر بود قرمز شود.

## قدم ۴: پیام تأیید

برای اینکه مشتری مطمئن باشد، بعد از ثبت یک پیام کوتاه از واتس‌اپ یا تلگرام بفرستید. قالب پیشنهادی:

```
سلام {Name}، رزرو شما برای {Slot} ({Party size} نفر) ثبت شد.
اگر برنامه‌تان عوض شد لطفاً تا ۳ ساعت قبل خبر بدهید.
```

اگر می‌خواهید این پیام و اعلان رزرو جدید خودکار برای شما در تلگرام بیاید، نمونه‌اش در [مطلب هشدار سفارش با Google Form و تلگرام](/blog/google-form-orders-telegram-alert/) هست. برای بستن فرم بعد از رسیدن به سقف کل روز، به [مطلب محدودیت سفارش روزانه](/blog/daily-order-limit-google-form-auto-close/) نگاه کنید. نمونه ربات تلگرام متن‌باز رزرو و سفارش هم در [GitHub](https://github.com/depo1405/telegram-order-bot) هست.

## جمع‌بندی

با یک فرم، یک شیت و حدود ۴۰ خط کد، رزرو بیش از ظرفیت را تقریباً حذف می‌کنید و دیگر لازم نیست شب جمعه به مشتری‌ها زنگ بزنید. اگر نصب اسکریپت یا تنظیم تریگر برایتان سخت بود، می‌توانم برایتان راه‌اندازی کنم؛ جزئیاتش در کادر پایین همین صفحه آمده است.
