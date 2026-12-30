"""300 Metres From 800,000 — a one-sentence make.fun entry.

Writes the entry sentence to entry.txt inside $MAKEFUN_OUTPUT_DIR
(falling back to /output/entry.txt), exactly as the judge reads it.
The sentence is a single sentence, 136 characters, one terminal period:
the rider stays waving, the odometer milestone stays sacred, and the
tote bag lands last as the sticky detail.
"""

import os

ENTRY = (
    "I saw you waving, but I was 300 metres from 800,000 kilometres "
    "and I wasn't braking through my big moment for one person and "
    "a tote bag."
)


def main() -> None:
    # Stdlib only; never fail the run over a filesystem hiccup.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(output_dir, exist_ok=True)
        with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        pass


if __name__ == "__main__":
    main()
