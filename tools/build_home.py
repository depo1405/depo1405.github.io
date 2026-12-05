#!/usr/bin/env python3
"""Regenerate the four home pages (/, /fa/, /ar/, /tr/) from the copy in this file.

Usage:  python3 tools/build_home.py
Edit the TEXT dict below, run the script, commit. Output is plain static HTML.
"""
import html
import json
import pathlib
import urllib.parse

ROOT = pathlib.Path(__file__).resolve().parent.parent
BASE = "https://depo1405.github.io"
EMAIL = "mojtabamaniya2@gmail.com"
NAME = "Mojtaba Maniya"
REPO = "https://github.com/depo1405/telegram-order-bot"
GITHUB = "https://github.com/depo1405"
LANGS = ["en", "fa", "ar", "tr"]
PATHS = {"en": "/", "fa": "/fa/", "ar": "/ar/", "tr": "/tr/"}
LABELS = {"en": "EN", "fa": "فا", "ar": "ع", "tr": "TR"}
LOCALE = {"en": "en_US", "fa": "fa_IR", "ar": "ar_AE", "tr": "tr_TR"}

TEXT = {
"en": {
  "dir": "ltr",
  "title": "Telegram & WhatsApp Ordering and Booking Bots | Mojtaba Maniya",
  "desc": "Telegram & WhatsApp ordering and booking bots, appointment reminders, leads to Google Sheets. Website fixes from $50. Free demo built on your own menu.",
  "skip": "Skip to content",
  "nav": ["Services", "How it works", "Work", "FAQ", "Blog", "Contact"],
  "eyebrow": "Freelance automation developer",
  "h1": "Take orders and bookings in the chat apps your customers already use",
  "lead": "I build Telegram and WhatsApp bots, appointment reminders and simple automations for restaurants, bakeries, salons and small shops. You see a working demo built on your own menu before you pay anything.",
  "cta1": "Get a free demo", "cta2": "See services",
  "services_h": "Services",
  "services_intro": "Small, practical automations that stop orders and bookings from getting lost.",
  "services": [
    ["Ordering bots for Telegram & WhatsApp", "Menu, cart and checkout in the chat. Every order reaches you with Accept / Reject buttons, and the customer is told automatically.", "from $150"],
    ["Booking bots & appointment reminders", "Customers pick a service and a time slot. They get a reminder before the visit, so fewer people forget to come.", "from $150"],
    ["Lead capture to Google Sheets or your CRM", "Enquiries from your website form, chat or ads land in one sheet or CRM with an instant alert, instead of in five inboxes.", "from $150"],
    ["Website fixes", "“Not secure” SSL warnings, broken links and buttons, booking or contact forms that never arrive. Found, fixed and re-tested.", "from $50"],
    ["Technical SEO & Google setup", "SEO audit (speed, mobile, broken links, SSL), titles and meta descriptions, structured data (JSON-LD), sitemap and robots.txt, Google Search Console and Google Business Profile setup. Optional monthly blog posts.", "from $80"],
  ],
  "how_h": "How it works",
  "how_intro": "No risk on your side: you only pay once you have seen it working.",
  "steps": [
    ["Free demo", "Send your menu, price list or services. I build a working demo on your own items. Seeing it costs nothing."],
    ["Approve, pay 50%", "Test it on your phone and ask for changes. When you are happy, approve it and pay half."],
    ["Delivery, pay 50%", "I set it up for your business and hand it over. You pay the second half on delivery. Payment is in USDT."],
  ],
  "work_h": "Work",
  "work_title": "Telegram Order & Booking Bot (open source)",
  "work_text": "A deployable bot for restaurants, shops and salons. Menu from a config file, cart, checkout with name, phone and address or time slot, orders sent to an admin chat with Accept / Reject buttons, and automatic customer updates. Fully bilingual: English and Persian.",
  "work_tags": ["Python", "python-telegram-bot v21", "SQLite", "Google Sheets export", "72 tests", "CI"],
  "work_link": "View the code on GitHub",
  "faq_h": "Frequently asked questions",
  "faq": [
    ["Is the demo really free?", "Yes. I build a working demo on your own menu or service list. If it is not right for you, you owe nothing."],
    ["How do I pay?", "50% after you approve the demo and 50% on delivery. Payment is in USDT."],
    ["How much does it cost?", "Website fixes start at $50. Bots and automations start at $150. You get a fixed price together with the demo, before you pay anything."],
    ["Which apps can you connect?", "Telegram, WhatsApp, Google Sheets, email, your existing website, and CRMs that offer an API or a ready-made integration."],
    ["Can the bot speak my customers' language?", "Yes. The portfolio bot ships in English and Persian with a one-tap language switch, and other languages are added the same way."],
    ["What do I need to send you?", "Your menu, price list or service list, and your opening hours or booking slots. A photo or a PDF is enough to start."],
    ["Can you guarantee first place on Google?", "No one can honestly promise that. I fix what blocks your site from ranking and publish useful content for the specific searches your customers type. Results usually take weeks to months."],
  ],
  "contact_h": "Want to see it on your own menu?",
  "contact_text": "Email me your business name and a link or photo of your menu or services. I will reply with a free demo plan and a fixed price.",
  "contact_btn": "Email me for a free demo",
  "mail_subject": "Free demo request",
  "mail_body": "Business name:\nWhat I need (ordering bot / booking / reminders / website fix):\nLink or photo of menu or services:\n",
  "footer": "Freelance automation developer",
  "blog": "Blog",
},
"fa": {
  "dir": "rtl",
  "title": "ربات سفارش‌گیری و نوبت‌دهی تلگرام و واتس‌اپ | مجتبی مانیا",
  "desc": "توسعه‌دهنده فریلنس اتوماسیون: ربات سفارش و نوبت‌دهی تلگرام و واتس‌اپ، یادآوری نوبت، ثبت مشتری در گوگل شیت، رفع مشکلات سایت از ۵۰ دلار. دموی رایگان روی منوی خودتان.",
  "skip": "رفتن به محتوا",
  "nav": ["خدمات", "روند کار", "نمونه کار", "سؤالات", "وبلاگ", "تماس"],
  "eyebrow": "توسعه‌دهنده فریلنس اتوماسیون",
  "h1": "سفارش و نوبت را در همان پیام‌رسانی بگیرید که مشتری‌هایتان هر روز باز می‌کنند",
  "lead": "برای رستوران، شیرینی‌فروشی، سالن زیبایی و فروشگاه‌های کوچک ربات تلگرام و واتس‌اپ، یادآوری نوبت و اتوماسیون‌های ساده می‌سازم. قبل از هر پرداختی، یک دموی واقعی روی منوی خودتان می‌بینید.",
  "cta1": "دموی رایگان بگیرید", "cta2": "دیدن خدمات",
  "services_h": "خدمات",
  "services_intro": "اتوماسیون‌های کوچک و کاربردی که نمی‌گذارند سفارش و نوبتی گم شود.",
  "services": [
    ["ربات سفارش‌گیری تلگرام و واتس‌اپ", "منو، سبد خرید و ثبت سفارش داخل چت. هر سفارش با دکمه «تأیید / رد» به دست شما می‌رسد و مشتری خودکار باخبر می‌شود.", "از ۱۵۰ دلار"],
    ["ربات نوبت‌دهی و یادآوری نوبت", "مشتری خدمت و ساعت را انتخاب می‌کند و قبل از نوبت یادآوری می‌گیرد؛ نوبت‌های فراموش‌شده کمتر می‌شود.", "از ۱۵۰ دلار"],
    ["ثبت مشتری در گوگل شیت یا CRM", "درخواست‌های فرم سایت، چت یا تبلیغات در یک شیت یا CRM جمع می‌شود و فوراً به شما خبر داده می‌شود.", "از ۱۵۰ دلار"],
    ["رفع مشکلات سایت", "هشدار «ناامن» و مشکل SSL، لینک و دکمه‌های خراب، فرم تماس یا رزروی که هیچ‌وقت نمی‌رسد؛ پیدا، رفع و دوباره تست می‌شود.", "از ۵۰ دلار"],
    ["سئوی فنی و راه‌اندازی گوگل", "بررسی سئوی سایت (سرعت، موبایل، لینک‌های خراب، SSL)، عنوان‌ها و توضیحات متا، داده ساختاریافته (JSON-LD)، نقشه سایت و robots.txt، راه‌اندازی سرچ کنسول گوگل و پروفایل کسب‌وکار گوگل؛ به‌علاوه نوشتن ماهانه مطلب وبلاگ (اختیاری).", "از ۸۰ دلار"],
  ],
  "how_h": "روند کار",
  "how_intro": "بدون ریسک برای شما: فقط وقتی پول می‌دهید که کارکردش را دیده‌اید.",
  "steps": [
    ["دموی رایگان", "منو، لیست قیمت یا خدماتتان را بفرستید. یک دموی کارا روی همان آیتم‌ها می‌سازم. دیدنش هزینه‌ای ندارد."],
    ["تأیید و پرداخت ۵۰٪", "روی گوشی تستش کنید و تغییرات را بگویید. وقتی راضی بودید، تأیید می‌کنید و نصف مبلغ را می‌پردازید."],
    ["تحویل و پرداخت ۵۰٪", "برای کسب‌وکارتان راه‌اندازی و تحویل می‌دهم و نیمه دوم را هنگام تحویل می‌پردازید. پرداخت با USDT است."],
  ],
  "work_h": "نمونه کار",
  "work_title": "ربات سفارش و نوبت‌دهی تلگرام (متن‌باز)",
  "work_text": "رباتی آماده نصب برای رستوران، فروشگاه و سالن: منو از یک فایل تنظیمات، سبد خرید، ثبت سفارش با نام، شماره و آدرس یا ساعت نوبت، ارسال سفارش به چت مدیر با دکمه «تأیید / رد» و اطلاع‌رسانی خودکار به مشتری. کاملاً دوزبانه: انگلیسی و فارسی.",
  "work_tags": ["Python", "python-telegram-bot v21", "SQLite", "خروجی گوگل شیت", "۷۲ تست", "CI"],
  "work_link": "دیدن کد در گیت‌هاب",
  "faq_h": "سؤالات متداول",
  "faq": [
    ["دمو واقعاً رایگان است؟", "بله. یک دموی کارا روی منو یا لیست خدمات خودتان می‌سازم. اگر به کارتان نیامد، هیچ بدهی‌ای ندارید."],
    ["پرداخت چطور است؟", "۵۰٪ بعد از تأیید دمو و ۵۰٪ هنگام تحویل. پرداخت با USDT انجام می‌شود."],
    ["هزینه‌اش چقدر است؟", "رفع مشکلات سایت از ۵۰ دلار و ربات‌ها و اتوماسیون‌ها از ۱۵۰ دلار شروع می‌شود. قیمت قطعی را همراه دمو می‌گیرید، قبل از هر پرداختی."],
    ["به چه برنامه‌هایی وصل می‌شود؟", "تلگرام، واتس‌اپ، گوگل شیت، ایمیل، سایت فعلی شما و CRMهایی که API یا اتصال آماده دارند."],
    ["ربات به زبان مشتری‌های من حرف می‌زند؟", "بله. ربات نمونه به دو زبان انگلیسی و فارسی است و با یک دکمه زبان عوض می‌شود؛ زبان‌های دیگر هم به همین شکل اضافه می‌شوند."],
    ["چه چیزی باید بفرستم؟", "منو، لیست قیمت یا خدمات و ساعت کاری یا ساعت‌های نوبت. یک عکس یا PDF برای شروع کافی است."],
    ["می‌توانید رتبه اول گوگل را تضمین کنید؟", "هیچ‌کس نمی‌تواند صادقانه چنین قولی بدهد. من مشکلاتی را که جلوی دیده‌شدن سایت را می‌گیرند رفع می‌کنم و برای همان جست‌وجوهایی که مشتری‌هایتان تایپ می‌کنند محتوای مفید منتشر می‌کنم. نتیجه معمولاً چند هفته تا چند ماه طول می‌کشد."],
  ],
  "contact_h": "می‌خواهید روی منوی خودتان ببینید؟",
  "contact_text": "اسم کسب‌وکار و لینک یا عکس منو یا خدماتتان را ایمیل کنید. با برنامه دموی رایگان و قیمت قطعی جواب می‌دهم.",
  "contact_btn": "درخواست دموی رایگان با ایمیل",
  "mail_subject": "درخواست دموی رایگان",
  "mail_body": "نام کسب‌وکار:\nچه می‌خواهم (ربات سفارش / نوبت‌دهی / یادآوری / رفع مشکل سایت):\nلینک یا عکس منو یا خدمات:\n",
  "footer": "توسعه‌دهنده فریلنس اتوماسیون",
  "blog": "وبلاگ",
},
"ar": {
  "dir": "rtl",
  "title": "بوتات طلبات وحجوزات تيليجرام وواتساب | مجتبى مانيا",
  "desc": "مطوّر أتمتة مستقل: بوتات طلبات وحجوزات على تيليجرام وواتساب، تذكير بالمواعيد، تسجيل العملاء في Google Sheets، إصلاح المواقع من 50 دولارًا. عرض تجريبي مجاني على قائمتك.",
  "skip": "انتقل إلى المحتوى",
  "nav": ["الخدمات", "طريقة العمل", "الأعمال", "الأسئلة", "المدونة", "تواصل"],
  "eyebrow": "مطوّر أتمتة مستقل",
  "h1": "استقبل الطلبات والحجوزات داخل تطبيقات المحادثة التي يستخدمها عملاؤك",
  "lead": "أبني بوتات تيليجرام وواتساب وتذكيرات المواعيد وأتمتة بسيطة للمطاعم والمخابز وصالونات التجميل والمتاجر الصغيرة. ترى عرضًا تجريبيًا يعمل على قائمتك أنت قبل أن تدفع أي شيء.",
  "cta1": "احصل على عرض مجاني", "cta2": "الخدمات",
  "services_h": "الخدمات",
  "services_intro": "أتمتة صغيرة وعملية تمنع ضياع الطلبات والحجوزات.",
  "services": [
    ["بوتات طلبات على تيليجرام وواتساب", "القائمة وسلة الشراء وإتمام الطلب داخل المحادثة. يصلك كل طلب مع زرّي «قبول / رفض» ويُبلَّغ العميل تلقائيًا.", "من 150 دولارًا"],
    ["بوتات حجز وتذكير بالمواعيد", "يختار العميل الخدمة والموعد، ويصله تذكير قبل الزيارة، فيقلّ عدد من ينسون الحضور.", "من 150 دولارًا"],
    ["تسجيل العملاء المحتملين في Google Sheets أو CRM", "استفسارات نموذج موقعك أو المحادثات أو الإعلانات تُجمع في جدول واحد أو CRM مع تنبيه فوري.", "من 150 دولارًا"],
    ["إصلاح المواقع", "تحذير «غير آمن» ومشاكل SSL، الروابط والأزرار المعطّلة، نماذج الحجز أو التواصل التي لا تصل. أكتشفها وأصلحها وأختبرها من جديد.", "من 50 دولارًا"],
    ["تحسين SEO التقني وإعداد خدمات Google", "تدقيق SEO للموقع (السرعة، التوافق مع الجوال، الروابط المعطّلة، SSL)، العناوين وأوصاف الميتا، البيانات المنظّمة (JSON-LD)، خريطة الموقع وملف robots.txt، إعداد Google Search Console وملف النشاط التجاري على Google، مع مقالات مدونة شهرية اختيارية.", "من 80 دولارًا"],
  ],
  "how_h": "طريقة العمل",
  "how_intro": "بلا مخاطرة عليك: تدفع فقط بعد أن ترى النظام يعمل.",
  "steps": [
    ["عرض تجريبي مجاني", "أرسل قائمتك أو قائمة الأسعار أو الخدمات. أبني عرضًا يعمل على منتجاتك أنت، ومشاهدته مجانية."],
    ["الموافقة ودفع 50٪", "جرّبه على هاتفك واطلب التعديلات. عندما تكون راضيًا، توافق وتدفع النصف."],
    ["التسليم ودفع 50٪", "أجهّزه لنشاطك وأسلّمه، وتدفع النصف الثاني عند التسليم. الدفع بعملة USDT."],
  ],
  "work_h": "الأعمال",
  "work_title": "بوت طلبات وحجوزات تيليجرام (مفتوح المصدر)",
  "work_text": "بوت جاهز للتشغيل للمطاعم والمتاجر والصالونات: قائمة من ملف إعدادات، سلة شراء، إتمام الطلب بالاسم والهاتف والعنوان أو موعد الحجز، إرسال الطلبات إلى محادثة المدير مع زرّي «قبول / رفض»، وتحديثات تلقائية للعميل. ثنائي اللغة: الإنجليزية والفارسية.",
  "work_tags": ["Python", "python-telegram-bot v21", "SQLite", "تصدير إلى Google Sheets", "72 اختبارًا", "CI"],
  "work_link": "شاهد الكود على GitHub",
  "faq_h": "الأسئلة الشائعة",
  "faq": [
    ["هل العرض التجريبي مجاني فعلًا؟", "نعم. أبني عرضًا يعمل على قائمتك أو خدماتك. إن لم يناسبك، لا تدفع شيئًا."],
    ["كيف يتم الدفع؟", "50٪ بعد الموافقة على العرض التجريبي و50٪ عند التسليم. الدفع بعملة USDT."],
    ["كم التكلفة؟", "إصلاح المواقع يبدأ من 50 دولارًا، والبوتات والأتمتة من 150 دولارًا. تحصل على سعر ثابت مع العرض التجريبي قبل أي دفع."],
    ["ما التطبيقات التي يمكن ربطها؟", "تيليجرام وواتساب وGoogle Sheets والبريد الإلكتروني وموقعك الحالي وأنظمة CRM التي توفّر API أو تكاملًا جاهزًا."],
    ["هل يتحدث البوت بلغة عملائي؟", "نعم. بوت المعرض يعمل بالإنجليزية والفارسية مع زر لتبديل اللغة، وتُضاف العربية ولغات أخرى بالطريقة نفسها."],
    ["ماذا أحتاج أن أرسل؟", "القائمة أو قائمة الأسعار أو الخدمات، وساعات العمل أو مواعيد الحجز. صورة أو ملف PDF يكفي للبدء."],
    ["هل تضمن المركز الأول في Google؟", "لا أحد يستطيع أن يعد بذلك بصدق. أصلح ما يمنع موقعك من الظهور في نتائج البحث، وأنشر محتوى مفيدًا لعمليات البحث المحددة التي يكتبها عملاؤك. تظهر النتائج عادةً خلال أسابيع إلى أشهر."],
  ],
  "contact_h": "تريد أن تراه على قائمتك؟",
  "contact_text": "أرسل لي اسم نشاطك ورابطًا أو صورة لقائمتك أو خدماتك. سأرد بخطة عرض تجريبي مجاني وسعر ثابت.",
  "contact_btn": "اطلب عرضًا مجانيًا بالبريد",
  "mail_subject": "طلب عرض تجريبي مجاني",
  "mail_body": "اسم النشاط:\nما أحتاجه (بوت طلبات / حجوزات / تذكيرات / إصلاح موقع):\nرابط أو صورة القائمة أو الخدمات:\n",
  "footer": "مطوّر أتمتة مستقل",
  "blog": "المدونة",
},
"tr": {
  "dir": "ltr",
  "title": "Telegram ve WhatsApp Sipariş & Randevu Botları | Mojtaba Maniya",
  "desc": "Telegram/WhatsApp sipariş ve randevu botları, randevu hatırlatma, Google Sheets'e müşteri kaydı. Web sitesi onarımı 50$'dan. Kendi menünüzle ücretsiz demo.",
  "skip": "İçeriğe geç",
  "nav": ["Hizmetler", "Nasıl çalışır", "Çalışmalar", "SSS", "Blog", "İletişim"],
  "eyebrow": "Serbest otomasyon geliştiricisi",
  "h1": "Siparişleri ve randevuları müşterilerinizin zaten kullandığı mesajlaşma uygulamalarında alın",
  "lead": "Restoranlar, pastaneler, kuaför ve güzellik salonları ile küçük işletmeler için Telegram ve WhatsApp botları, randevu hatırlatmaları ve basit otomasyonlar geliştiriyorum. Herhangi bir ödeme yapmadan önce kendi menünüzle çalışan bir demo görürsünüz.",
  "cta1": "Ücretsiz demo alın", "cta2": "Hizmetleri gör",
  "services_h": "Hizmetler",
  "services_intro": "Siparişlerin ve randevuların kaybolmasını önleyen küçük, pratik otomasyonlar.",
  "services": [
    ["Telegram ve WhatsApp sipariş botları", "Menü, sepet ve sipariş sohbetin içinde. Her sipariş size Onayla / Reddet düğmeleriyle ulaşır, müşteriye otomatik bilgi verilir.", "150$'dan başlayan"],
    ["Randevu botları ve hatırlatmalar", "Müşteri hizmeti ve saati seçer, ziyaretten önce hatırlatma alır; unutulan randevular azalır.", "150$'dan başlayan"],
    ["Google Sheets veya CRM'e müşteri adayı kaydı", "Web formu, sohbet veya reklamlardan gelen talepler tek bir tabloda ya da CRM'de toplanır ve anında bildirim gelir.", "150$'dan başlayan"],
    ["Web sitesi onarımı", "“Güvenli değil” SSL uyarıları, bozuk bağlantı ve düğmeler, hiç ulaşmayan randevu veya iletişim formları. Bulunur, düzeltilir, yeniden test edilir.", "50$'dan başlayan"],
    ["Teknik SEO ve Google kurulumu", "SEO denetimi (hız, mobil uyum, bozuk bağlantılar, SSL), başlıklar ve meta açıklamalar, yapılandırılmış veri (JSON-LD), site haritası ve robots.txt, Google Search Console ve Google İşletme Profili kurulumu. İsteğe bağlı aylık blog yazıları.", "80$'dan başlayan"],
  ],
  "how_h": "Nasıl çalışır",
  "how_intro": "Sizin için risk yok: ancak çalıştığını gördükten sonra ödersiniz.",
  "steps": [
    ["Ücretsiz demo", "Menünüzü, fiyat listenizi veya hizmetlerinizi gönderin. Kendi ürünlerinizle çalışan bir demo hazırlarım. Görmek ücretsizdir."],
    ["Onay, %50 ödeme", "Telefonunuzda deneyin, değişiklik isteyin. Memnun kaldığınızda onaylayıp yarısını ödersiniz."],
    ["Teslim, %50 ödeme", "İşletmeniz için kurup teslim ederim; kalan yarıyı teslimde ödersiniz. Ödeme USDT ile yapılır."],
  ],
  "work_h": "Çalışmalar",
  "work_title": "Telegram Sipariş & Randevu Botu (açık kaynak)",
  "work_text": "Restoran, mağaza ve salonlar için kuruluma hazır bir bot: yapılandırma dosyasından menü, sepet, ad, telefon ve adres ya da randevu saatiyle sipariş, Onayla / Reddet düğmeleriyle yönetici sohbetine iletilen siparişler ve otomatik müşteri bildirimleri. İki dilli: İngilizce ve Farsça.",
  "work_tags": ["Python", "python-telegram-bot v21", "SQLite", "Google Sheets aktarımı", "72 test", "CI"],
  "work_link": "Kodu GitHub'da görün",
  "faq_h": "Sık sorulan sorular",
  "faq": [
    ["Demo gerçekten ücretsiz mi?", "Evet. Kendi menünüz veya hizmet listenizle çalışan bir demo hazırlarım. Size uygun değilse hiçbir şey ödemezsiniz."],
    ["Ödeme nasıl yapılır?", "Demoyu onayladıktan sonra %50, teslimde %50. Ödeme USDT ile yapılır."],
    ["Ne kadar tutar?", "Web sitesi onarımı 50$'dan, botlar ve otomasyonlar 150$'dan başlar. Sabit fiyatı demoyla birlikte, herhangi bir ödemeden önce alırsınız."],
    ["Hangi uygulamalara bağlanabilir?", "Telegram, WhatsApp, Google Sheets, e-posta, mevcut web siteniz ve API ya da hazır entegrasyon sunan CRM'ler."],
    ["Bot müşterilerimin dilini konuşabilir mi?", "Evet. Örnek bot tek dokunuşla dil değiştirerek İngilizce ve Farsça çalışır; Türkçe ve diğer diller aynı şekilde eklenir."],
    ["Size ne göndermem gerekiyor?", "Menünüz, fiyat listeniz veya hizmet listeniz ve çalışma saatleriniz ya da randevu saatleriniz. Başlamak için bir fotoğraf veya PDF yeterli."],
    ["Google'da birinciliği garanti edebilir misiniz?", "Bunu dürüstçe kimse vaat edemez. Sitenizin sıralanmasını engelleyen sorunları düzeltir, müşterilerinizin yazdığı belirli aramalar için faydalı içerik yayınlarım. Sonuçlar genellikle birkaç hafta ile birkaç ay arasında görülür."],
  ],
  "contact_h": "Kendi menünüzde görmek ister misiniz?",
  "contact_text": "İşletmenizin adını ve menünüzün ya da hizmetlerinizin bağlantısını veya fotoğrafını e-postayla gönderin. Ücretsiz demo planı ve sabit fiyatla dönüş yaparım.",
  "contact_btn": "Ücretsiz demo için e-posta gönderin",
  "mail_subject": "Ücretsiz demo talebi",
  "mail_body": "İşletme adı:\nİhtiyacım (sipariş botu / randevu / hatırlatma / web sitesi onarımı):\nMenü veya hizmetlerin bağlantısı ya da fotoğrafı:\n",
  "footer": "Serbest otomasyon geliştiricisi",
  "blog": "Blog",
},
}

