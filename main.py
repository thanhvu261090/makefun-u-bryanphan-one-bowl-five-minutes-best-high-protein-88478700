"""One Bowl, Five Minutes: Best High-Protein Snack — make.fun entry."""

import os

ENTRY = "Smash a can of tuna into 200g Greek yogurt with mustard, lemon, chopped pickles and smoked paprika; scoop with cucumber coins — creamy, tangy, 45g protein in 3 minutes."


def main():
    assert 1 <= len(ENTRY) <= 180
    assert "\n" not in ENTRY
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
