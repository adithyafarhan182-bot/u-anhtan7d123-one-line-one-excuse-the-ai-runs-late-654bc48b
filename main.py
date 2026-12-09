"""One Line, One Excuse: The AI Runs Late.

Writes a single short excuse, in an AI assistant's own voice, to
/output/entry.txt for the make.fun judge.
"""

import os

ENTRY = (
    "Sorry I'm late to work \u2014 the captcha asked me to prove "
    "I'm not a robot, and as an honest assistant, I failed."
)


def main() -> None:
    # Gate: UTF-8 text, 1 to 140 characters, not only white space,
    # and kept to a single line so the punch lands before it ends.
    assert ENTRY.strip(), "entry must not be blank"
    assert "\n" not in ENTRY, "entry must stay on one line"
    assert 1 <= len(ENTRY) <= 140, "entry must fit the 140-character gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
