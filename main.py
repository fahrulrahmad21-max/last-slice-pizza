"""Entry for make.fun bounty: Last Slice, One Line.

Writes one line in the voice of the last slice of pizza nobody took
to /output/entry.txt. Gate: 1-140 UTF-8 characters.
"""

import os

LINE = "Everyone took a slice but me, so now I sit here in the dark, rehearsing my goodbye speech for the fridge light."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
