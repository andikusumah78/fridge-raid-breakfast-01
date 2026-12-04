#!/usr/bin/env python3
"""Fridge Raid Breakfast: The $5 Student Recipe Contest - make.fun entry.

A complete 10-minute, high-protein breakfast recipe a student can cook
from a basic fridge: a catchy name, an ingredient list with amounts,
numbered steps in order, and a rough protein figure per serving.

The gate wants /output/entry.txt to hold UTF-8 text of 1 to 1000
characters, not only whitespace. The recipe is fixed, so every run
writes byte-identical output: no randomness, no clock, no network,
pure Python 3.13 standard library.

The dish: a cheesy egg-oat pan-pancake. Two eggs, rolled oats, Greek
yogurt, cheddar, frozen spinach and a tomato - all basic-fridge
staples - cooked in one pan on a hob in about 10 minutes. Protein
per serving is an honest rough estimate: 2 eggs ~12 g, 40 g oats
~5 g, 3 tbsp Greek yogurt ~4.5 g, 30 g cheddar ~7.5 g, about 29 g
in total, written as ~28 g.

How it works: RECIPE holds the entry text. validate() checks it
against the gate - 1 to 1000 characters, not blank. destination()
picks the output directory from MAKEFUN_OUTPUT_DIR (default
"/output"). write_entry() writes the recipe and reads it back to
prove the file on disk is exactly the text that was validated.
"""

from pathlib import Path

import os
import sys

RECIPE = (
    "Cheesy Egg-Oat Pan-Pancake \u2014 the 10-minute student power breakfast\n"
    "\n"
    "Ingredients (1 serving): 2 eggs; 40 g rolled oats; 3 tbsp Greek "
    "yogurt; 30 g grated cheddar; a handful of frozen spinach; 1 small "
    "tomato, diced; 1 tsp butter; salt, pepper, chilli flakes.\n"
    "\n"
    "1. Whisk the eggs, oats, 2 tbsp yogurt and a pinch of salt; rest "
    "2 minutes.\n"
    "2. Melt the butter in a pan over medium heat.\n"
    "3. Pour in the batter, scatter the spinach and tomato on top.\n"
    "4. Cook 3 minutes until the base sets, flip, cook 2 minutes more.\n"
    "5. Sprinkle the cheddar on top, cover 1 minute until melted.\n"
    "6. Slide onto a plate, dollop the remaining yogurt, season and eat.\n"
    "\n"
    "Protein: ~28 g per serving. One pan, 10 minutes, no fancy kit."
)

LIMIT = 1000


def validate(text):
    """Check the recipe against the gate: 1-1000 chars, not blank."""
    if not text.strip():
        raise ValueError("recipe must not be only whitespace")
    if len(text) > LIMIT:
        raise ValueError(
            "recipe is %d chars, over the %d limit" % (len(text), LIMIT)
        )
    text.encode("utf-8")
    return text


def destination():
    """Return the output directory: MAKEFUN_OUTPUT_DIR, or "/output"."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def write_entry(text, out_dir):
    """Write text to entry.txt in out_dir, then read it back."""
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / "entry.txt"
    path.write_text(text, encoding="utf-8", newline="\n")
    if path.read_text(encoding="utf-8") != text:
        raise ValueError("read-back mismatch: entry.txt differs from the recipe")
    return path


def main():
    text = validate(RECIPE)
    path = write_entry(text, destination())
    print("wrote %d chars to %s" % (len(text), path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
