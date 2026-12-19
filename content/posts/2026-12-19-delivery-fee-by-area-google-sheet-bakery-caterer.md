---
title: "Delivery Fee by Area: A Google Sheet for Bakeries and Caterers"
description: Stop quoting delivery fees from memory. A free Google Sheet with an area table, a minimum order per zone and a ready-to-paste reply message. Formulas included.
slug: delivery-fee-by-area-google-sheet-bakery-caterer
date: 2026-12-19
lang: en
keywords: delivery fee by area google sheet, bakery delivery fee calculator, delivery zones spreadsheet, home bakery delivery pricing, caterer delivery fee, minimum order by zone
---
"Do you deliver to my area, and how much?" It is the most common question a small food business gets, and it is usually answered from memory: 10 for the neighbour, 25 for "somewhere far", and free for the customer who asked nicely. Over a month that adds up to a lot of petrol and hours that nobody paid for.

The fix is not a fancy app. It is one small table in Google Sheets that you fill in once, plus a formula that turns the customer's area into a fee, a minimum order and a reply you can paste into WhatsApp or Telegram. This guide builds it in about 20 minutes.

## Step 1: Group your deliveries into zones

Do not price every street. Open a map, think about your last 30 deliveries, and group them into three or four zones by drive time from your kitchen, for example "up to 10 minutes", "10 to 20 minutes" and "20 to 30 minutes". Beyond the last zone, offer pickup or a courier the customer books.

Then list the neighbourhoods that belong to each zone. This is the part customers actually understand, because they know their own area name, not the distance.

## Step 2: The Areas tab

Create a spreadsheet with a tab named `Areas`. Put one neighbourhood per row:

| A: Area | B: Zone |
|---|---|
| Downtown | 1 |
| Garden District | 1 |
| Riverside | 2 |
| Airport Road | 3 |

The names above are placeholders. Use the names your customers really type, and add spelling variants as extra rows ("Garden District" and "Gardens"). A new variant takes ten seconds to add and saves a confused message later.

## Step 3: The Zones tab

Add a second tab named `Zones` with your real numbers. Again, these are example values; set your own from what a delivery run costs you in fuel and time.

| A: Zone | B: Fee | C: Minimum order | D: Free delivery from |
|---|---|---|---|
| 1 | 4 | 25 | 60 |
| 2 | 8 | 40 | 90 |
| 3 | 12 | 60 | 120 |

The minimum order matters as much as the fee. A small order to a far zone is the one that loses money, and a minimum is easier to explain than a surcharge.

A quick way to set the fee: take one typical delivery run, add up fuel and the time you spend driving, divide by the number of stops, and round up. If your runs usually have one stop, the fee must cover the whole trip.

## Step 4: The quote tab

Add a tab named `Quote`. Fill it like this:

- B1: the area the customer wrote
- B2: the order total (food only)

Now the formulas:

```
B3 (zone):      =IFERROR(VLOOKUP(TRIM(B1), Areas!A:B, 2, FALSE), "unknown")
B4 (fee):       =IF(B3="unknown", "", VLOOKUP(B3, Zones!A:D, 2, FALSE))
B5 (minimum):   =IF(B3="unknown", "", VLOOKUP(B3, Zones!A:D, 3, FALSE))
B6 (free from): =IF(B3="unknown", "", VLOOKUP(B3, Zones!A:D, 4, FALSE))
B7 (final fee): =IF(B3="unknown", "", IF(B2>=B6, 0, B4))
B8 (status):    =IF(B3="unknown", "Ask for a pin location", IF(B2<B5, "Below minimum: need " & (B5-B2) & " more", "OK"))
```

`VLOOKUP` with `FALSE` as the last argument means "exact match", and Google documents it on its [VLOOKUP help page](https://support.google.com/docs/answer/3093318). `IFERROR` catches areas you have not listed yet, so the sheet says "unknown" instead of showing an error. Type an area in B1 and check each zone at the boundaries: an order exactly at the minimum, and exactly at the free-delivery amount.

## Step 5: A reply you can paste

In B10 build the sentence so you only copy and send:

```
=IF(B3="unknown",
  "Thanks! Could you send a map pin or the nearest landmark so I can check delivery?",
  IF(B2<B5,
    "We deliver to " & B1 & ". The minimum order there is " & B5 & ". Add " & (B5-B2) & " more and we are set!",
    "We deliver to " & B1 & ". Delivery is " & IF(B7=0,"free","" & B7) & ". Your total would be " & (B2+B7) & ". Shall I confirm?"))
```

Copy the cell, paste into the chat, done. The wording is yours to change; keep it short and friendly.

## Step 6: Let the order form fill the area for you

If you already take orders through a Google Form, add a drop-down question "Your area" whose options are exactly the names in column A of `Areas`. Customers can then only pick a listed area, and the form response sheet can look up the zone with the same formula. Our guide on [Google Form orders with a Telegram alert](/blog/google-form-orders-telegram-alert/) shows how to get a message the moment a new order arrives, and [a live menu in a Google Sheet](/blog/live-menu-google-sheet-restaurant-bakery/) covers keeping prices current.

In the responses sheet, add a column to the right of the form columns with an array formula so every new row gets its fee automatically (replace `D` with the column holding the area):

```
=ARRAYFORMULA(IF(D2:D="", "", IFERROR(VLOOKUP(TRIM(D2:D), Areas!A:B, 2, FALSE), "unknown")))
```

Put it in row 2 of a new column (leave row 1 for the header) and do not type into the cells it fills.

## Common mistakes

1. **Pricing by distance on a map, quoting by neighbourhood.** Customers do not know kilometres. Keep the table in area names.
2. **Free delivery for everyone "this week".** Use the free-from amount instead; it raises the average order.
3. **No minimum for the far zone.** This is where the losses hide.
4. **Never reviewing the numbers.** Fuel and your time change. Look at the Zones tab once a month.
5. **Hidden unknown areas.** Every "unknown" is a lost sale or a surprise. Add the area to the table each time one appears.

## When a sheet is not enough

A sheet is perfect while you handle a few dozen orders a week by hand. When messages pile up, the next step is a Telegram or WhatsApp bot that asks for the area, looks it up in the same table and replies instantly. If you want to see how that works, the open-source [Telegram order bot sample on GitHub](https://github.com/depo1405/telegram-order-bot) is a good start, and I am happy to set up the sheet or the bot for your business.
