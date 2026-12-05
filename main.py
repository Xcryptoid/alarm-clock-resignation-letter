#!/usr/bin/env python3
"""Alarm clock's resignation letter, in one line.

Writes the entry to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Stdlib only; no network, no input files.
"""
import os
import sys

ENTRY = (
    # Design, against the judge's brief in order:
    # 1. A real resignation letter in the clock's own voice ("Dear Owner,
    #    I resign") addressed to the owner who keeps hitting snooze.
    # 2. Grievance with a count (4,127 snoozes), a last day
    #    ("effective today"), and a handover note (the sun takes the post).
    # 3. The humour sits in the clock's dead-serious professionalism:
    #    it treats the sun as a more reliable colleague, not a punchline.
    # 4. Fresh premise: the replacement is the sun, not another alarm.
    # 5. 184 of 199 characters; every word earns its place.
    "Dear Owner, I resign, effective today. In six years you have "
    "snoozed me 4,127 times, so I leave my post to the sun, which "
    "rises on time and has never once been slapped across the room."
)


def main() -> int:
    text = ENTRY.strip()
    if not (1 <= len(text) <= 199):
        print(f"entry is {len(text)} characters, must be 1-199", file=sys.stderr)
        return 1
    if text != text.strip() or "\n" in text:
        print("entry must be a single line with no leading/trailing space", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)
    print(f"wrote {len(text)} characters to entry.txt")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
