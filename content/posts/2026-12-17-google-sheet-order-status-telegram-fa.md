---
title: "پیام خودکار وضعیت سفارش به مشتری از Google Sheet با تلگرام (بدون سرور)"
description: وقتی ستون «وضعیت» در شیت را به «آماده» تغییر می‌دهید، مشتری در تلگرام پیام می‌گیرد. اسکریپت آماده Apps Script، تریگر درست و نکات جلوگیری از پیام تکراری.
slug: google-sheet-order-status-telegram-fa
date: 2026-12-17
lang: fa
keywords: اطلاع رسانی وضعیت سفارش تلگرام, ارسال پیام خودکار از گوگل شیت, ربات تلگرام قنادی, Apps Script تلگرام, پیام آماده بودن سفارش
---
خیلی از قنادی‌ها، کترینگ‌ها و فروشگاه‌های کوچک سفارش‌ها را در یک Google Sheet نگه می‌دارند. وقتی سفارش آماده می‌شود، یک نفر باید شماره را پیدا کند، پیام بنویسد و بفرستد. در شلوغی، این کار یا دیر انجام می‌شود یا فراموش می‌شود. در این مطلب کاری می‌کنیم که با عوض کردن یک خانه در شیت، پیام «سفارش شما آماده است» خودکار برای مشتری در تلگرام برود. سرور لازم نیست و هزینه‌ای ندارد.

## چه چیزی لازم است

