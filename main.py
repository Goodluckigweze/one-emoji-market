#!/usr/bin/env python3
"""One Emoji for the Market Today — throw a life raft.

5 December 2026: Bitcoin flash-crashed to $41,541 in minutes (lowest since
January 2024), ~$3.8B of positions liquidated, 510K traders wiped out.
Liquidation day is drowning day. The entry is one glyph: U+1F6DF LIFE
BUOY — a raft, thrown to a market going under. It reads instantly, with
no caption or decoding needed.

The entry is one glyph: U+1F6DF LIFE BUOY.
"""

import os

EMOJI = "\U0001F6DF"  # 🛟 life buoy — liquidation day is drowning day


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(EMOJI)
    # Self-verify: the gate requires 1-280 chars of UTF-8 text, and the
    # tie-break favours fewer bytes — so the file must be exactly one
    # codepoint, four bytes, with no trailing newline.
    with open("/output/entry.txt", "rb") as f:
        data = f.read()
    assert data == EMOJI.encode("utf-8"), f"output mismatch: {data!r}"
    assert len(data) == 4, f"expected 4 bytes, got {len(data)}"


if __name__ == "__main__":
    main()
