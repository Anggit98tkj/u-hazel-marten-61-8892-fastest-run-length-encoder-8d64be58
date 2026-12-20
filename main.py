"""Fastest run-length encoder.

Reads the single input file in /input (one line of lowercase letters,
LF terminated) and writes its run-length encoding to the matching
file in /output: every maximal run of one letter becomes that letter
followed by the run length in decimal, with no separators.

Method, chosen by timing the alternatives (groupby, regex, index
loops, a plain per byte loop) on lines shaped like the tests: many
short runs, a few very long ones, up to 900000 letters.

The core is a plain per byte loop over the input bytes that appends
a prebuilt letter plus count pair from a lookup table whenever the
letter changes. That beats groupby and regex by a wide margin when
runs are short, which is most of the work. Its one weakness is a
very long run, where it spends an iteration per letter. So the
input is fed to the loop in 1024 byte chunks, and at a chunk
boundary, if the current run already has 16 letters and continues,
the rest of that run is skipped with C speed block comparisons
(slice equality against blocks of the same letter) instead of
iterating it. Chunking costs one slice copy of the input in total
and no per byte bookkeeping, so short run lines pay almost nothing
for the long run escape hatch, while a single 900000 letter run is
crossed in about a hundred block comparisons after the first chunk.

The line end needs no stripping: LF and CR are not letters, their
table entries are empty, and a run of them at the end emits nothing.

Only the standard library is used, and in fact only os, for listing
the input directory. The MAKEFUN_INPUT_DIR and MAKEFUN_OUTPUT_DIR
environment variables exist so the program can be tested locally;
with them unset it reads /input and writes /output exactly as the
grader expects.
"""

import os

# PAIR[(letter << 4) | count] is the encoded pair for a run of
# `count` copies of `letter`, for counts 1 to 15. Longer runs are
# rare outside the block skip path and are formatted directly.
# Entries for non letters stay empty, which is what makes the
# trailing line end vanish. The table is 128 << 4 long so that the
# initial previous byte of -1 with count 0 also lands on an empty
# entry (index -16) instead of needing a first iteration special
# case.
PAIR = [b""] * (128 << 4)
for _letter in range(97, 123):
    _base = _letter << 4
    PAIR[_base + 1:_base + 16] = [
        bytes((_letter, 48 + _count)) if _count < 10
        else bytes((_letter, 49, 38 + _count))
        for _count in range(1, 16)
    ]
del _letter, _base

_CHUNK = 1024
# Block sizes for skipping the rest of a long run, largest first.
_BLOCK_SIZES = (8192, 1024, 128, 16)


def encode(data):
    """Return the run-length encoding of data as bytes.

    data is one line of lowercase letters, optionally followed by
    LF or CR LF. The line end is never encoded.
    """
    pair = PAIR
    out = []
    append = out.append
    n = len(data)
    pos = 0
    prev = -1
    count = 0
    while pos < n:
        if count >= 16 and data[pos] == prev:
            # A long run continues past the chunk boundary. Skip
            # its remainder with block comparisons in C. The small
            # first block keeps the common case, a run that ends
            # soon after the boundary, from copying large slices.
            end = pos
            if data[end:end + 16] == bytes((prev,)) * 16:
                end += 16
                for size in _BLOCK_SIZES:
                    block = bytes((prev,)) * size
                    while data[end:end + size] == block:
                        end += size
            while end < n and data[end] == prev:
                end += 1
            append(bytes((prev,)) + str(count + end - pos).encode())
            pos = end
            prev = -1
            count = 0
            continue
        chunk = data[pos:pos + _CHUNK]
        pos += len(chunk)
        for byte in chunk:
            if byte != prev:
                append(pair[(prev << 4) | count] if count < 16
                       else bytes((prev,)) + str(count).encode())
                prev = byte
                count = 1
            else:
                count += 1
    # prev is a letter when there is no line end, LF or CR when
    # there is; the table turns the line end cases into an empty
    # append.
    append(pair[(prev << 4) | count] if count < 16
           else bytes((prev,)) + str(count).encode())
    return b"".join(out)


def main():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(input_dir)[0]
    with open(os.path.join(input_dir, name), "rb") as handle:
        data = handle.read()
    base = name[:-3] if name.endswith(".in") else name
    with open(os.path.join(output_dir, base + ".out"), "wb") as handle:
        handle.write(encode(data))


if __name__ == "__main__":
    main()
