#!/usr/bin/env python3
"""Madam Moiselle DIY perfume recipe entry.

Writes one short 'inspired by' DIY recipe for Madam Moiselle perfume,
faithful to its public scent notes, to /output/entry.txt.

SPDX-License-Identifier: MIT
"""

import hashlib
import os
from pathlib import Path

# Public notes for Madam Moiselle (from the competition kit):
#   top:   orange, mandarin, bergamot, orange blossom
#   heart: Turkish rose, jasmine, ylang ylang, mimosa
#   base:  patchouli, white musk, vanilla, vetiver, tonka, opoponax
#
# The recipe below is an original at-home recreation built from those
# notes only; the commercial formula is proprietary.

ENTRY = (
    "Madam Moiselle DIY (inspired by): in 10ml alcohol, 2 drops orange, "
    "mandarin, bergamot, orange blossom; 1 drop Turkish rose, jasmine, "
    "ylang ylang, mimosa, patchouli, white musk, vanilla, vetiver, tonka, "
    "opoponax. Shake; macerate 2 wks, strain. "
    "Patch-test; keep off eyes, flame."
)

# The gate requires 1-280 UTF-8 characters, not only whitespace.
MAX_CHARS = 280


def build_entry() -> str:
    """Return the recipe text, validated against the gate limits."""
    text = ENTRY
    if not text.strip():
        raise ValueError("entry is empty")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over {MAX_CHARS}")
    return text


def main() -> None:
    text = build_entry()
    output = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(text, encoding="utf-8")
    digest = hashlib.sha256(text.encode("utf-8")).hexdigest()
    print(f"wrote {output} ({len(text)} chars, sha256 {digest})")


if __name__ == "__main__":
    main()
