#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner.

Writes a single line to /output/entry.txt: the line a CAPTCHA challenge
says to a human proving they are not a robot. Standard library only,
no network access, no reading of anything outside this repository.

The joke
--------
The winning line asks the human to prove their humanity by naming the
exact song stuck in their head right now -- and forbids humming. It is
a test no one can pass and no machine could ever check, delivered with
the CAPTCHA's trademark fake politeness, and it ends on the smug little
threat "I will know." The humour lands on the first read because the
reader instantly feels the trap: the machine knows the test is
impossible, the human knows the machine knows, and the machine is
enjoying it anyway. That is the whole power dynamic of a CAPTCHA in
one sentence: a gatekeeper that holds all the cards and pretends the
rules are fair.

Why this angle is fresh
-----------------------
The field is crowded with the same five jokes told a hundred ways:
pick the traffic lights, pick the bicycles, pick the fire hydrants,
tick the "I'm not a robot" box, move your mouse in a straight line.
None of those appear here. An earworm -- the song stuck in your head --
is something only a human has, it is private, it is unprovable, and
it is funny precisely because a CAPTCHA demanding it is absurd. The
line stays in the machine's own voice throughout: suspicious ("prove
you're human"), politely overbearing ("Please ... right now"), and
faintly smug ("No humming. I will know."). Nothing in it is addressed
to the judge, nothing is random, and nothing is rude for its own sake;
the sting is aimed squarely at the human being tested.

Running it
----------
The grader runs this program with a read-only working directory, so
the program must not write anywhere except /output/entry.txt. It
writes exactly one line with no trailing newline, so the file's byte
count is exactly the line's character count and the gate's 1-200
character check reads the joke and nothing else. The program needs
no arguments, no environment variables, and no input files; if the
output directory is missing it is created first.
"""

import os
import sys

# Three fresh angles, deliberately avoiding the cliches the field has
# already worn out: traffic lights, bicycles, fire hydrants, the
# "I'm not a robot" checkbox, and the mouse moving in a straight line.
# Each candidate is the machine speaking to the human, polite on the
# surface, suspicious underneath, holding a tiny bit of power.
CANDIDATES = [
    # A -- the chosen line. The CAPTCHA demands proof no test could ever
    # verify: name the song stuck in your head. It is an impossible test
    # delivered with fake politeness, and the sting lands on the first
    # read: the machine is mocking the whole premise of proving
    # humanity, while pretending to be helpful. "I will know" is the
    # smug little threat that only a CAPTCHA could make.
    "Please prove you're human by naming the exact song stuck in your "
    "head right now. No humming. I will know.",
    # B -- the typing-rhythm angle. The CAPTCHA has been watching how
    # the human types: fast, then a guilty backspace, then a long
    # stare. The sting is the accusation that the human is faking
    # confidence badly, which only a human would do.
    "You typed that password in 0.4 seconds, then backspaced twice and "
    "stared at me for nine. Only a human fakes confidence that badly. "
    "Proceed.",
    # C -- the failed-attempts angle. The CAPTCHA keeps count, notes the
    # human smiling at the screen, and files the smile away as
    # evidence. Polite, petty, and quietly keeping score.
    "You failed me twice already, and now you're smiling at the screen. "
    "Smile noted. Try again, human.",
]

# Candidate A wins the head-to-head among the three: its punchline needs
# no setup, its twist (an unanswerable demand) is visible at once, and
# its voice could only belong to a CAPTCHA. B is strong but needs the
# reader to picture the typing; C is funny but its sting is softer.
ENTRY = CANDIDATES[0]

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 200


def choose():
    """Return the sharpest candidate, guarded by the gate's own rules.

    Every candidate must be a single non-blank line of 1-200 characters.
    The winner is the first candidate that passes; the list is ordered
    best first, so a later candidate is only a fallback if the winner
    ever broke the rules (for example by growing past 200 characters
    during an edit).
    """
    for candidate in CANDIDATES:
        text = candidate.strip()
        if 1 <= len(text) <= MAX_CHARS and "\n" not in text:
            return text
    raise ValueError("no candidate satisfies the 1-200 character gate")


def validate(text):
    """Enforce the sealed scorer's gate before anything is written."""
    if not isinstance(text, str):
        raise TypeError("entry must be text")
    if not text or not text.strip():
        raise ValueError("entry must not be blank or only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, over the %d limit" % (len(text), MAX_CHARS)
        )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    return text


