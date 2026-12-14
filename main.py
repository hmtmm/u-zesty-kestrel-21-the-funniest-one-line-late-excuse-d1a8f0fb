"""The funniest one-line late excuse.

Brief in short: a single sentence that reads as a real excuse, a fresh
image instead of the traffic / dog-ate-my-homework cliches, tight
enough that the funny beat lands once, and sayable out loud to a boss
or a friend. A neighbour's cat treating my keys as rent due gives that
fresh picture in one clause; the negotiation is the punchline.
"""

import os
import re

LIMIT = 160  # gate: 1 to 160 characters of UTF-8 text
DESTINATION = "/output/entry.txt"

# Revision: dropped "car" (the keys already imply leaving) and swapped
# "negotiated" for the punchier, more sayable "haggled" to tighten it.
LINE = (
    "I'm late because my neighbor's cat sat on my keys like a tiny "
    "landlord collecting rent, and we haggled for twenty minutes."
)


def validate(text):
    if not text.strip():
        raise ValueError("blank entry")
    if "\n" in text or "\r" in text:
        raise ValueError("entry spans more than one line")
    if not 1 <= len(text) <= LIMIT:
        raise ValueError(f"entry length {len(text)} outside 1..{LIMIT}")
    # Single sentence: one terminal full stop, at the very end.
    if len(re.findall(r"[.!?]", text)) != 1 or not text.endswith("."):
        raise ValueError("entry is not a single sentence")
    text.encode("utf-8")


def main():
    validate(LINE)
    folder = os.path.dirname(DESTINATION)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(DESTINATION, "w", encoding="utf-8", newline="\n") as out:
        out.write(LINE + "\n")

    with open(DESTINATION, "r", encoding="utf-8") as back:
        saved = back.read().rstrip("\n")
    if saved != LINE:
        raise ValueError("saved entry does not match the line")
    validate(saved)
    print(f"{len(saved)} chars -> {DESTINATION}\n{saved}")


if __name__ == "__main__":
    main()
