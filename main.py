#!/usr/bin/env python3
"""The 5 A.M. Alarm Clock Text-Off — make.fun one-liner entry.

Writes the winning line to /output/entry.txt (or $OUTPUT_PATH).

MOCK-JUDGE (tahap UJI) — 6 candidate lines, each scored 0-5 against the
judge's 5 criteria IN THE JUDGE'S OWN ORDER:
1. The line is something an alarm clock would text you at 5 A.M.
2. Earns a real laugh with a fresh, surprising idea (not a tired pun,
   a meme everyone knows, or a plain complaint about being tired).
3. Reads like one text message from a machine: a single short line
   ending with a period.
4. Voice fits a cheerful, faintly smug appliance that knows exactly
   what it is doing to your morning.
5. Lands on the first read, with no setup the reader has to work out.
Total /25. Craft lesson from prior wins: lead with ONE concrete
specific detail + deadpan tone, NO mocking punchline.

1. "Good morning. I rang at 4:59 just to watch you panic for a minute."
   5/5/5/5/5 = 25 — WINNER. One concrete detail (4:59, a minute early)
   does all the work: the alarm rang early ON PURPOSE to watch the
   panic. That is the smug appliance voice the brief asks for, the
   surprise lands instantly, and nobody else will write the alarm
   ringing a minute early as a prank. 66 chars.
2. "Good morning. Your dreams were lovely, and I have already deleted them."
   5/4/5/5/5 = 24 — Fresh and smug, but "dreams" overlaps our own
   earlier alarm entry ("dreams filed a noise complaint"), and
   "deleted them" is a shade darker than the brief's cheerful voice.
3. "Rise and shine. I already told your bed you are leaving it."
   5/4/5/4/5 = 23 — Smug and instant, but "told your bed" is abstract;
   the punch is softer than candidate 1's timed prank.
4. "Good morning. Your bed sends its regards and its resignation."
   5/4/5/4/4 = 22 — Cute, but "resignation" needs a beat to parse and
   the joke is a wordplay, not a surprising idea.
5. "Rise and shine. Your snooze button called in sick today."
   5/3/5/4/5 = 22 — The brief warns fresh jokes beat familiar
   snooze-button material; this is snooze-button material with a
   twist, not a fresh idea.
6. "Good morning. I have been awake since 4:30 and I am not even tired."
   5/3/5/4/5 = 22 — Smug, but it is a brag about not being tired,
   a short step from the plain tired-complaint the brief penalises,
   and it has no surprising idea.

WINNER CHOSEN: candidate 1. Highest total (25/25), the only line where
every criterion scores full marks: unmistakably an alarm texting at
5 A.M., a fresh prank premise (rang at 4:59 on purpose), a single
machine-text line ending with a period, the cheerful smug appliance
voice, and an instant landing. 66 chars — well under the 140-char
gate, and shorter helps the ranking tie-break (on equal Judge win
rate the smaller text places first).
"""

import os
from pathlib import Path

ENTRY = "Good morning. I rang at 4:59 just to watch you panic for a minute."


def main() -> None:
    line = ENTRY.strip()
    assert line, "entry must not be blank"
    assert "\n" not in line and "\r" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 140, "entry must be 1-140 characters"
    assert line.endswith("."), "entry must end with a period"

    out_path = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(line + "\n", encoding="utf-8")

    # Round-trip verification: re-read and confirm the file matches ENTRY.
    content = out_path.read_text(encoding="utf-8").rstrip("\n")
    assert content == line, "round-trip mismatch: file does not match ENTRY"
    assert "\n" not in content and "\r" not in content, "file must contain one line"
    assert 1 <= len(content) <= 140, "file content must be 1-140 characters"

    print(f"Wrote {len(content)} chars, {len(content.split())} words to {out_path}")


if __name__ == "__main__":
    main()
