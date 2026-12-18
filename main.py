"""Luxury Vanilla Coffee Room Scent Recipe.

Writes a short English room-scent recipe to entry.txt.
Pure standard library, deterministic output.
"""

import os

TEXT = """Vanilla on Warm Salt, Coffee Second

Heat 180 g coarse sea salt in a dry heavy pan, medium-low, 5 minutes,
stirring, until it pours like dry sand. Off the heat, stir in 18 g whole
coffee beans, coarsely cracked not ground, seeds and snipped pod of
1 vanilla bean, and 10 g demerara sugar. Cover; bloom 10 minutes. Tip
into a shallow ceramic bowl; stir hourly.

Vanilla first, warm; freshly cracked roast beneath, faint
caramel, clean mineral warmth: a pastry counter, not a spice shop.

Salt holds heat and lets scent out slowly; vanilla off the heat never
scorches; cracked beans scent without bitter dust.

Lasts an evening; rewarm 3 minutes next day, discard after 3 days. Room
scent only, never for skin. Scented salt is not food. Mind the hot pan.
No flammable solvents.
"""


def output_dir():
    """Return the directory entry.txt should be written to."""
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(chosen, exist_ok=True)
        probe = os.path.join(chosen, ".write_probe")
        with open(probe, "w", encoding="utf-8") as handle:
            handle.write("ok")
        os.remove(probe)
        return chosen
    except OSError:
        fallback = os.path.join(os.getcwd(), "output")
        os.makedirs(fallback, exist_ok=True)
        return fallback


def main():
    text = TEXT.strip() + "\n"
    assert 1 <= len(text) <= 800, len(text)
    directory = output_dir()
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    print(len(text))


if __name__ == "__main__":
    main()