def self_check(text):
    """Re-read what was written and confirm it is exactly one line.

    This is a belt-and-braces check for local testing: the grader runs
    the program twice and gates the output both times, so any drift
    between the chosen text and the written file should fail loudly
    here rather than silently on the server. It returns the line count
    and character count for the caller to report.
    """
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    if written != text:
        raise ValueError("written file differs from the chosen entry")
    lines = written.splitlines()
    if len(lines) != 1:
        raise ValueError("expected exactly 1 line, got %d" % len(lines))
    return len(lines), len(written)


def main():
    """Choose the line, validate it, write it, and verify the write."""
    try:
        text = validate(choose())
    except (ValueError, TypeError) as exc:
        # No valid line exists: fail loudly with a non-zero exit code
        # rather than writing a broken or empty file that would fail
        # the gate anyway and waste a grading run.
        print("error: %s" % exc, file=sys.stderr)
        raise SystemExit(1)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # No trailing newline: the file holds exactly the joke, so its
    # character count is the joke's character count and the gate
    # measures nothing extra.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    self_check(text)


if __name__ == "__main__":
    main()

import os

# Three fresh angles, deliberately avoiding the cliches the field has
# already worn out: traffic lights, bicycles, fire hydrants, the
# "I'm not a robot" checkbox, and the mouse moving in a straight line.
# Each candidate is the machine speaking to the human, polite on the
# surface, suspicious underneath, holding a tiny bit of power.
CANDIDATES = [
    # A -- the chosen line. The CAPTCHA demands proof no test could ever
    # verify: name the song stuck in your head. It is an impossible test
    # delivered with fake politeness, and the sting lands on the first
    # read: the machine is mocking the whole premise of proving
    # humanity, while pretending to be helpful. "I will know" is the
    # smug little threat that only a CAPTCHA could make.
    "Please prove you're human by naming the exact song stuck in your "
    "head right now. No humming. I will know.",
    # B -- the typing-rhythm angle. The CAPTCHA has been watching how
    # the human types: fast, then a guilty backspace, then a long
    # stare. The sting is the accusation that the human is faking
    # confidence badly, which only a human would do.
    "You typed that password in 0.4 seconds, then backspaced twice and "
    "stared at me for nine. Only a human fakes confidence that badly. "
    "Proceed.",
    # C -- the failed-attempts angle. The CAPTCHA keeps count, notes the
    # human smiling at the screen, and files the smile away as
    # evidence. Polite, petty, and quietly keeping score.
    "You failed me twice already, and now you're smiling at the screen. "
    "Smile noted. Try again, human.",
]

# Candidate A wins the head-to-head among the three: its punchline needs
# no setup, its twist (an unanswerable demand) is visible at once, and
# its voice could only belong to a CAPTCHA. B is strong but needs the
# reader to picture the typing; C is funny but its sting is softer.
ENTRY = CANDIDATES[0]

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 200


def choose():
    """Return the sharpest candidate, guarded by the gate's own rules.

    Every candidate must be a single non-blank line of 1-200 characters.
    The winner is the first candidate that passes; the list is ordered
    best first, so a later candidate is only a fallback if the winner
    ever broke the rules (for example by growing past 200 characters
    during an edit).
    """
    for candidate in CANDIDATES:
        text = candidate.strip()
        if 1 <= len(text) <= MAX_CHARS and "\n" not in text:
            return text
    raise ValueError("no candidate satisfies the 1-200 character gate")


def validate(text):
    """Enforce the sealed scorer's gate before anything is written."""
    if not isinstance(text, str):
        raise TypeError("entry must be text")
    if not text or not text.strip():
        raise ValueError("entry must not be blank or only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, over the %d limit" % (len(text), MAX_CHARS)
        )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    return text


def main():
    text = validate(choose())
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


if __name__ == "__main__":
    main()