- یک Google Sheet سفارش‌ها
- یک ربات تلگرام (با [@BotFather](https://t.me/botfather) و دستور `/newbot` ساخته می‌شود؛ مراحل را در [این راهنما](/blog/telegram-bot-order-alert-fa/) قدم‌به‌قدم نوشته‌ایم)
- `chat_id` مشتری، چون ربات فقط به کسی می‌تواند پیام بدهد که قبلاً با آن گفتگو کرده است

نکته مهم: مشتری باید یک بار ربات را باز کند و Start بزند. بدون این، تلگرام اجازه پیام دادن ربات به او را نمی‌دهد. راه ساده این است که در فرم سفارش یا روی رسید، لینک ربات را بگذارید و بنویسید «برای اطلاع از آماده شدن سفارش، ربات را Start کنید». ثبت chat_id مشتری‌ها را در [مطلب یادآوری نوبت](/blog/google-sheets-appointment-reminders-telegram/) توضیح داده‌ایم.

## قدم ۱: ساختار شیت

یک تب به نام `Orders` بسازید و در ردیف اول این ستون‌ها را بنویسید:

| A | B | C | D | E |
|---|---|---|---|---|
| name | chat_id | order | status | notified |

ستون `status` را با Data validation به یک منوی کشویی تبدیل کنید با گزینه‌های `Received`، `Preparing`، `Ready`. ستون `notified` را خالی بگذارید؛ اسکریپت آن را پر می‌کند تا یک وضعیت دو بار ارسال نشود.

## قدم ۲: اسکریپت

در شیت از منوی Extensions گزینه Apps Script را باز کنید، کد نمونه را پاک کنید و این را بچسبانید. به جای توکن، توکن ربات خودتان را بگذارید.

```javascript
const TOKEN = 'PASTE_BOT_TOKEN_HERE';

const MESSAGES = {
  Preparing: 'سلام {name}، سفارش شما ({order}) در حال آماده‌سازی است.',
  Ready: 'سلام {name}، سفارش شما ({order}) آماده تحویل است. منتظر شما هستیم.'
};

function sendTelegram(chatId, text) {
  const res = UrlFetchApp.fetch(
    'https://api.telegram.org/bot' + TOKEN + '/sendMessage',
    {
      method: 'post',
      contentType: 'application/json',
      payload: JSON.stringify({ chat_id: chatId, text: text }),
      muteHttpExceptions: true
    });
  return JSON.parse(res.getContentText());
}

// Installable "On edit" trigger
function onStatusEdit(e) {
  const sh = e.range.getSheet();
  if (sh.getName() !== 'Orders') return;
  if (e.range.getColumn() !== 4) return;      // column D = status
  const row = e.range.getRow();
  if (row < 2) return;

  const status = String(e.value || '').trim();
  const template = MESSAGES[status];
  if (!template) return;

  const [name, chatId, order, , notified] =
    sh.getRange(row, 1, 1, 5).getValues()[0];
  if (!chatId) return;
  if (notified === status) return;            // already sent this status

  const text = template.replace('{name}', name).replace('{order}', order);
  const r = sendTelegram(String(chatId), text);
  sh.getRange(row, 5).setValue(r.ok ? status : 'ERROR: ' + r.description);
}
```

اگر ستون‌هایتان ترتیب دیگری دارد، فقط عدد `4` و ترتیب متغیرها را عوض کنید. متن پیام‌ها را هم به هر زبانی که مشتری‌هایتان دارند می‌توانید تغییر دهید.

## قدم ۳: تریگر نصبی (مهم‌ترین قدم)

تابع ساده `onEdit` اجازه فراخوانی سرویس‌های نیازمند مجوز مثل `UrlFetchApp` را ندارد. طبق [مستندات Google](https://developers.google.com/apps-script/guides/triggers/installable) تریگرهای نصبی می‌توانند سرویس‌هایی را صدا بزنند که مجوز می‌خواهند. به همین دلیل تابع را `onStatusEdit` نام‌گذاری کردیم، نه `onEdit`، و تریگر را دستی می‌سازیم:

1. در ستون سمت چپ ویرایشگر روی Triggers کلیک کنید.
2. پایین سمت راست Add Trigger را بزنید.
3. تابع را `onStatusEdit` انتخاب کنید، منبع رویداد را From spreadsheet و نوع رویداد را On edit بگذارید.
4. Save را بزنید و مجوزهای خواسته‌شده را تأیید کنید.

همان مستندات یک محدودیت را هم می‌گوید: اجرای اسکریپت یا درخواست API باعث اجرای تریگر نمی‌شود. یعنی اگر وضعیت را با خود اسکریپت یا یک ابزار دیگر تغییر دهید، پیام نمی‌رود؛ تغییر باید دستی در شیت انجام شود. همچنین تریگر نصبی با حساب کسی اجرا می‌شود که آن را ساخته است.

## قدم ۴: آزمایش

یک ردیف تستی با chat_id خودتان بنویسید، وضعیت را روی `Ready` بگذارید و چند ثانیه صبر کنید. پیام باید در تلگرام شما بیاید و ستون `notified` برابر `Ready` شود. اگر خطا دیدید، همان متن در ستون E نوشته می‌شود. دو دلیل رایج: توکن اشتباه، یا مشتری هنوز ربات را Start نکرده است.

## نکته‌های واقعی برای استفاده روزانه

- محدودیت تلگرام: طبق [سوالات متداول ربات‌ها](https://core.telegram.org/bots/faq) در یک گفتگو بهتر است بیش از یک پیام در ثانیه نفرستید. برای اطلاع‌رسانی تک‌به‌تک سفارش این مشکلی نیست.
- پیام را کوتاه نگه دارید و ساعت کار و آدرس را فقط یک بار، در پیام «آماده»، بنویسید.
- برای مشتری‌هایی که تلگرام ندارند، ستون chat_id خالی می‌ماند و اسکریپت چیزی نمی‌فرستد. در آن صورت می‌توانید از [لینک واتس‌اپ آماده](/blog/whatsapp-click-to-chat-link-small-business/) استفاده کنید.
- توکن ربات را در کد شیتی که با دیگران به اشتراک می‌گذارید نگه ندارید؛ هر کس به ویرایش اسکریپت دسترسی داشته باشد آن را می‌بیند.

## جمع‌بندی

با یک شیت، یک ربات و حدود چهل خط کد، اطلاع‌رسانی وضعیت سفارش خودکار می‌شود و تماس‌های «سفارشم آماده شد؟» کم می‌شود. اگر نمی‌خواهید خودتان راه‌اندازی کنید یا ربات سفارش‌گیری کامل می‌خواهید، پیاده‌سازی را می‌توانم انجام دهم. نمونه کد باز ربات سفارش‌گیری هم در [GitHub](https://github.com/depo1405/telegram-order-bot) هست.
