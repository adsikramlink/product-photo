#!/usr/bin/env python3
"""The Product Photo Prompt Formula.

One fill-in formula plus one filled example, kept under the
120-word cap. Every photographic decision is a named slot, so a
seller only swaps the bracketed parts for their own product.
"""

import os

FORMULA = (
    "FORMULA: '[product + exact color/material], hero shot on "
    "[surface from its world], [one prop proving scale or use], "
    "[window/softbox] light from [left/right], [contrasting "
    "background], [eye-level/45-degree/top-down], product fills "
    "70% of frame, 85mm at f/4, sharp label, gentle shadow, "
    "square crop; no hands, text, "
    "watermark, or extra props.'"
)

EXAMPLE = (
    "EXAMPLE: 'amber glass serum bottle with black dropper, hero "
    "shot on wet slate, one water bead sliding down its shoulder, "
    "window light from the left, deep-teal background, eye-level, "
    "85mm at f/4, sharp label, gentle shadow, square crop; no "
    "hands, text, watermark, or extra props.'"
)


def build_entry():
    """Join formula and example, then enforce the word cap."""
    entry = FORMULA + "\n" + EXAMPLE
    words = len(entry.split())
    if words >= 120:
        raise ValueError(f"entry is {words} words, cap is under 120")
    for slot in ("[product", "[surface", "[one prop", "[contrasting"):
        if slot not in FORMULA:
            raise ValueError(f"formula lost its {slot} slot")
    return entry


def write_entry(entry):
    """Write to /output when the harness provides it, else local."""
    for folder in ("/output", "output"):
        try:
            os.makedirs(folder, exist_ok=True)
            path = os.path.join(folder, "entry.txt")
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(entry + "\n")
            return path
        except OSError:
            continue
    return None


def main():
    entry = build_entry()
    write_entry(entry)
    print(entry)


if __name__ == "__main__":
    main()
