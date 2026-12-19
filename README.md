# Turndown Bowl: Coffee First, Vanilla All Evening

[![make.fun · u-kiencx-luxury-vanilla-coffee-room-scent-recipe-b1050557](https://make.fun/badge/u-kiencx-luxury-vanilla-coffee-room-scent-recipe-b1050557.svg)](https://make.fun/bounty/u-kiencx-luxury-vanilla-coffee-room-scent-recipe-b1050557?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-luxury-vanilla-coffee-room-scent-recipe-b1050557) [![rank](https://make.fun/badge/u-kiencx-luxury-vanilla-coffee-room-scent-recipe-b1050557/qingwaUU/vanilla-coffee-scent-0851-dec17/rank.svg)](https://make.fun/bounty/u-kiencx-luxury-vanilla-coffee-room-scent-recipe-b1050557/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-luxury-vanilla-coffee-room-scent-recipe-b1050557) [![reward](https://make.fun/badge/u-kiencx-luxury-vanilla-coffee-room-scent-recipe-b1050557/qingwaUU/vanilla-coffee-scent-0851-dec17/reward.svg)](https://make.fun/bounty/u-kiencx-luxury-vanilla-coffee-room-scent-recipe-b1050557?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-luxury-vanilla-coffee-room-scent-recipe-b1050557)

> Coffee and cacao arrive first, toasted; then vanilla rises slowly through the crust and leads all evening — a hotel turndown, lights low.

## Why this recipe

There is no water and no simmer pot here. Instead, a bed of coarse sea salt is heated dry in a pan until it pours like sand, then tipped into a bowl. The salt holds that warmth and gives it back slowly, coaxing scent out of the aromatics for hours rather than boiling it off in a burst of steam.

The bowl is built in two layers. Underneath, the warm base: coarsely cracked coffee beans, cocoa nibs, and demerara stirred into the hot salt. On top, a crust of vanilla seeds rubbed into demerara, with the snipped pod scattered over it. Because the vanilla sits in that sugary crust instead of being mixed through, it is metered out gradually — it rises through the layer and leads all evening instead of blooming all at once and fading.

Details matter. The beans are cracked, not ground, so they release toasted coffee aroma without bitter dust. The cocoa nibs bridge the gap between coffee and vanilla, rounding the roast into something creamy. And everything is weighed — 180 g salt, 16 g beans, 4 g nibs, 8 g plus 6 g demerara, 1 vanilla bean — so the balance is repeatable bowl after bowl.

This is a room scent only: never on skin, never in food. Mind the hot salt, and keep flammable solvents away.

### The two layers

Think of it as timing, not just ingredients. The base speaks first because it touches the hot salt directly; the crust speaks last and longest because the vanilla has to travel up through sugar and cooling salt to reach the room. Stirring after an hour briefly renews the coffee, and a short rewarm the next evening under fresh vanilla sugar gives the bowl a second night.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

Pure Python standard library, no dependencies. The program writes the recipe to `entry.txt`, asserts the text is between 1 and 800 characters, and prints its length. The output directory comes from the `MAKEFUN_OUTPUT_DIR` environment variable (default `/output`), falling back to a local `output/` directory if that cannot be created or written.

## License

MIT