HERO_SVG = """<svg class="hero-art" viewBox="0 0 400 340" role="img" aria-labelledby="art-t">
<title id="art-t">{alt}</title>
<rect x="110" y="10" width="180" height="320" rx="28" fill="#14202b"/>
<rect x="122" y="34" width="156" height="276" rx="14" fill="#fbfaf7"/>
<rect x="134" y="52" width="110" height="34" rx="12" fill="#e3f2ef"/>
<rect x="144" y="64" width="80" height="8" rx="4" fill="#0b7a6b"/>
<rect x="156" y="98" width="110" height="52" rx="12" fill="#0b7a6b"/>
<rect x="166" y="110" width="78" height="7" rx="3.5" fill="#fff"/>
<rect x="166" y="124" width="56" height="7" rx="3.5" fill="#fff" opacity=".7"/>
<rect x="134" y="162" width="62" height="26" rx="13" fill="#fff" stroke="#0b7a6b" stroke-width="2"/>
<rect x="204" y="162" width="62" height="26" rx="13" fill="#fff" stroke="#0b7a6b" stroke-width="2"/>
<rect x="134" y="200" width="132" height="58" rx="12" fill="#fff4dc"/>
<rect x="146" y="212" width="90" height="7" rx="3.5" fill="#14202b"/>
<rect x="146" y="226" width="64" height="7" rx="3.5" fill="#566472"/>
<circle cx="246" cy="240" r="10" fill="#0b7a6b"/><path d="M241 240l4 4 7-8" stroke="#fff" stroke-width="2.5" fill="none" stroke-linecap="round"/>
<rect x="20" y="70" width="80" height="54" rx="14" fill="#fff" stroke="#e4e1d9" stroke-width="2"/>
<rect x="32" y="84" width="54" height="7" rx="3.5" fill="#0b7a6b"/><rect x="32" y="98" width="38" height="7" rx="3.5" fill="#e4e1d9"/>
<rect x="300" y="190" width="84" height="58" rx="14" fill="#fff" stroke="#e4e1d9" stroke-width="2"/>
<circle cx="322" cy="219" r="10" fill="#f2b544"/><rect x="338" y="208" width="34" height="7" rx="3.5" fill="#14202b"/><rect x="338" y="222" width="24" height="7" rx="3.5" fill="#e4e1d9"/>
</svg>"""
ART_ALT = {"en": "A chat on a phone with a menu, order buttons and a confirmed order",
           "fa": "چت روی گوشی با منو، دکمه‌های سفارش و سفارش تأییدشده",
           "ar": "محادثة على الهاتف فيها قائمة وأزرار طلب وطلب مؤكد",
           "tr": "Menü, sipariş düğmeleri ve onaylanmış bir sipariş gösteren telefon sohbeti"}

