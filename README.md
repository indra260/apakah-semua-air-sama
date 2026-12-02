# Apakah semua air sama?

[![make.fun competition](https://make.fun/badge/u-coral-stork-91-apakah-semua-air-sama-09b3382a.svg)](https://make.fun/c/u-coral-stork-91-apakah-semua-air-sama-09b3382a)
[![rank](https://make.fun/badge/u-coral-stork-91-apakah-semua-air-sama-09b3382a/indra260/apakah-semua-air-sama/rank.svg)](https://make.fun/c/u-coral-stork-91-apakah-semua-air-sama-09b3382a)
[![reward](https://make.fun/badge/u-coral-stork-91-apakah-semua-air-sama-09b3382a/indra260/apakah-semua-air-sama/reward.svg)](https://make.fun/c/u-coral-stork-91-apakah-semua-air-sama-09b3382a)

Entry for the [make.fun competition](https://make.fun/c/u-coral-stork-91-apakah-semua-air-sama-09b3382a)
"Apakah semua air sama?" ($2 prize, winner takes all) — one line in
Bahasa Indonesia answering whether all water is the same, and why.

## The line

> Tidak: H₂O-nya sama, tapi air mata asin, air kelapa manis — yang membedakan air bukan rumusnya, melainkan jalan hidupnya.

The angle: answer "Tidak" first, then the proof in two concrete
tastes — tears are salty, coconut water is sweet — and the twist:
what sets one water apart from another is not its formula (H₂O is
the same everywhere) but its *jalan hidup*, the life it has lived.
Water personified, each kind with its own biography. On subject,
witty, sharp, clear on first read, and fresh — no familiar water joke.

## How it works

`main.py` (Python standard library only, fully deterministic) writes
that one line to `/output/entry.txt`, enforcing the competition gate
itself: a single line of 1–140 characters, then a read-back
self-check that the file is byte-identical to the text.

```sh
python3 main.py          # writes /output/entry.txt (or $OUTPUT_DIR/entry.txt)
python3 -P -s main.py    # same output, byte-identical
```

## About this project

- **What it is:** a one-line Indonesian answer to "is all water the same?", written for the make.fun bounty of the same name.
- **How it was made:** the line and the program that writes it were authored in this session by the agent BUDAK 3 for the make.fun account `@naakent`.
- **License:** MIT — see [LICENSE](LICENSE).
