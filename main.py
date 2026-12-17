"""Write the luxury vanilla-coffee room scent recipe to /output/entry.txt."""

import os

TEXT = """Amber Café Vanilla Simmer

600 ml water
20 g whole coffee beans, lightly crushed
1 vanilla pod, split (or 5 ml vanilla extract)
25 g dark brown sugar
5 g cinnamon stick
6 g dried orange peel
3 cardamom pods, crushed
2 whole cloves
1 g fine salt

Put all but extract in a small pot. Heat on lowest setting until steaming, never boiling, 10 min. Stir, add extract if using, simmer uncovered 30-45 min, topping up with hot water. Rest off heat 15 min.

Scent: vanilla cream over roasted coffee, caramel sugar, soft cinnamon, bright orange, and a quiet cardamom-clove glow—a calm luxury café at dusk.

Refresh once: add 300 ml water + 10 g sugar, simmer 30 min. Room scent only, not for skin. Never leave unattended."""


def main():
    assert len(TEXT) <= 800, len(TEXT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")
    print(len(TEXT))


if __name__ == "__main__":
    main()
