"""Your Game Character's One-Line Yelp Review of How You Play.

The joke is built from the one perspective only the controlled character
has: the player experiences a reload as a few seconds of menu time, but
the character experiences it as living the same conversation over and
over. Save-scumming a dialogue check is normally invisible from the
player's side of the screen. From inside the game it is a loop of
identical small talk, identical flirting, and identical rejection, all
endured so the player can squeeze a slightly better price out of a shop.

That asymmetry is what makes the review voice work. A Yelp reviewer
complains about a service they received; here the character is reviewing
the service of being played. The concrete habit is reloading the save
until a flirt dialogue option succeeds, and the details are chosen to
make the pettiness measurable: forty proposals, all of them sincere from
the character's side, traded for a ten percent discount. The numbers do
the characterisation. Forty is a lot of proposals. Ten percent is not a
lot of money. The gap between those two figures is the player's whole
personality.

The rating is three stars rather than one because fond exasperation is
funnier and more specific than pure whining. A one-star review would say
the player is terrible and stop there. Three stars says: this person is
cheap, obsessive, and willing to spend my dignity to save a few coins,
but we have been through this together forty times and there is clearly
some loyalty in it. The middle rating also matches Yelp energy, where
the most believable reviews are the grudging, detailed, oddly affectionate
ones rather than the furious ones.

The final turn, that the merchant is starting to remember, breaks the
assumed rule of the loop. Reloading is supposed to reset everyone except
the player. If the merchant remembers, the character is no longer the
only one trapped, and the player's cheap little optimisation scheme is
about to have social consequences. Ending there leaves the threat hanging
instead of explaining it, which keeps the line to three short beats:
the habit, the cost, and the consequence.

The program itself stays deliberately boring: validate the line against
the one-line, 199-character gate, then write it verbatim. All of the
work is in the wording, so the code's only job is to never mangle it.
"""

import os
from pathlib import Path

ENTRY = (
    "Three stars: keeps reloading the save until flirting with the potion "
    "merchant works. I've proposed 40 times for a 10% discount. "
    "She's starting to remember."
)


def validate(entry: str) -> None:
    """Fail loudly before writing if the entry breaks the bounty gate.

    The gate is one non-empty line of at most 199 characters, with no
    leading or trailing whitespace that could shift the character count
    or smuggle in a second line via a carriage return.
    """
    assert entry, "entry must not be empty"
    assert entry == entry.strip(), "entry must not have surrounding whitespace"
    assert "\n" not in entry and "\r" not in entry, "entry must be a single line"
    assert len(entry) <= 199, f"entry is {len(entry)} chars, limit is 199"


def main() -> None:
    validate(ENTRY)

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
