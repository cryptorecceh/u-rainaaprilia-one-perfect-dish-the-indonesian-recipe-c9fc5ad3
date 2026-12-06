#!/usr/bin/env python3
"""One Perfect Dish: The Indonesian Recipe Bounty — Sate Maranggi Purwakarta.

Writes one concrete Indonesian recipe — dish name, measured
ingredients, and clear steps a home cook can follow — to
/output/entry.txt.

Pure Python standard library only — no third-party imports, no network.
The recipe is a single fixed text: Sate Maranggi Purwakarta, charcoal-
grilled beef skewers from Purwakarta, West Java — sweet-savoury, smoky,
served with fiery sambal tomat. Deterministic, no input, no randomness.
"""

import os

RECIPE = """SATE MARANGGI PURWAKARTA
Charcoal-grilled beef skewers from Purwakarta, West Java — sweet-savoury, smoky, eaten with fiery sambal tomat.

Serves 4 (12 skewers). Marinate 1 hr, grill 10 min.

MARINADE — 500 g beef sirloin, cut into 2 cm cubes; 3 tbsp kecap manis; 2 tbsp palm sugar; 1 tbsp tamarind water; 3 garlic cloves, 5 shallots, 1 tsp coriander, 1/2 tsp black pepper, 1 tsp salt, 2 tbsp oil. Pound the aromatics, mix everything, coat the beef, rest 1 hr.

SAMBAL TOMAT — 2 tomatoes, 5 bird's eye chillies, 2 shallots, 1 tsp lime juice, a pinch of salt. Pound coarse.

Soak bamboo skewers 30 min. Thread 4-5 cubes per skewer. Grill over hot charcoal 2-3 min a side, basting once with leftover marinade, until the edges char and the centre stays juicy. Rest 2 min so the juices settle. Serve with sambal tomat and sliced shallot over steamed rice — the kecap caramelises, the smoke bites, the sambal cuts the richness."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = RECIPE
    if not 1 <= len(text) <= 1000:
        raise SystemExit("entry must be 1-1000 characters, got %d" % len(text))
    if not text.strip():
        raise SystemExit("entry must not be blank")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text + "\n")
    # Read-back guard: prove the write landed fully and decodes as UTF-8.
    try:
        with open(path, "r", encoding="utf-8", newline="") as f:
            written = f.read()
    except UnicodeDecodeError:
        raise SystemExit("entry.txt failed read-back verification: not valid UTF-8")
    if written != text + "\n" or len(written) != len(text) + 1:
        raise SystemExit(
            "entry.txt failed read-back verification: wrote %d chars, "
            "read back %d" % (len(text) + 1, len(written))
        )


if __name__ == "__main__":
    main()
