# Telegram Gruvbox (Android)

Gruvbox dark theme for Telegram on Android, ported from the desktop theme [indev29/telegram-gruvbox](https://github.com/indev29/telegram-gruvbox).

## Installation

Just click on this link: https://t.me/addtheme/eH5MSwrcjO16WrxE

You could also follow the steps below:

1. Download `gruvbox.attheme` from the release page.
2. Send `gruvbox.attheme` to your **Saved Messages** in Telegram on Android.
3. Tap the file in Telegram to preview it, then tap **Apply**.

## Customization & Manual Build

Android `.attheme` files store colors as signed 32-bit ARGB integers. To make editing easier, all hex definitions live in `palette.json` and compile via `build.py` (Python 3 standard library only, no extra packages required):

```bash
git clone https://github.com/dehumanized-i/telegram-gruvbox-android.git
cd telegram-gruvbox-android
# Edit hex values in palette.json, then rebuild:
python3 build.py
```

This regenerates `gruvbox.attheme` in the repository root.

## Credits

* Upstream desktop theme: [indev29/telegram-gruvbox](https://github.com/indev29/telegram-gruvbox)
* Gruvbox Material palette accents: [sainnhe/gruvbox-material](https://github.com/sainnhe/gruvbox-material)

## License

This project is licensed under the [MIT License](https://github.com/dehumanized-i/telegram-gruvbox-android/blob/main/LICENSE).
