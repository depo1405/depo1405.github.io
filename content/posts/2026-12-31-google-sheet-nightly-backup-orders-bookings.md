---
title: "Back Up Your Orders Google Sheet Every Night (Free Script)"
description: Your bakery or salon runs on one Google Sheet. Here is a free Apps Script that saves a dated copy to Drive every night and trashes old ones.
slug: google-sheet-nightly-backup-orders-bookings
date: 2026-12-31
lang: en
keywords: backup google sheet automatically, apps script makeCopy daily backup, protect orders spreadsheet small business, restore deleted google sheet rows, bakery salon booking sheet backup
---
If you take orders or bookings through a Google Form, the sheet behind it is your business. Every customer name, pickup date, deposit and appointment lives in one file. One careless paste over the wrong column, one deleted tab, one staff member who sorts only half the rows, and tomorrow's orders are scrambled. Nobody notices until a customer arrives for a cake that was never written down.

The good news: a dated copy of that sheet, saved automatically every night, takes about ten minutes to set up and costs nothing. Year-end is a good moment to do it, because it is the busiest season for most food and beauty businesses.

## Why version history is not enough

Google Sheets has version history, and it is useful for undoing a recent mistake. But it lives inside the same file. If the file itself is deleted, or if the mistake is spotted three weeks later among hundreds of edits, digging through history is slow. A separate dated copy is a plain file you can open, compare and copy rows from.

## What the script does

- Copies your spreadsheet into a Drive folder called "Sheet backups".
- Names each copy with the sheet name and the date, so they sort in order.
- Keeps the newest 30 copies and moves older ones to the Drive trash.
- Runs by itself once a night.

It uses `makeCopy(name, destination)`, which Google documents on its [Apps Script File reference](https://developers.google.com/apps-script/reference/drive/file), together with `setTrashed(true)` for cleaning up. That page also notes that only the owner of a file may trash it, which matters for the cleanup step: run the script from the account that owns the backup folder.

## Step 1: Create the folder

In Google Drive, create a folder named `Sheet backups`. Keep it private. A backup of customer phone numbers should not be shared by link.

## Step 2: Paste the script

Open your orders sheet, go to **Extensions → Apps Script**, delete the sample code and paste this:

```javascript
const BACKUP_FOLDER_NAME = 'Sheet backups';
const KEEP_COPIES = 30;

function backupThisSheet() {
  const ss = SpreadsheetApp.getActiveSpreadsheet();
  const file = DriveApp.getFileById(ss.getId());
  const folder = getOrCreateFolder_(BACKUP_FOLDER_NAME);

  const stamp = Utilities.formatDate(new Date(), Session.getScriptTimeZone(), 'yyyy-MM-dd');
  const prefix = file.getName() + ' - backup ';
  const copyName = prefix + stamp;

  // Do not make two copies on the same day if you run it by hand twice.
  const existing = folder.getFilesByName(copyName);
  if (!existing.hasNext()) {
    file.makeCopy(copyName, folder);
  }

  trimOldCopies_(folder, prefix);
}

function trimOldCopies_(folder, prefix) {
  const copies = [];
  const files = folder.getFiles();
  while (files.hasNext()) {
    const f = files.next();
    if (f.getName().indexOf(prefix) === 0) copies.push(f);
  }
  // Names end with yyyy-MM-dd, so sorting by name sorts by date.
  copies.sort((a, b) => (a.getName() < b.getName() ? 1 : -1));
  copies.slice(KEEP_COPIES).forEach(f => f.setTrashed(true));
}

function getOrCreateFolder_(name) {
  const folders = DriveApp.getFoldersByName(name);
  return folders.hasNext() ? folders.next() : DriveApp.createFolder(name);
}

function setupNightlyBackup() {
  const already = ScriptApp.getProjectTriggers()
    .some(t => t.getHandlerFunction() === 'backupThisSheet');
  if (!already) {
    ScriptApp.newTrigger('backupThisSheet')
      .timeBased()
      .everyDays(1)
      .atHour(3)
      .create();
  }
  backupThisSheet(); // first backup right now
}
```

Only copies whose name starts with your sheet's name and "- backup " are ever touched, so other files in the folder are safe.

## Step 3: Run it once

In the function dropdown pick `setupNightlyBackup` and press **Run**. Google will ask you to authorize access to Drive and Sheets. That is expected: the script is copying a file. Because it is your own script in your own account, you may see an "unverified app" screen. Continue only if you pasted the code yourself.

Open Drive. You should see `Sheet backups` with the first copy inside. From now on a new one appears each night, at some point in the hour after 3 a.m. in the script's time zone. If the time zone is wrong, set it under **Project Settings** in the Apps Script editor.

## Step 4: Test a restore before you need one

A backup you have never opened is a hope, not a backup. Do this once:

1. Open last night's copy.
2. Select the rows you need, copy them, and paste into the live sheet.
3. Check that formulas and dates came through correctly.

If your sheet uses formulas that refer to other files, check that those still work in the copy.

## Things that can go wrong

**The account matters.** The script runs as the person who created the trigger. If that person leaves the business and their account is closed, backups stop. Use the business owner's account, not a helper's.

**Storage.** Native Google Sheets files do not count toward Drive storage, according to the same Google reference page, which says Workspace application files return `0` bytes. Even so, thirty copies of a big sheet add clutter, so lower `KEEP_COPIES` if you like.

**Form-connected sheets.** A copy is a snapshot. Do not point your Google Form at the backup. Your form keeps writing to the original, and the copy is only for rescue.

**Customer data.** Copies contain the same personal data as the original. Keep the folder private and delete copies you no longer need.

## A weekly habit that costs one minute

Once a week, open the newest backup and glance at the row count against the live sheet. A big drop means something was deleted. If you also use a [daily orders summary on Telegram](/blog/google-sheet-daily-orders-summary-telegram/), the count in that message gives you a second check each morning. And if you track deposits in the sheet, the [bank transfer tracking sheet](/blog/bank-transfer-payment-tracking-google-sheet-telegram-reminder/) is exactly the kind of file you cannot afford to lose.

For bigger businesses, or when many staff edit at once, a proper database is the long-term answer. For a small bakery, caterer, clinic desk or language school, a nightly dated copy is a solid safety net. If you would like orders to arrive in a chat instead of a spreadsheet, see the open-source [Telegram order bot sample](https://github.com/depo1405/telegram-order-bot).

If you want this backup, the form and the alerts set up on your own sheet, the free demo is the easy way to see it working first, and you pay only after you approve it.
