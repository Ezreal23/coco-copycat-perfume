#!/usr/bin/env python3
"""Write a short DIY perfume recipe entry for make.fun."""
import os
from pathlib import Path

ENTRY = """Bright Patchouli Rose — inspired-by, not a copy

Yield: 10ml spray. You need a 10ml glass spray bottle, perfumer's alcohol (or 95% vodka), and a pipette.

Add in order: 12 drops Sicilian orange oil, 10 drops bergamot FCF oil, 8 drops lychee fragrance oil, 10 drops May rose oil, 8 drops jasmine oil, 6 drops patchouli oil, 3 drops vetiver oil, 4 drops vanilla fragrance oil, 3 drops white musk fragrance oil.

Top up with 8ml alcohol; shake 30 seconds. Rest sealed in a dark, cool place 7 days, shaking daily. Then top to 10ml with alcohol and rest 48 hours more. Label with the date, patch-test first, then spray pulse points. Citrus sparkle first, rosy-lychee heart, warm patchouli-musk drydown.
"""


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    path = output_dir / "entry.txt"
    path.write_text(ENTRY, encoding="utf-8")

    raw = path.read_bytes()
    text = raw.decode("utf-8")  # raises if not valid UTF-8
    assert text.endswith("\n") and not text.endswith("\n\n"), "need exactly one trailing newline"
    body = text[:-1]
    assert 1 <= len(body) <= 800, f"entry length {len(body)} outside 1-800"
    assert text == ENTRY
    print(f"Wrote {path} ({len(body)} chars)")


if __name__ == "__main__":
    main()
