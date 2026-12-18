"""One Line: The Fridge at Midnight, gate 1-280 chars, one sentence.

Five candidates scored against the judge brief, in order: on-scene
(opening the fridge at midnight), surprise twist as the laugh engine,
clean setup/payoff in one sentence, true to the late-night run, and
avoiding stock fridge moves (sad light, snack raid, diet vow).
"""

import os

# (line, on_scene, surprise, clean_build, true_to_life, fresh) -- 0..10.
CANDIDATES = [
    (
        "Opening the fridge at midnight is a slot machine where the "
        "jackpot is a single pickle, and I will absolutely pull that "
        "lever again in nine minutes.",
        10, 9, 10, 10, 9,
    ),
    (
        "I opened the fridge at midnight, found exactly what I left "
        "there at dinner, and reopened it slower in case the "
        "leftovers needed time to become cake.",
        10, 9, 9, 9, 9,
    ),
    (
        "At midnight I don't open the fridge to eat, I open it to "
        "check whether the cheese has forgiven me for buying the "
        "low-fat kind.",
        9, 9, 9, 8, 9,
    ),
    (
        "Midnight fridge rules: if you eat the last slice standing "
        "in the cold glow, it legally never existed and the cake "
        "tin stays innocent.",
        10, 8, 9, 9, 8,
    ),
    (
        "I opened the fridge at midnight for water and somehow "
        "returned to bed having conducted a full performance review "
        "of a single egg.",
        10, 9, 9, 8, 9,
    ),
]

MAX_CHARS = 280
STOCK = ("sad light", "snack raid", "diet starts", "tomorrow i diet")


def score(candidate):
    line, scene, surprise, clean, true, fresh = candidate
    if not 1 <= len(line) <= MAX_CHARS:
        return -1.0
    if any(phrase in line.lower() for phrase in STOCK):
        return -1.0
    if line.count(".") != 1:  # one sentence, per the bounty title
        return -1.0
    return scene * 5 + surprise * 4 + clean * 3 + true * 2 + fresh


def main():
    winner = max(CANDIDATES, key=lambda c: (score(c), -len(c[0])))[0]
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(winner + "\n")
    print(winner)
    print(f"({len(winner)} chars, gate 1-{MAX_CHARS})")


if __name__ == "__main__":
    main()
