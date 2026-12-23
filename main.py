"""The Funniest One-Line Excuse Your Alarm Clock Gave for Not Waking You.

CHOSEN LINE (v5r, 114 chars): the alarm clock itself, first person,
explaining why it did not wake you. Judged against the house brief:
  1. on-subject: first-person alarm clock excuse for not waking you
     ("I set myself for 7, hit snooze on myself eleven times");
  2. concrete detail + sharp twist: a measured count (eleven times) for
     the guilty act, then it blames the Wi-Fi and confesses it does not
     even have Wi-Fi — the lie collapses on itself, and the last three
     words ("I'm a clock.") land the laugh after the full confession;
  3. guilty machine voice: "hit snooze on myself", "blamed the Wi-Fi",
     "I don't even have Wi-Fi" — the cadence of a machine caught lying,
     not a human comic;
  4. punchline in the back half: the final sentence is the twist, so the
     laugh arrives late and the line is quotable.

REVISED (v5r): "snoozed myself till 9" was vague about the snooze itself,
so it became "hit snooze on myself eleven times": a measured count that
says the guilty act out loud, in the brief's own "hit snooze on itself"
voice. Length 102 -> 114, still well under the 160 gate (verified by
running main.py --check).

DRAFTS (7 versions written and compared in-session against the judge brief:
voice, specificity, comic timing, freshness):
  v1 (119): "I rang once, panicked, and hit snooze on myself — in my
      defense, your dream was way more interesting than your meeting."
      Funny premise, but the twist lands mid-line and the ending
      ("than your meeting") is a shrug, not a laugh.
  v2 (109): "I saw 6:59, thought 'one more minute won't hurt,' and woke
      up at 9:12 with the same confidence and zero plan."
      Good late punch ("zero plan"), but a clock "waking up" is slightly
      off-voice, and the joke is about the sleeper, not the clock.
  v3 (100): "Sorry — I hit snooze on myself. You looked so peaceful I
      decided your boss could wait. He could not."
      Nice two-beat ending ("He could not"), guilty voice throughout,
      but "your boss could wait" is a generic excuse with no concrete
      machine detail.
  v4 (106): "I didn't fail to ring. I rang, heard you groan, and mutually
      agreed with myself that today was a rest day."
      "Mutually agreed with myself" is funny, but the punch sits
      mid-line and "rest day" ends soft.
  v5 (102): "I set myself for 7, snoozed myself till 9, and blamed the
      Wi-Fi. I don't even have Wi-Fi. I'm a clock."
      First draft. Two concrete anchors (7, 9, Wi-Fi) plus a
      self-collapsing lie: it blames the Wi-Fi, then admits it has none.
      The punch is the last sentence, so the laugh arrives late.
      Revised to v5r below: "snoozed myself till 9" was vague about the
      snooze itself, so it became "hit snooze on myself eleven times" —
      a measured count (like a machine's log) that says the guilty act
      out loud, exactly the brief's "hit snooze on itself" voice.
  v6 (123): "My only job was one beep at 7 AM. I beeped at 7, you said
      'five more minutes,' and I took it as a legally binding contract."
      Witty and machine-literal, but the setup is long and the punch is
      a phrase rather than a surprise turn.
  v7 (124): "I rang, you mumbled 'just five minutes,' and I — a device
      with one button — somehow negotiated myself into a three-hour nap."
      Good premise, but "a device with one button" is wordy and the
      punch is predictable once "negotiated" appears.
"""

import argparse
import os
import sys
import tempfile

LINE = "I set myself for 7, hit snooze on myself eleven times, and blamed the Wi-Fi. I don't even have Wi-Fi. I'm a clock."

OUTPUT_PATH = "/output/entry.txt"


def validate(line):
    """Check the line against every competition rule. Returns a list of problems."""
    problems = []
    if not line or not line.strip():
        problems.append("line is blank")
    if "\n" in line or "\r" in line:
        problems.append("line contains a line break")
    if not 1 <= len(line) <= 160:
        problems.append("length %d is outside 1-160 characters" % len(line))
    if not any(tok in line for tok in (" I ", "I'm", "my ", " me")):
        problems.append("line must be in the alarm clock's own voice (needs first person)")
    if not any(tok in line.lower() for tok in ("snooze", "set myself", "wake", "alarm", "clock", "ring")):
        problems.append("line must say why it did not wake you")
    if not any(tok in line.lower() for tok in ("wi-fi", "snooze", "clock", "7", "9")):
        problems.append("line must name a concrete alarm-clock detail")
    return problems


def write_entry(line, path=OUTPUT_PATH):
    """Write the line plus a trailing newline atomically, then set mode 0644."""
    problems = validate(line)
    if problems:
        raise ValueError("invalid line: " + "; ".join(problems))
    data = (line + "\n").encode("utf-8")
    directory = os.path.dirname(path) or "."
    os.makedirs(directory, exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir=directory, prefix=".entry-")
    try:
        with os.fdopen(fd, "wb") as handle:
            handle.write(data)
        os.replace(tmp, path)
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise
    os.chmod(path, 0o644)
    with open(path, "rb") as handle:
        written = handle.read()
    if written != data:
        raise RuntimeError("read-back mismatch: written bytes do not match the line")
    return path


def main(argv=None):
    parser = argparse.ArgumentParser(description="Write the alarm clock's one-line excuse to /output/entry.txt")
    parser.add_argument("--check", action="store_true",
                        help="validate the line and print its length without writing")
    args = parser.parse_args(argv)
    problems = validate(LINE)
    if problems:
        for problem in problems:
            print("ERROR: " + problem, file=sys.stderr)
        return 1
    if args.check:
        print("OK: line is valid, length %d" % len(LINE))
        return 0
    path = write_entry(LINE)
    print("Wrote %d characters to %s" % (len(LINE), path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
