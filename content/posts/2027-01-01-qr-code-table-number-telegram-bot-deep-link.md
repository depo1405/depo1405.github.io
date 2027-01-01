---
title: "Table QR Code That Opens Your Telegram Bot With the Table Number Filled In"
description: One QR code per table or flyer, each opening your Telegram bot with the table or source already known. Free deep-link setup with copy-paste Python code.
slug: qr-code-table-number-telegram-bot-deep-link
date: 2027-01-01
lang: en
keywords: qr code table ordering telegram bot, telegram deep link start parameter, qr code menu restaurant cafe, track which flyer brings orders, telegram bot qr code small business
---
A printed QR code on a cafe table is only half useful if it opens a generic menu. The customer still has to type "I'm at table 7", and the staff still have to ask. Telegram has a built-in fix: a link that opens your bot and quietly passes a short label, such as the table number, along with it. One QR code per table, and every order arrives already labelled.

The same trick works for flyers, shop windows, delivery boxes and Instagram posts. You print a different code for each and later see which one actually brings customers.

## How the link works

Every Telegram bot has a link of the form `https://t.me/<bot_username>`. According to [Telegram's bot features documentation](https://core.telegram.org/bots/features#deep-linking), you can add a `start` parameter to it, and the bot receives that value when the user presses Start. The allowed characters are A-Z, a-z, 0-9, underscore and hyphen, and the value can be up to 64 characters long.

So for a bot called `MyCafeBot`:

- `https://t.me/MyCafeBot?start=table_7` opens the bot for table 7.
- `https://t.me/MyCafeBot?start=flyer_jan` marks customers who came from the January flyer.
- `https://t.me/MyCafeBot?start=window` marks the shop window sticker.

The bot receives the message `/start table_7`. That is all you need to read.

## Step 1: Create the bot

Open @BotFather in Telegram, send `/newbot`, choose a name and a username ending in `bot`. Keep the token private. If you want a finished starting point for orders, our open-source sample is here: [telegram-order-bot on GitHub](https://github.com/depo1405/telegram-order-bot).

## Step 2: Read the parameter in code

This minimal example uses the python-telegram-bot library (version 20 or newer). It stores where the customer came from and greets them accordingly. Install with `pip install python-telegram-bot`.

```python
import os
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

def describe_source(arg: str) -> str:
    if arg.startswith("table_"):
        return "Table " + arg.split("_", 1)[1]
    if arg.startswith("flyer_"):
        return "Flyer " + arg.split("_", 1)[1]
    return arg or "direct"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    arg = context.args[0] if context.args else ""
    source = describe_source(arg)
    context.user_data["source"] = source
    await update.message.reply_text(
        f"Welcome! I have you down as: {source}.\n"
        "Send your order in one message and we will confirm it."
    )

async def order(update: Update, context: ContextTypes.DEFAULT_TYPE):
    source = context.user_data.get("source", "direct")
    owner_chat = int(os.environ["OWNER_CHAT_ID"])
    text = f"New order from {source}:\n{update.message.text}"
    await context.bot.send_message(owner_chat, text)
    await update.message.reply_text("Thank you, we got it.")

def main():
    app = Application.builder().token(os.environ["BOT_TOKEN"]).build()
    app.add_handler(CommandHandler("start", start))
    from telegram.ext import MessageHandler, filters
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, order))
    app.run_polling()

if __name__ == "__main__":
    main()
```

Set `BOT_TOKEN` and `OWNER_CHAT_ID` (your own chat id, or a staff group's) as environment variables. The owner receives every order with its source at the top, for example "New order from Table 7".

One detail: the parameter only arrives when someone presses Start for the first time in that chat. A regular customer who already has the bot open will not pass it again. For them, the bot can simply ask "Which table?" with buttons, or you can include the table in the text of a fresh link. Keep this in mind for loyal customers.

## Step 3: Make the QR codes

You do not need a paid QR service. Python can generate free, static codes that never expire:

```python
# pip install qrcode[pil]
import qrcode

BOT = "MyCafeBot"
labels = [f"table_{n}" for n in range(1, 13)] + ["flyer_jan", "window"]

for label in labels:
    url = f"https://t.me/{BOT}?start={label}"
    qrcode.make(url).save(f"qr_{label}.png")
    print(url)
```

This produces one PNG per label. Print them at a decent size, at least 3 cm wide, with a quiet white margin around each. Add a short line under the code such as "Scan to order on Telegram". Test every printed code with two different phones before laminating.

Avoid online generators that wrap your link in their own redirect. If that service closes or starts charging, every printed code stops working.

## Step 4: See which source works

Have the bot append a row to a Google Sheet (or a CSV file) with date, source and order text. After two weeks, count rows per source. If table 3 orders twice as much as table 9, move table 9's card to a better spot. If the window sticker brings nothing, stop reprinting it. The numbers are yours, from your own orders, so there is nothing to guess.

If you prefer not to write code, a related no-code option is a Google Form with a pre-filled field; see our post on [duplicate order detection](/blog/duplicate-orders-google-form-sheet-flag-telegram/), which uses the same sheet idea.

## Customers without Telegram

In many markets WhatsApp is used more than Telegram. The same principle works there: a `wa.me` link can open a chat with ready text such as "Order from table 7". We explain that in [our WhatsApp click-to-chat guide](/blog/whatsapp-click-to-chat-link-small-business/). You can print both codes side by side and let the customer choose.

## Common mistakes

- **Spaces or symbols in the parameter.** Stick to letters, digits, underscore and hyphen, otherwise the link breaks.
- **Guessable private data.** Never put a customer name or phone number in the link; anyone can read it.
- **Changing the bot username.** Printed codes point to the username. Do not rename it after printing.
- **Forgetting a fallback.** Keep a phone number on the table card in case a customer cannot scan.

## Wrap-up

A per-table or per-flyer deep link turns a static poster into an order that knows where it came from, with about thirty lines of code and zero monthly fees. If you would rather have it built, tested and running for your own business, the demo is free.
