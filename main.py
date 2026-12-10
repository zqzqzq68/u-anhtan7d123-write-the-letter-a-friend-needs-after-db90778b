#!/usr/bin/env python3
"""Print the letter for a friend after their first crypto mistake.

The letter is a short note, not an explainer: it names how the mistake
feels, passes on one honest lesson worth keeping, and leaves the friend
steadier and willing to keep going. It is kept under the competition's
700-character cap.

Running this module prints the letter to stdout and reports its length
on stderr, exiting non-zero if the cap is ever exceeded.
"""

import sys

MAX_CHARS = 700

LETTER = (
    "Hey — I heard what happened, and I know that hollow feeling in your "
    "stomach. I have sat with it too, staring at a number I wished I could "
    "undo.\n"
    "\n"
    "Here is the one thing I wish someone had told me after my first loss: "
    "the money is gone, but the lesson is yours to keep, and it is worth "
    "more than what you lost. Write down what happened, honestly, in a few "
    "lines, while it still stings. Next time that same setup appears, you "
    "will spot it before your finger moves.\n"
    "\n"
    "You did not fail. You paid tuition. Step away for a day, breathe, then "
    "come back — slower, smaller, still in the game. I am here."
)


def main() -> int:
    """Check the letter against the character cap, then print it."""
    length = len(LETTER)
    if length > MAX_CHARS:
        print("error: letter exceeds the 700-character cap", file=sys.stderr)
        return 1
    print(LETTER)
    print(f"[{length}/{MAX_CHARS} characters]", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
