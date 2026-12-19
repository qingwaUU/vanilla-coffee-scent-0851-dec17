"""Turndown Bowl: Coffee First, Vanilla All Evening — write the recipe to entry.txt.

A dry, two-layer room scent: a warm coffee-and-cacao salt base under a
vanilla-sugar crust, so coffee arrives first and vanilla leads all evening.
Pure standard library and deterministic; the recipe text is fixed below.
"""

import os

TEXT = """Turndown Bowl: Coffee First, Vanilla All Evening

Heat 180 g coarse sea salt in a dry 20 cm pan, medium-low, 6 minutes, stirring, until it pours like dry sand. Off the heat stir in 16 g coffee beans, coarsely cracked, 4 g cocoa nibs, 8 g demerara. Tip into a 15 cm bowl: the warm base. Rub seeds of 1 vanilla bean into 6 g demerara, snip pod over it, sprinkle on top as a crust. Do not stir. Rest 10 minutes; one bowl scents 20 m².

Coffee and cacao arrive first, toasted; then vanilla rises slowly through the crust, creamy with caramel, leading all evening over mineral warmth: a hotel turndown, lights low.

Stir after an hour to renew. Rewarm base 3 minutes next evening under fresh vanilla sugar; discard after 2 days. Room only, never skin or food. Mind hot salt. No flammable solvents."""


def output_dir():
    """Return a writable output directory, probing before committing to it."""
    candidates = [os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), os.path.join(os.getcwd(), "output")]
    for candidate in candidates:
        try:
            os.makedirs(candidate, exist_ok=True)
            probe = os.path.join(candidate, ".write-probe")
            with open(probe, "w", encoding="utf-8") as handle:
                handle.write("ok")
            os.remove(probe)
            return candidate
        except OSError:
            continue
    raise OSError("no writable output directory")


def main():
    text = TEXT.strip() + "\n"
    assert 1 <= len(text) <= 800
    path = os.path.join(output_dir(), "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    print(len(text))


if __name__ == "__main__":
    main()
