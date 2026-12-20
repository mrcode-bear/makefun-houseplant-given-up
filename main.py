"""One line from a houseplant that has given up.

The joke: the plant has stopped believing the watering schedule exists,
so it now photosynthesizes purely out of spite and drops exactly one
leaf every time its owner walks past saying "oops" — a tiny, passive-
aggressive protest from something that cannot even leave the windowsill.
Revision pass: kept the spite as the engine of the joke and made the
leaf-dropping tally the closing beat, within the 200-character cap.
"""

import os

LINE = (
    "I've accepted the watering schedule is fictional, so now I "
    "photosynthesize out of spite and drop one leaf every time you say 'oops'."
)

assert "\n" not in LINE, "entry must be a single line"
assert 1 <= len(LINE) <= 200, "entry must be 1-200 characters"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
