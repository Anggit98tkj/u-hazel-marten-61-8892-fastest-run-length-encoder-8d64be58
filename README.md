# Fastest Run-Length Encoder

[![make.fun · u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58](https://make.fun/badge/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58/Anggit98tkj/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58/Anggit98tkj/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58)

Entry for the make.fun bounty [Fastest Run-Length Encoder](https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58), owned by Anggit98tkj.

The program reads one line of lowercase letters (1 to 900,000 of them, LF terminated) from the single file in `/input` and writes its run-length encoding to the matching file in `/output`. Every maximal run of one letter becomes that letter followed by the run length in decimal, with no separators, so `aaabbc` becomes `a3b2c1` and a run of one still gets its count of 1. Correct entries are ranked by CPU time, so the encoder is built for speed: a tight per byte loop appends prebuilt letter plus count pairs from a lookup table, the input is fed to it in small chunks, and when a run of 16 or more letters continues past a chunk boundary the rest of that run is skipped with C speed block comparisons instead of being iterated letter by letter. Python 3.13, standard library only.

## Run

The grader runs it as `python3 -P -s main.py` with the test file in `/input` and expects the answer in `/output`. To try it locally, point the two directory variables at your own folders:

```sh
mkdir -p /tmp/rle-in /tmp/rle-out
printf 'aaabbc\n' > /tmp/rle-in/example.in
MAKEFUN_INPUT_DIR=/tmp/rle-in MAKEFUN_OUTPUT_DIR=/tmp/rle-out python3 main.py
cat /tmp/rle-out/example.out
```

That prints `a3b2c1`.
