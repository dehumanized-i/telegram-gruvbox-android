# Telegram Gruvbox (Android)

Gruvbox dark theme for Telegram on Android, ported from the desktop theme [indev29/telegram-gruvbox](https://github.com/indev29/telegram-gruvbox) with a touch of `gruvbox-material`.

> **Note:** This is the mobile (Android `.attheme`) version of [indev29/telegram-gruvbox](https://github.com/indev29/telegram-gruvbox), preserving its color palette, flat outgoing bubbles, and solid `#282828` chat background, with boosted foreground contrast for mobile readability.

## Palette Overview

| Role | Token | Hex |
| :--- | :--- | :--- |
| Main background / Chat list | `bg0_hard` | `#1d2021` |
| Chat wallpaper / Top bar / Composer | `bg0` | `#282828` |
| Incoming message bubble | `bg0_soft` | `#32302f` |
| Active selection / Dividers / Search | `bg1` | `#3c3836` |
| Outgoing message bubble / Drawer header | `bg2` | `#504945` |
| Primary text | `fg0` | `#fbf1c7` |
| Secondary text / Timestamps / Labels | `fg2` | `#d5c4a1` |
| Muted text / Hints / Placeholders | `fg3` | `#bdae93` |
| Active accent / Reply bars / Send icon | `bright_orange` | `#fe8019` |
| Unread badge / Drafts / Alerts | `bright_red` | `#fb4934` |
| Sent & read checkmarks | `bright_yellow` | `#fabd2f` |
| Online indicator | `bright_green` | `#b8bb26` |

## Installation

1. Download `gruvbox.attheme` from the \[suspicious link removed\] page (or directly from this repository).
2. Send `gruvbox.attheme` to your **Saved Messages** in Telegram on Android.
3. Tap the file in Telegram to preview it, then tap **Apply**.

## Known Limitations

* **Redesigned profile action buttons & music pill:** Telegram Android hardcodes the translucent **Message / Mute / Call** buttons and profile music pill to white-on-translucent glass rather than reading `.attheme` keys, so they cannot be recolored by custom themes.
* **Custom chat wallpapers:** If you previously set a custom chat wallpaper in **Settings → Chat Settings → Change Chat Wallpaper**, Telegram keeps that override on top of the theme's solid `#282828` background until you reset it.

## Customization & Manual Build

Android `.attheme` files store colors as signed 32-bit ARGB integers. To make editing easier, all hex definitions live in `palette.json` and compile via `build.py` (Python 3 standard library only, no extra packages required):

```bash
git clone https://github.com/<your-username>/telegram-gruvbox-android.git
cd telegram-gruvbox-android
# Edit hex values in palette.json, then rebuild:
python3 build.py
```

This regenerates `gruvbox.attheme` in the repository root.

## Credits

* Upstream desktop theme: [indev29/telegram-gruvbox](https://github.com/indev29/telegram-gruvbox)
* Gruvbox Material palette accents: [sainnhe/gruvbox-material](https://github.com/sainnhe/gruvbox-material)

## Contribution

Spotted a UI element with low contrast or a missing key after a Telegram update? Open an issue or submit a pull request!

## License

This project is licensed under the [MIT License](https://www.google.com/search?q=LICENSE).
