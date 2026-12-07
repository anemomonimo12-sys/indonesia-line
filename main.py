#!/usr/bin/env python3
"""Indonesia in One Line — entry program.

Writes one line promoting Indonesia to /output/entry.txt.
The harness runs this program in a sandbox with no network; the
output path is fixed by the competition, so we write there directly.
"""

import os

# One concrete, sensory image: dawn above Mount Bromo's crater —
# cold air, fog lifting, a sea of clouds under your feet.
LINE = (
    "At dawn above Bromo's crater, the cold fog peels back and a sea of "
    "clouds opens beneath your feet — Indonesia doesn't invite you, it "
    "dares you to come stand in it."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
