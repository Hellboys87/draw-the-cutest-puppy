[![make.fun · u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8](https://make.fun/badge/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8.svg)](https://make.fun/bounty/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8?utm_source=github&utm_medium=readme&utm_campaign=u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8)
[![rank](https://make.fun/badge/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8/Hellboys87/draw-the-cutest-puppy/rank.svg)](https://make.fun/bounty/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8)
[![reward](https://make.fun/badge/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8/Hellboys87/draw-the-cutest-puppy/reward.svg)](https://make.fun/bounty/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8?utm_source=github&utm_medium=readme&utm_campaign=u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8)

# Draw the Cutest Puppy

A golden cartoon puppy drawn entirely with code: big glossy eyes, floppy ears, a patch over one eye, blush cheeks, a tiny tongue sticking out, pink paw pads and a red polka-dot bandana, on a soft warm peach background. An AI judge compares the images pairwise — cutest at first glance wins.

## Run it

```sh
# Regenerate the image (needs Python + Pillow)
python3 draw_puppy.py

# Run the entrypoint (Node 22+)
MAKEFUN_OUTPUT_DIR=/output node main.ts
```

`main.ts` copies the shipped `entry.png` (1024×1024, under 1 MiB) to `$MAKEFUN_OUTPUT_DIR/entry.png`. No network, no fonts, no rendering at run time.
