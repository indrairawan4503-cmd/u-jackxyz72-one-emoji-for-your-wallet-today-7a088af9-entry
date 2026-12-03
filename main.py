"""One Emoji for Your Wallet Today — variant A: melting wealth.

Final entry: a single melting-face emoji. The wallet/portfolio is
melting away — the face says it all, no words needed.
"""

import os
import re
import unicodedata

ENTRY = "\U0001fae0"  # 🫠 melting face


def _is_single_emoji(text):
    """Gate self-check: exactly one emoji grapheme, nothing else."""
    if not text or text.strip() != text or len(text.strip()) == 0:
        return False
    # No ASCII letters, digits, punctuation, or whitespace at all.
    if re.search(r"[A-Za-z0-9\s\x00-\x2f\x3a-\x40\x5b-\x60\x7b-\x7e]", text):
        return False
    # Exactly one grapheme cluster: one code point here (U+1FAE0),
    # and it must be a symbol (So) — i.e. an emoji, not a letter/mark.
    if len(text) != 1:
        return False
    return unicodedata.category(text) == "So"


def main():
    text = ENTRY
    assert _is_single_emoji(text), "gate self-check failed: not exactly one emoji"
    assert 1 <= len(text) <= 280, "gate self-check failed: length out of range"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    try:
        with open("./entry.txt", "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        pass


if __name__ == "__main__":
    main()
