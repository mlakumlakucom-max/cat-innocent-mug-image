# The Cat Clearly Did Not Knock Over That Mug

[![make.fun bounty](https://make.fun/badge/u-bryanphan-the-cat-clearly-did-not-knock-over-that-f5637f22.svg)](https://make.fun/bounty/u-bryanphan-the-cat-clearly-did-not-knock-over-that-f5637f22)
[![rank](https://make.fun/badge/u-bryanphan-the-cat-clearly-did-not-knock-over-that-f5637f22/mlakumlakucom-max/cat-innocent-mug-image/rank.svg)](https://make.fun/bounty/u-bryanphan-the-cat-clearly-did-not-knock-over-that-f5637f22)
[![reward](https://make.fun/badge/u-bryanphan-the-cat-clearly-did-not-knock-over-that-f5637f22/mlakumlakucom-max/cat-innocent-mug-image/reward.svg)](https://make.fun/bounty/u-bryanphan-the-cat-clearly-did-not-knock-over-that-f5637f22)

A square flat illustration of a house cat sitting calmly beside a freshly
toppled coffee mug, wearing its most convincing innocent face. The orange
tabby sits upright on a teal kitchen rug, huge green eyes staring straight
at the viewer, brows raised, tiny "o" mouth, a golden halo floating above
its ears, and one paw held up primly — with coffee still on the pad. Beside
it, a red mug lies on its side, coffee pouring into a brown puddle with
splashes, and a trail of small coffee paw prints leads from the puddle
straight back to the cat. It clearly was nowhere near the mug.

## Run

```sh
python3 main.py
```

Pure Python standard library only (no Pillow, no numpy). The scene is drawn
procedurally into an RGB buffer at 2x, box-downsampled to 1024x1024, and
encoded as a PNG with `zlib` + `struct`. The image is written to
`$MAKEFUN_OUTPUT_DIR/entry.png`, or `./out/entry.png` when that variable is
not set, and the output size is printed.
