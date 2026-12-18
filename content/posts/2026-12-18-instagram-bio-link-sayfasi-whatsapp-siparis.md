---
title: "Instagram Bio Link Sayfası: WhatsApp Sipariş Butonlu, Ücretsiz"
description: Pastane, kuaför veya restoran için Instagram bio linkine konacak tek dosyalık bir sayfa. WhatsApp sipariş butonları, hazır mesaj ve kopyala-yapıştır HTML kodu.
slug: instagram-bio-link-sayfasi-whatsapp-siparis
date: 2026-12-18
lang: tr
keywords: instagram bio link sayfası, whatsapp sipariş butonu, linktree alternatifi ücretsiz, pastane whatsapp sipariş linki, kuaför randevu linki instagram
---
Instagram profilinde yalnızca bir link koyabiliyorsunuz. Pastane, kuaför, kafe ya da dil kursu işletiyorsanız bu tek link çoğu zaman ya ana sayfaya ya da boş bir WhatsApp sohbetine gidiyor. Müşteri "fiyat?" yazıyor, siz de beş mesajla ne istediğini öğreniyorsunuz. Çözüm basit: birkaç büyük buton içeren tek sayfalık bir "bio link" sayfası. Her buton WhatsApp'ı hazır bir mesajla açsın.

Hazır servislere aylık ödeme yapmanıza gerek yok. Aşağıdaki sayfa tek bir HTML dosyası; ücretsiz bir statik barındırmaya (örneğin GitHub Pages) koyabilirsiniz.

## WhatsApp hazır mesaj linki nasıl çalışır?

WhatsApp'ın [Yardım Merkezi](https://faq.whatsapp.com/5913398998672934) sayfasında anlatıldığı gibi temel link `https://wa.me/<numara>` biçimindedir. Numara uluslararası formatta yazılır: artı işareti, sıfır, parantez ya da tire olmadan. Mesajı önceden doldurmak için sonuna `?text=` ve URL ile kodlanmış metin eklenir. Müşteri butona dokunur, sohbet mesaj yazılmış halde açılır, yalnızca gönder'e basar. Numaranızı rehbere kaydetmesi gerekmez.

## Adım 1: Butonları belirleyin

Üç ila beş buton yeterli. Örnekler:

- **Pastane:** "Pasta siparişi ver", "Fiyat listesi iste", "Bugünkü hazır ürünler"
- **Kuaför/güzellik salonu:** "Randevu al", "Randevu değiştir", "Hizmet ve fiyatlar"
- **Restoran:** "Masa ayır", "Paket sipariş", "Konum ve saatler"
- **Dil kursu:** "Ücretsiz deneme dersi", "Seviye testi", "Grup saatleri"

Her butonun mesajı, ilk cevabınızda sormak zorunda kalacağınız bilgileri müşteriye doldurtmalı. Örneğin: "Merhaba, pasta siparişi vermek istiyorum. Teslim tarihi: ... Kişi sayısı: ... Not: ...".

## Adım 2: Kopyala-yapıştır sayfa

Aşağıdaki kodu `index.html` olarak kaydedin. `905XXXXXXXXX` yerine kendi numaranızı (ülke koduyla, yalnızca rakam) yazın, işletme adını ve butonları değiştirin.

