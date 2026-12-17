#!/usr/bin/env python3
"""Cold-Email Subject Line Formula entry.

Writes the entry text to /output/entry.txt after checking it against
the bounty rules: one line, no padding, at most 280 characters and
fewer than 40 words, carrying both the reusable formula and one
filled example. The file is read back afterwards so a silent write
failure cannot produce a wrong entry.
"""

import os
import sys

CHAR_LIMIT = 280
WORD_LIMIT = 39  # bounty says fewer than 40 words
TARGET = "/output/entry.txt"

# "The 3-Line Math" — 208 of 280 characters, 31 words. The formula
# pairs a specific observed detail with its monthly cost, then asks
# permission for a short calculation; the example fills every slot
# with concrete numbers instead of placeholders.
ENTRY = (
    "Formula: [Name] — noticed [specific detail]; that's usually "
    "[cost]/month. Want the 3-line math? Example: Priya — noticed 3 "
    "broken links on your pricing page; that's usually $4,700/month. "
    "Want the 3-line math?"
)


def rule_violations(text):
    """Collect every bounty-rule violation in text; empty means valid."""
    violations = []
    if not text.strip():
        violations.append("entry is empty")
    if "\n" in text or "\r" in text:
        violations.append("entry is not a single line")
    if text != text.strip():
        violations.append("entry has leading or trailing whitespace")
    if len(text) > CHAR_LIMIT:
        violations.append(
            f"entry is {len(text)} characters, limit is {CHAR_LIMIT}"
        )
    words = len(text.split())
    if words > WORD_LIMIT:
        violations.append(f"entry is {words} words, limit is {WORD_LIMIT}")
    if "Formula:" not in text or "Example:" not in text:
        violations.append("entry needs both a Formula: and an Example:")
    return violations


def main():
    violations = rule_violations(ENTRY)
    if violations:
        for violation in violations:
            print(f"error: {violation}", file=sys.stderr)
        return 1

    parent = os.path.dirname(TARGET)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(TARGET, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)

    with open(TARGET, encoding="utf-8") as handle:
        if handle.read() != ENTRY:
            print("error: file on disk differs from the entry", file=sys.stderr)
            return 1

    print(
        f"wrote {len(ENTRY)}/{CHAR_LIMIT} characters, "
        f"{len(ENTRY.split())} words to {TARGET}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
