---
title: "Telegram Ordering Bot for a Restaurant: What It Does and What It Costs"
description: What a Telegram ordering bot does for a restaurant, three ways to build one, real 2026 prices from $39/month plans to $4,600 builds, and what to ask first.
slug: telegram-ordering-bot-restaurant-cost
date: 2026-12-05
lang: en
keywords: telegram ordering bot for restaurant, telegram bot restaurant cost, telegram food ordering bot price, restaurant telegram bot
---
A Telegram ordering bot lets customers browse your menu, fill a cart and place an order inside Telegram, with no app to install and no account to create. The order lands in your phone or your staff group, someone taps **Accept**, and the customer gets a message saying so.

That is the whole idea. The details (and the price) depend on how much of the rest you want: payments, delivery zones, a visual menu, loyalty. This guide explains what a bot does, how it is built, what restaurants are paying in 2026, and what to check before you sign anything.

## What a restaurant ordering bot does

From the customer's side:

1. They open your bot from a QR code on the table, the bag or your Instagram bio.
2. They browse categories (Starters, Mains, Drinks) and tap items to add them.
3. They review the cart, change quantities, and press **Checkout**.
4. They type or share their name and phone number, then an address for delivery or a time for pick-up or a table.
5. They confirm, and get a message when you accept the order.

From your side:

- Every new order appears in one Telegram chat (yours or a staff group) with the full details and **Accept / Reject** buttons.
- Only one person can decide each order, so two staff members never confirm the same one twice.
- Orders are saved with the prices at the moment of ordering, so you have a history even when the menu changes.
- Optionally each order is also added as a row in Google Sheets for your accountant.

Telegram itself charges nothing for bots or messages. That is the main financial difference from WhatsApp, where Meta bills businesses for some message types.

## Three ways to build it

**1. A chat bot with buttons (inline keyboards).** The menu is a set of buttons inside one message that updates as the customer taps. It is the fastest and cheapest to build and works well for short, simple menus. Long menus with many options (sizes, extras, sauces) start to feel cramped.

**2. A Mini App.** A small web page that opens inside Telegram with photos, a proper cart and a checkout screen. It looks like an app but needs no install. It costs more because it is a front-end project as well as a bot.

**3. A deep link from your website.** The customer builds the order on your existing website and a button sends a pre-written message to your Telegram. No bot logic at all; the cheapest option, but you still type everything into your system by hand.

Most small restaurants start with option 1 and add a Mini App later only if customers ask for photos.

## A taste of the code

A minimal menu with `python-telegram-bot` (version 21) looks like this. It shows categories as buttons and forwards an order to the admin chat:

```python
from telegram import InlineKeyboardButton as B, InlineKeyboardMarkup as M, Update
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes

MENU = {"Pizza": {"Margherita": 9.5, "Pepperoni": 11}, "Drinks": {"Lemonade": 3}}
ADMIN_CHAT_ID = -1001234567890  # your staff group

async def start(update: Update, ctx: ContextTypes.DEFAULT_TYPE):
    kb = [[B(cat, callback_data=f"cat:{cat}")] for cat in MENU]
    await update.message.reply_text("What would you like?", reply_markup=M(kb))

async def on_button(update: Update, ctx: ContextTypes.DEFAULT_TYPE):
    q = update.callback_query
    await q.answer()
    kind, value = q.data.split(":", 1)
    if kind == "cat":
        kb = [[B(f"{name} – {price}", callback_data=f"add:{name}")] for name, price in MENU[value].items()]
        await q.edit_message_text(value, reply_markup=M(kb))
    elif kind == "add":
        user = q.from_user
        await ctx.bot.send_message(ADMIN_CHAT_ID, f"New order: {value} from {user.full_name} (@{user.username})")
        await q.edit_message_text(f"Thanks! Your {value} order was sent to the kitchen.")

app = Application.builder().token("YOUR_BOT_TOKEN").build()
app.add_handler(CommandHandler("start", start))
app.add_handler(CallbackQueryHandler(on_button))
app.run_polling()
```

A real bot adds a cart, a checkout form with validation, storage, Accept/Reject buttons and customer notifications, but the shape is the same. You get the token in two minutes from @BotFather with the `/newbot` command.

In production the menu should not live in code. Keep it in a file your staff can edit:

```yaml
categories:
  - name: Pizza
    items:
      - { name: Margherita, price: 9.5 }
      - { name: Pepperoni, price: 11, available: false }  # hidden today
```

## What it costs in 2026

Here is what public price pages showed when this article was written (December 2026). Use them as ranges, not quotes:

| Option | Example | Price seen |
|---|---|---|
| Restaurant platform, bot included | Delever | from $150/month for up to 1,000 orders, no % of turnover |
| Template bot, hosted for you | Quote a Bot "Orders & catalog" | $600 setup + $39/month; online payment +$350 setup |
| Agency, fixed-price custom build | Telegraft restaurant bot | $4,600, 21 days |
| Freelancer, focused build | Menu + cart + orders to an admin chat | varies widely; mine start at $150 |

Sources: [Delever guide](https://delever.io/en/guides/telegram-bot-for-restaurant), [Quote a Bot pricing](https://quoteabot.com/templates/orders/), [Telegraft](https://www.telegraft.dev/services/restaurant-ordering-bot/).

The big jumps in price come from:

- **Online payment.** Telegram Payments passes the payment to a provider you hold a merchant account with (Stripe, or a local gateway). Telegram Stars are for digital goods only, so they cannot be used to sell food.
- **Mini App storefront** with photos instead of buttons.
- **Delivery zones** and fees per area.
- **Integrations** with your POS, Shopify or a delivery system.

Running costs for a self-hosted bot are small: a basic cloud server for a few dollars a month is enough for a single restaurant, and Telegram charges nothing for messages.

## Is it worth it?

A bot will not bring you new customers by itself. What it does well is take repeat orders off the phone and off delivery apps that charge 20–30% commission. The usual playbook: print the bot's QR code on every bag, including those from aggregator orders. Customers who already like your food can reorder directly next time.

It is probably not worth it yet if you have very few repeat customers, no way to deliver yourself, or a menu that changes daily and nobody to keep it updated.

## Questions to ask before you pay

1. **Can I edit the menu myself**, without calling the developer? (A file, a Google Sheet, or commands in Telegram.)
2. **Where do orders go**, and can more than one staff member handle them safely?
3. **Who owns the bot token and the data?** The bot should be created on your Telegram account.
4. **What happens if the server restarts** in the middle of someone's checkout?
5. **Which languages** does it speak? Restaurants serving diaspora communities often need two.
6. **Is it tested?** Ask whether there are automated tests for the checkout flow.
7. **Can I see it working on my own menu before paying?**

The last one matters most. A working demo with your own dishes tells you more in five minutes than any feature list.

If you want that, I build a free demo of a Telegram ordering bot on your real menu. You pay 50% only after you approve it and the rest on delivery. You can see the [open-source bot it is based on](https://github.com/depo1405/telegram-order-bot) first: English and Persian, 72 automated tests.
