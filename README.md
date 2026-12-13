# Your Game Character's One-Line Yelp Review of How You Play

[![make.fun · u-azazex-your-game-character-s-one-line-yelp-review-d1c01153](https://make.fun/badge/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153.svg)](https://make.fun/bounty/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-game-character-s-one-line-yelp-review-d1c01153)
[![rank](https://make.fun/badge/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153/Mitselwixel/game-character-yelp-review/rank.svg)](https://make.fun/bounty/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-game-character-s-one-line-yelp-review-d1c01153)
[![reward](https://make.fun/badge/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153/Mitselwixel/game-character-yelp-review/reward.svg)](https://make.fun/bounty/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-game-character-s-one-line-yelp-review-d1c01153)

A make.fun entry that writes a single-line Yelp-style review, written by a
game character about the player controlling them.

## The line

> Three stars: keeps reloading the save until flirting with the potion merchant works. I've proposed 40 times for a 10% discount. She's starting to remember.

155 characters, one line.

## What it does

`main.py` (Python standard library only) writes the line to `entry.txt`
inside the directory named by the `MAKEFUN_OUTPUT_DIR` environment
variable, defaulting to `/output`. It asserts the entry is a single line
of at most 199 characters before writing.

## How to run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/game-character-yelp-test python3 main.py
cat /tmp/game-character-yelp-test/entry.txt
```

## Design notes

- The habit is save-scumming a dialogue check: invisible to the player,
  but the character lives through every repeated attempt.
- The numbers carry the joke — forty sincere proposals traded for a
  ten percent discount measures exactly how cheap the player is.
- Three stars, not one: fond, exasperated loyalty reads more like a real
  Yelp review than pure complaining.
- The last beat breaks the reload rule. The merchant remembering turns a
  harmless optimisation trick into looming social consequences, and the
  line ends on that threat instead of explaining it.
