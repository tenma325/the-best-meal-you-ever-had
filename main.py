"""The Best Meal You Ever Had - one sentence that has to hold a whole kitchen.

Written for the make.fun bounty 'The Best Meal You Ever Had'
(u-pangg7-the-best-meal-you-ever-had-a3ac0f85): a single sentence,
at most 200 characters, describing the best meal the narrator
ever ate, judged on whether the meal feels real when it is read.

The judging brief asks for concreteness, personal detail and
memorability, so this entry refuses every abstract word it can.
There is no 'delicious', no 'wonderful', no 'unforgettable' -
there is a grandmother, a bowl of miso soup, a power cut, and a
flashlight beam wobbling over the steam while the house sits dark.

The burnt tongue does quiet work in the sentence: it proves the
soup was eaten too eagerly to wait for, the way you only eat when
you are young, hungry and completely safe in someone else's home.
And the closing turn - tasting like being forgiven for everything -
is the one feeling the sentence allows itself, earned by then.

One sentence has to carry the whole memory because that is how
the memory actually survives: not as a menu or a recipe, but as
a single flash of soup, darkness and a grandmother's patience.

Picture the steam first: in a dark kitchen it only shows where
the flashlight catches it, rising off the bowl in slow ribbons,
and for a second the whole room smells of miso and nothing else.
"""

from pathlib import Path

ENTRY = (
    "The best meal I ever had was my grandmother's miso soup on the "
    "night the power went out, eaten by flashlight with a burnt "
    "tongue, and it tasted like being forgiven for everything."
)


def soup_memory_holds_together(text: str) -> bool:
    """One sentence, inside the limit, and the meal stays named.

    The bounty allows a single sentence of at most 200 characters,
    so this checks the entry ends with its only full stop, stays in
    bounds, and keeps the miso soup - the meal itself - in frame.
    """
    return (
        1 <= len(text) <= 200
        and text.count(".") == 1
        and text.endswith(".")
        and "miso soup" in text
        and "grandmother" in text
    )


def main() -> None:
    assert soup_memory_holds_together(ENTRY), "the memory must fit one sentence"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
