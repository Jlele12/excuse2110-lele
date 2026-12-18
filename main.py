#!/usr/bin/env python3
"""One Line: The Funniest Excuse for Being Late to Work (u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61).

One text, 199 characters max, answering the brief in one clean shot. No
network, no randomness: every run writes the same text so both graded runs
match byte for byte.
"""
import pathlib

LINE = (
    "My dog ate my deadline: he watched me schedule it, buried it in the yard, and now I dig every morning hoping to dig up some motivation."
)

out = pathlib.Path("/output")
out.mkdir(parents=True, exist_ok=True)
entry_path = out / "entry.txt"
entry_path.write_text(LINE + "\n", encoding="utf-8")
print(LINE)
