#!/usr/bin/env python3
"""One Line: The Moon's Review of Earth — make.fun entry.

Writes a single line (<=140 chars, English) in the voice of the Moon
reviewing Earth after four billion years, to /output/entry.txt.
Stdlib only. No trailing newline.

Candidate lines, scored against the judge brief (concrete Moon-specific
observation; wit or emotional sting in the Moon's voice; quotable;
original against the rest of the field; funny or quietly devastating
beats generic poetry):

1. "Four billion years of pulling your tides, and you repay me by
   staring back through telescopes and calling it romance."
   -> Tides (concrete Moon action) + being stared back at through
      telescopes (brief item) + the sting of "calling it romance".
      Two concrete observations in one line, wry voice. STRONGEST.

2. "I gave you tides, seasons, and a night-light; you gave me
   footprints, flags, and a parking lot of dead satellites."
   -> Very concrete and quotable, but "footprints" echoes an
      already-submitted line ("Footprints in My Dust, Fire at Home").
      REJECTED for originality.

3. "You floodlit the dark I used to own, then blamed me for the
   insomnia."
   -> Earth's lights blinking on, punchy and funny, but only one
      concrete observation and the insomnia joke is a stretch.
      Good, not best.

4. "Every night I drag your oceans toward me, and every morning you
   pretend it was the wind."
   -> Tides + wry voice, but "pretend it was the wind" is a weaker
      sting than candidate 1's "calling it romance".

5. "Four billion years, and the best review I get is a howl and a
   love song written about someone else's light."
   -> The borrowed-light sting is original and quietly devastating,
      but it leans on poetry rather than a concrete Moon action.

6. "I watched you learn to make fire, then use it to light up the
   sky so you could no longer see me."
   -> Light pollution, quietly devastating, concrete. Strong second
      place; candidate 1 wins by packing two brief items (tides +
      being stared back at) into one line.

7. "You call me romantic; I call it four billion years of unpaid
   overtime pulling your seas around."
   -> Funny, concrete (tides), but "unpaid overtime" is a familiar
      gag shape; less quotable than candidate 1.

8. "They finally visited, left footprints in my dust, and went home
   to argue about whether I'd ever mattered."
   -> Emotional sting, but echoes the submitted "Footprints in My
      Dust" line. REJECTED for originality.

CHOSEN: candidate 1.
"""

LINE = (
    "Four billion years of pulling your tides, and you repay me by "
    "staring back through telescopes and calling it romance."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = OUTPUT_DIR + "/entry.txt"


def main():
    line = LINE
    assert line == line.strip(), "line must not have leading/trailing whitespace"
    assert 1 <= len(line) <= 140, "line must be 1-140 characters, got %d" % len(line)
    assert "\n" not in line, "one line only"
    import os

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    # Round-trip check: what landed on disk must be exactly the line,
    # byte for byte, with no added newline or encoding surprise.
    with open(OUTPUT_PATH, "rb") as f:
        raw = f.read()
    assert raw.decode("utf-8") == line, "round-trip mismatch"
    assert raw == line.encode("utf-8"), "byte-level mismatch"


if __name__ == "__main__":
    main()
