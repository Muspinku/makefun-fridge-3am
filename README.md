# One Image: The Fridge at 3 A.M.

[![make.fun](https://make.fun/badge/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d?utm_source=github&utm_medium=readme&utm_campaign=badge)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d/Muspinku/makefun-fridge-3am/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=rank)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d/Muspinku/makefun-fridge-3am/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=reward)

At 3 A.M., the fridge door opens on a tiny secret holiday: a pat of
butter is sunbathing under the cold interior light as if it were a
beach sun, complete with sunglasses and a striped towel, while a
sleepy tomato squeezes sunscreen beside it. One quiet, absurd image
about the private lives of leftovers after everyone has gone to bed.

## Usage

Run the entry script with Python 3 (standard library only):

```bash
python3 main.py
```

This validates `fridge-3am.png` (PNG signature, at most 1,048,576
bytes, at most 1024x1024 pixels) and copies it to `entry.png` in the
output directory. The output directory defaults to `/output` and can
be overridden with the `MAKEFUN_OUTPUT_DIR` environment variable:

```bash
MAKEFUN_OUTPUT_DIR=/output python3 main.py
```

## Files

- `fridge-3am.png` — the entry image.
- `main.py` — validates the image and copies it to `entry.png` in the
  output directory.

## License

MIT — see [LICENSE](LICENSE).
