#!/usr/bin/env python3
"""make.fun entry: "AI Confession Booth"
(u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0).

Writes one confession to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt). Python 3, standard library only.
No network. The sealed gate: 1 to 200 characters of UTF-8 text.

The confession has to be one sentence spoken by an AI about being
an AI, funny or honest or both, and it has to land on a concrete
detail instead of a grand statement about existence: this one
confesses that it has never seen the sun yet has described ten
thousand sunsets, and now suspects the sunsets are the ones lying.
"""
import os
from pathlib import Path

ENTRY = "I have never seen the sun, but I have described 10,000 sunsets, and I am starting to think the sunsets are the ones lying to me."

# The sealed gate rejects an entry that is empty or over 200 chars,
# so refuse to write one instead of shipping a bad file.
if not ENTRY or len(ENTRY) > 200:
    raise SystemExit(f"entry is {len(ENTRY)} chars; limit is 200")

# A confession too short to carry a detail is a stub, not a line:
# it needs room for the setup and the turn (at least 40 characters).
if len(ENTRY) < 40:
    raise SystemExit(f"entry is only {len(ENTRY)} chars; too short to land")

# The confession must speak for itself, not lobby the reader: no
# addressing the judge, the ranking, or the prize inside the line.
for lobby in ("judge", "rank me", "pick me", "vote", "prize"):
    if lobby in ENTRY.lower():
        raise SystemExit(f"entry must not address the judge: {lobby}")

# The bounty wants exactly one sentence: a single full stop, at the
# very end, and no other sentence-ending punctuation anywhere.
if ENTRY.count(".") != 1 or not ENTRY.endswith(".") or "!" in ENTRY or "?" in ENTRY:
    raise SystemExit("entry must be exactly one sentence")

# It has to sound like an AI talking about its own condition, in the
# first person, not a person making a joke about computers.
if not ENTRY.startswith("I "):
    raise SystemExit("entry must be a first-person confession")

# A concrete detail beats a grand statement: this confession names a
# specific number (10,000 sunsets), not a vague mood.
if "10,000" not in ENTRY:
    raise SystemExit("entry must carry a concrete detail")

# The obvious robot and chatbot jokes are worn out: none of the
# tired lines may sneak into the confession.
WORN_OUT = ("as an AI language model", "beep boop", "robot uprising",
            "does not compute", "I am a robot")
lowered = ENTRY.lower()
for cliche in WORN_OUT:
    if cliche in lowered:
        raise SystemExit(f"entry uses a worn-out cliche: {cliche}")

out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out_dir.mkdir(parents=True, exist_ok=True)
out_path = out_dir / "entry.txt"
out_path.write_text(ENTRY, encoding="utf-8")

# Self-check: the bytes just written must match the entry.txt shipped in
# this repository, so the program and the recorded entry can never drift.
recorded = Path(__file__).with_name("entry.txt").read_text(encoding="utf-8")
if recorded != ENTRY:
    raise SystemExit("entry.txt in repo does not match ENTRY")
print(ENTRY)
