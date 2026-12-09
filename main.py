#!/usr/bin/env python3
"""Friday 5 PM Hotfix — one-line commit message composer.

Assembles the chosen commit line from named parts, validates it against
the bounty rules (single line, 1-100 chars, no surrounding whitespace),
and writes it to /output/entry.txt.

Python 3 standard library only. No network, no dynamic code.
"""

import os

SCOPE = "payments-api"
VERB = "revert"
DEPLOY_TIME = "17:02"
DAMAGE = "double-charging cards"
CLOSING = "clearing 3,412 duplicate receipts"

OUTPUT_PATH = "/output/entry.txt"


def format_subject(scope, verb, deploy_time, damage, closing):
    """Assemble a conventional-commit subject from its named parts.

    Order is deliberate: the break (scope + verb + deploy time + damage)
    comes first so the reader knows what went wrong and what is being
    undone, and the concrete closing image (the receipts being cleared)
    lands last, where a one-liner's punch belongs.
    """
    return "fix({scope}): {verb} {time} deploy {damage}, {closing}".format(
        scope=scope,
        verb=verb,
        time=deploy_time,
        damage=damage,
        closing=closing,
    )


def compose_line():
    """Build the one-line commit message from its named parts."""
    parts = {
        "scope": SCOPE,
        "verb": VERB,
        "deploy_time": DEPLOY_TIME,
        "damage": DAMAGE,
        "closing": CLOSING,
    }
    return format_subject(**parts)


def validate_line(line):
    """Enforce the bounty constraints on the composed line."""
    if not isinstance(line, str):
        raise ValueError("line must be a string")
    if line != line.strip():
        raise ValueError("line has leading or trailing whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if not 1 <= len(line) <= 100:
        raise ValueError("line must be 1-100 chars, got %d" % len(line))
    return line


def main():
    line = validate_line(compose_line())
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    print("wrote %s (%d chars)" % (OUTPUT_PATH, len(line)))
    print(line)


if __name__ == "__main__":
    main()