```html
<!doctype html>
<html lang="tr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>İşletme Adı</title>
<style>
  body{font-family:system-ui,sans-serif;background:#faf6f1;margin:0;padding:24px;color:#222}
  main{max-width:420px;margin:0 auto;text-align:center}
  h1{font-size:1.4rem;margin:8px 0}
  p.sub{color:#666;margin:0 0 20px}
  a.btn{display:block;padding:16px;margin:12px 0;border-radius:12px;background:#25d366;color:#fff;
        text-decoration:none;font-weight:600;font-size:1.05rem}
  a.alt{background:#fff;color:#222;border:1px solid #ddd}
  footer{margin-top:24px;color:#888;font-size:.85rem}
</style>
</head>
<body>
<main>
  <h1>İşletme Adı</h1>
  <p class="sub">Hafta içi 09:00–19:00 yanıt veriyoruz</p>
  <div id="links"></div>
  <a class="btn alt" href="https://maps.google.com/?q=ISLETME+ADRESI">Konum</a>
  <footer>Butona dokunun, mesaj hazır gelir; yalnızca gönderin.</footer>
</main>
<script>
const PHONE = "905XXXXXXXXX";
const items = [
  ["Sipariş ver", "Merhaba, sipariş vermek istiyorum.\nÜrün: \nAdet: \nTeslim tarihi ve saati: \nTeslim/Gel-al: "],
  ["Fiyat listesi iste", "Merhaba, fiyat listenizi alabilir miyim?"],
  ["Randevu / rezervasyon", "Merhaba, randevu almak istiyorum.\nGün ve saat: \nKişi sayısı: \nAd soyad: "]
];
const box = document.getElementById("links");
for (const [label, text] of items) {
  const a = document.createElement("a");
  a.className = "btn";
  a.textContent = label;
  a.href = "https://wa.me/" + PHONE + "?text=" + encodeURIComponent(text);
  box.appendChild(a);
}
</script>
</body>
</html>
```

`encodeURIComponent` Türkçe karakterleri ve satır sonlarını sizin yerinize doğru kodlar, böylece "ş", "ğ" ya da boşluk yüzünden link bozulmaz.

## Adım 3: Yayınlayın

1. GitHub'da ücretsiz bir hesap açın ve yeni bir depo oluşturun.
2. `index.html` dosyasını yükleyin.
3. Depo ayarlarında Pages bölümünden yayın kaynağını ana dalınız olarak seçin.
4. Birkaç dakika sonra verilen adresi Instagram biyografinizdeki "Web sitesi" alanına yapıştırın.

Alan adı satın almak isterseniz sonradan bağlayabilirsiniz; başlangıç için gerekmez.

## Adım 4: Telefonda test edin

Yayından önce kontrol edin:

- Linke hem iPhone hem Android'den dokunun; sohbet hazır mesajla açılıyor mu?
- Numara doğru mu? Başında `+` veya `0` olmamalı.
- WhatsApp yüklü olmayan bir bilgisayarda açınca WhatsApp Web'e yönleniyor mu?
- Sayfa küçük ekranda tek kaydırmada okunuyor mu?

## Sık yapılan hatalar

- **Numara yanlış biçimde.** `0555...` yerine ülke koduyla `90555...` yazın.
- **Çok fazla buton.** Beşten fazla seçenek müşteriyi yoruyor; asıl işinize odaklanın.
- **Mesaj çok kısa.** "Merhaba" yazdıran buton size yine boş sohbet getirir.
- **Cevap rutini yok.** WhatsApp Business uygulamasında karşılama ve "şu an kapalıyız" mesajı tanımlayın.

## Sıradaki adım: kayıtları otomatikleştirmek

Link sohbeti başlatır ama siparişleri defterinize ya da tabloya hâlâ elle geçersiniz. Günde birkaç siparişten fazlasında tekrarlayan kısmı otomatikleştirmek mantıklı: [Telegram sipariş botu](/blog/telegram-ordering-bot-restaurant-cost/) siparişi toplar, [Google Sheet ve otomatik hatırlatmalar](/blog/google-sheets-appointment-reminders-telegram/) randevuyu unutturmaz. WhatsApp tarafı için [bu yazıdaki](/blog/whatsapp-click-to-chat-link-small-business/) İngilizce rehbere de bakabilirsiniz. Açık kaynak [telegram-order-bot](https://github.com/depo1405/telegram-order-bot) çalışan bir örnektir.

Sayfayı ya da sipariş akışını sizin için kurmamı isterseniz, ayrıntılar aşağıda.
