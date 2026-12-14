---
title: "Uninstalling"
description: "How to remove {product} from your PC, delete your settings and the AI model too, and what to do about your Pro subscription first."
section: "Fixing problems"
order: 12
---

You can remove {product} from your PC at any time. It takes a minute.

## Before you uninstall

- **Your subscription:** uninstalling doesn't cancel Pro. To stop paying, cancel on [your account page]({accountUrl}). See [Cancelling and refunds](/docs/cancel-and-refund).
- **Your licence:** to free this PC's place on your licence, remove it first in **Settings › Account**. See [Moving to a new PC](/docs/new-pc).

## Uninstall {product}

1. Right-click the {product} icon in the system tray and choose **Quit**.
2. Open Windows **Settings › Apps › Installed apps**. On Windows 10, open **Settings › Apps › Apps & features**.
3. Find {product} in the list.
4. Click **…** next to it (on Windows 10, click the app name), then click **Uninstall**.

Uninstalling closes {product}, stops it starting with Windows, and deletes the app and the AI model it downloaded.

## Remove your settings and dictionary

Uninstalling keeps your settings and your dictionary, in case you install {product} again. To delete them too:

1. Open File Explorer.
2. Type `%APPDATA%` in the address bar and press **Enter**.
3. Delete the `{appFolder}` folder.

This also deletes the words and phrases {product} learnt from your typing.

## The AI model

You don't need to delete the AI model yourself: uninstalling removes it, with the app, from `%LOCALAPPDATA%\{appFolder}`.

## The Visual C++ runtime

If {product} installed the Microsoft Visual C++ runtime, it stays on your PC. Other programs use it too, so leave it in place.

Still stuck? Email {supportEmail}.
