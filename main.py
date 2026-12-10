"""Write one short, warm letter to a friend after their first crypto mistake.

The program writes the letter to /output/entry.txt (or the path in the
OUTPUT_PATH environment variable). The letter is a single fixed text:
one concrete mistake, one honest lesson, real encouragement.
"""

import os

LETTER = (
    "Hey \u2014 I heard you sold at 3 a.m. The chart was bleeding, your heart "
    "was pounding, and hitting sell felt like the only way to make the fear "
    "stop. Then morning came, the price bounced, and the regret was worse "
    "than the fear. I have been there, refreshing a screen at 3 a.m., sure "
    "I was saving myself.\n"
    "\n"
    "Here is the one thing I learned the hard way: never make a money "
    "decision at 3 a.m. Fear at night is louder than it deserves to be. "
    "Sleep on it \u2014 if it still feels right in the morning, decide then, "
    "with a clear head.\n"
    "\n"
    "You did not lose your nerve. You lost some money, and it hurts. But you "
    "are still here, and the next time fear shouts at 3 a.m., you will know "
    "its voice. That is worth something."
)

MAX_CHARS = 700

# Words that turn a warm letter into a slogan or a lecture. A letter that
# carries any of them has drifted off voice and needs a rewrite.
BANNED_WORDS = (
    "synergy",
    "hustle",
    "moon",
    "diamond hands",
    "to the moon",
    "never give up",
    "stay strong",
    "grind",
    "wen lambo",
    "financial freedom",
)

# Markers of a lesson being taught. Exactly one lesson may appear.
LESSON_MARKERS = (
    "one thing i learned",
    "the lesson is",
    "here is what i learned",
)


def audit_letter(text):
    """Check the letter against the competition's own bar.

    Returns a list of problems; an empty list means the letter passes:
    it fits the 700 character cap, it teaches exactly one lesson, it
    contains no banned slogan words, and it is one letter (it opens by
    addressing the friend and never restarts with a second greeting).
    """
    problems = []
    if len(text) > MAX_CHARS:
        problems.append(
            "over cap: %d characters, max %d" % (len(text), MAX_CHARS)
        )
    if not text.strip():
        problems.append("letter is empty")
    lowered = text.lower()
    lesson_hits = sum(lowered.count(marker) for marker in LESSON_MARKERS)
    if lesson_hits == 0:
        problems.append("no lesson marker found: the letter teaches nothing")
    elif lesson_hits > 1:
        problems.append(
            "more than one lesson marker (%d): keep exactly one lesson"
            % lesson_hits
        )
    for word in BANNED_WORDS:
        if word in lowered:
            problems.append("banned slogan word present: %r" % word)
    greetings = lowered.count("hey \u2014") + lowered.count("dear friend")
    if greetings != 1:
        problems.append(
            "expected exactly one opening greeting, found %d" % greetings
        )
    return problems


def output_path():
    """Return the file to write, honouring the OUTPUT_PATH override."""
    return os.environ.get("OUTPUT_PATH", "/output/entry.txt")


def main():
    import sys

    if "--audit" in sys.argv:
        problems = audit_letter(LETTER)
        if problems:
            for problem in problems:
                print("FAIL: " + problem)
            raise SystemExit(1)
        print("OK: %d characters, one lesson, no banned words" % len(LETTER))
        return
    problems = audit_letter(LETTER)
    if problems:
        raise ValueError("; ".join(problems))
    path = output_path()
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    text = LETTER
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")


if __name__ == "__main__":
    main()
