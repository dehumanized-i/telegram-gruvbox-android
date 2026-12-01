#!/usr/bin/env python3
"""Build gruvbox.attheme for Telegram Android from palette.json."""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PALETTE_FILE = ROOT / "palette.json"
OUTPUT_FILE = ROOT / "gruvbox.attheme"


def hex_to_argb_int(hex_str: str) -> int:
    """Convert #RRGGBB or #RRGGBBAA (RGBA) hex string to signed 32-bit ARGB int."""
    h = hex_str.lstrip("#")
    if len(h) == 6:
        r, g, b, a = int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), 255
    elif len(h) == 8:
        r, g, b, a = int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), int(h[6:8], 16)
    else:
        raise ValueError(f"Unsupported hex color format: {hex_str}")
    val = (a << 24) | (r << 16) | (g << 8) | b
    return val - 0x100000000 if val >= 0x80000000 else val


def main() -> None:
    data = json.loads(PALETTE_FILE.read_text(encoding="utf-8"))
    palette = data.get("palette", {})
    theme = data["theme"]

    lines = []
    for key, raw_val in theme.items():
        if isinstance(raw_val, int):
            val = raw_val
        else:
            hex_val = palette.get(raw_val, raw_val)
            val = hex_to_argb_int(hex_val)
        if not (-2147483648 <= val <= 2147483647):
            raise ValueError(f"Value out of 32-bit signed range for {key}: {val}")
        lines.append(f"{key}={val}")

    OUTPUT_FILE.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    print(f"Built {OUTPUT_FILE.name} ({len(lines)} keys)")


if __name__ == "__main__":
    main()
