#!/usr/bin/env python3
"""Entry for the make.fun bounty "Funniest One-Line Review of Being Human Wins".

The whole program is deliberately tiny: it holds one product review of the
human experience as a constant, sanity-checks it against the bounty's
character cap, and writes it to entry.txt inside the output directory the
harness points us at.
"""

import os
from pathlib import Path

# The gate accepts 1..180 characters of UTF-8 text.
LIMIT = 180

REVIEW = (
    "Three stars: incredible graphics, terrible battery life, and the "
    "subscription auto-renews into back pain. Would not recommend to my "
    "enemies, yet somehow renewing daily."
)


def validated_review() -> str:
    """Return the review trimmed, after checking it fits the gate."""
    text = REVIEW.strip()
    assert "\n" not in text, "the review must stay on one line"
    assert 1 <= len(text) <= LIMIT, f"review is {len(text)} chars, cap is {LIMIT}"
    return text


def main() -> None:
    # The harness sets MAKEFUN_OUTPUT_DIR; /output is the documented default
    # when the variable is absent, so local runs behave the same way.
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(validated_review(), encoding="utf-8")
    print(f"wrote {len(validated_review())} chars to {target}")


if __name__ == "__main__":
    main()
