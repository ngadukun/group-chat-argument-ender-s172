"""The one reply that ends any group-chat argument."""

import os
from pathlib import Path

REPLY = (
    "New rule: next person to type has to re-send their whole argument "
    "as a baby-voice voice note."
)


def check(text):
    assert len(text.split()) <= 25, "reply runs past 25 words"
    assert 1 <= len(text) <= 280, "reply outside the character gate"
    assert "\n" not in text, "it has to be a single message"


def main():
    check(REPLY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or Path(__file__).resolve().parent)
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(REPLY + "\n", encoding="utf-8")
    print(REPLY)


if __name__ == "__main__":
    main()