MIN_PRICES = [150, 150, 150, 50, 80]  # USD, same order as TEXT[lang]["services"]
# Display order: SEO service (index 4) shown first
ORDER = [4, 0, 1, 2, 3]
for _l in TEXT:
    TEXT[_l]["services"] = [TEXT[_l]["services"][i] for i in ORDER]
MIN_PRICES = [MIN_PRICES[i] for i in ORDER]
GSC_META = '<meta name="google-site-verification" content="8HnQ6W1b-_-y1pui9LZIx9csQwz-UHopMsz5c2kLaI8" />'

IDS = ["services", "how", "work", "faq", "blog", "contact"]


def e(s):
    return html.escape(s, quote=True)


def mailto(t):
    q = urllib.parse.urlencode({"subject": t["mail_subject"], "body": t["mail_body"]}, quote_via=urllib.parse.quote)
    return f"mailto:{EMAIL}?{q}"


def page(lang):
    t = TEXT[lang]
    url = BASE + PATHS[lang]
    alternates = "\n".join(
        f'<link rel="alternate" hreflang="{l}" href="{BASE}{PATHS[l]}">' for l in LANGS
    ) + f'\n<link rel="alternate" hreflang="x-default" href="{BASE}/">'
    og_alts = "\n".join(f'<meta property="og:locale:alternate" content="{LOCALE[l]}">' for l in LANGS if l != lang)
    service_ld = {
        "@context": "https://schema.org",
        "@type": "ProfessionalService",
        "@id": BASE + "/#service",
        "name": f"{NAME} — Automation & Chat Bots",
        "url": url,
        "description": t["desc"],
        "email": EMAIL,
        "image": BASE + "/assets/og.png",
        "logo": BASE + "/assets/favicon.svg",
        "priceRange": "$50+",
        "currenciesAccepted": "USDT",
        "paymentAccepted": "USDT (cryptocurrency)",
        "areaServed": "Worldwide",
        "availableLanguage": ["English", "Persian", "Arabic", "Turkish"],
        "founder": {"@type": "Person", "name": NAME, "email": EMAIL, "sameAs": [GITHUB]},
        "sameAs": [GITHUB],
        "inLanguage": lang,
        "hasOfferCatalog": {
            "@type": "OfferCatalog",
            "name": t["services_h"],
            "itemListElement": [
                {"@type": "Offer",
                 "itemOffered": {"@type": "Service", "name": s[0], "description": s[1]},
                 "priceSpecification": {"@type": "PriceSpecification", "minPrice": MIN_PRICES[i], "priceCurrency": "USD"}}
                for i, s in enumerate(t["services"])
            ],
        },
    }
    faq_ld = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "inLanguage": lang,
        "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
            for q, a in t["faq"]
        ],
    }
    blog_href = "/blog/"
    nav_links = []
    for label, i in zip(t["nav"], IDS):
        href = blog_href if i == "blog" else f"#{i}"
        nav_links.append(f'<a href="{href}">{e(label)}</a>')
    langs = " ".join(
        f'<a href="{PATHS[l]}" hreflang="{l}" lang="{l}"' + (' aria-current="page"' if l == lang else "") + f'>{LABELS[l]}</a>'
        for l in LANGS
    )
    services = "\n".join(
        f'<article class="card"><h3>{e(s[0])}</h3><p>{e(s[1])}</p><span class="price">{e(s[2])}</span></article>'
        for s in t["services"]
    )
    steps = "\n".join(f"<li><h3>{e(a)}</h3><p>{e(b)}</p></li>" for a, b in t["steps"])
    tags = "".join(f"<li>{e(x)}</li>" for x in t["work_tags"])
    faq = "\n".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in t["faq"])
    jsonld = lambda o: json.dumps(o, ensure_ascii=False, separators=(",", ":"))
    return f"""<!doctype html>
<html lang="{lang}" dir="{t['dir']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
{GSC_META + chr(10) if lang == "en" else ""}<title>{e(t['title'])}</title>
<meta name="description" content="{e(t['desc'])}">
<link rel="canonical" href="{url}">
{alternates}
<meta property="og:type" content="website">
<meta property="og:site_name" content="{NAME}">
<meta property="og:title" content="{e(t['title'])}">
<meta property="og:description" content="{e(t['desc'])}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE}/assets/og.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:locale" content="{LOCALE[lang]}">
{og_alts}
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0b7a6b">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="/assets/style.css">
<link rel="alternate" type="application/rss+xml" title="Blog" href="/blog/feed.xml">
<script type="application/ld+json">{jsonld(service_ld)}</script>
<script type="application/ld+json">{jsonld(faq_ld)}</script>
</head>
<body>
<a class="skip" href="#main">{e(t['skip'])}</a>
<header class="site-header"><div class="wrap">
<a class="logo" href="{PATHS[lang]}">Mojtaba <span>Maniya</span></a>
<nav class="nav" aria-label="Main">{''.join(nav_links)}</nav>
<nav class="langs" aria-label="Language">{langs}</nav>
</div></header>
<main id="main">
<div class="hero"><div class="wrap">
<div>
<p class="eyebrow">{e(t['eyebrow'])}</p>
<h1>{e(t['h1'])}</h1>
<p class="lead">{e(t['lead'])}</p>
<div class="btns"><a class="btn btn-primary" href="#contact">{e(t['cta1'])}</a><a class="btn btn-ghost" href="#services">{e(t['cta2'])}</a></div>
</div>
{HERO_SVG.format(alt=e(ART_ALT[lang]))}
</div></div>
<section id="services"><div class="wrap">
<h2>{e(t['services_h'])}</h2>
<p class="lead">{e(t['services_intro'])}</p>
<div class="grid grid-2">
{services}
</div>
</div></section>
<section id="how"><div class="wrap">
<h2>{e(t['how_h'])}</h2>
<p class="lead">{e(t['how_intro'])}</p>
<ol class="steps">
{steps}
</ol>
</div></section>
<section id="work"><div class="wrap">
<h2>{e(t['work_h'])}</h2>
<article class="card">
<h3>{e(t['work_title'])}</h3>
<p>{e(t['work_text'])}</p>
<ul class="tags">{tags}</ul>
<p><a href="{REPO}" rel="noopener">{e(t['work_link'])} →</a></p>
</article>
</div></section>
<section id="faq"><div class="wrap">
<h2>{e(t['faq_h'])}</h2>
{faq}
</div></section>
<section id="contact"><div class="wrap">
<div class="contact-box">
<h2>{e(t['contact_h'])}</h2>
<p>{e(t['contact_text'])}</p>
<p><a class="btn btn-primary" href="{e(mailto(t))}">{e(t['contact_btn'])}</a></p>
<p><a href="mailto:{EMAIL}" style="color:#fff">{EMAIL}</a></p>
</div>
</div></section>
</main>
<footer class="site-footer"><div class="wrap">
<span>© {NAME} · {e(t['footer'])}</span>
<span><a href="/blog/">{e(t['blog'])}</a> · <a href="{GITHUB}" rel="noopener">GitHub</a> · <a href="mailto:{EMAIL}">{EMAIL}</a></span>
</div></footer>
</body>
</html>
"""


def main():
    for lang in LANGS:
        out = ROOT / PATHS[lang].strip("/") / "index.html" if lang != "en" else ROOT / "index.html"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(page(lang), encoding="utf-8")
        print("wrote", out.relative_to(ROOT))


if __name__ == "__main__":
    main()
