"""Write one short DIY perfume recipe to entry.txt in the output dir."""

import os

RECIPE = """First Light in Palermo - Coco Mademoiselle-inspired, mixed in an afternoon

Need: craft-store fragrance oils, perfumer's alcohol (or 190-proof vodka), 15 ml spray bottle.

1. Drops in, base first:
Base: white musk 8, vanilla 6, patchouli 4, vetiver 2
Heart: May rose 6, jasmine 6, lychee 4
Top: Sicilian orange 3, bergamot FCF 3
2. Top up to 14 ml with alcohol; cap, shake 30 sec.
3. Rest overnight in the dark, shake once. No long maceration.
4. Twist: add a citrus veil, 3 more drops each of orange and bergamot FCF, so the opening sparkles over the heart, not sinking into the base.

Smell: bright citrus; rosy jasmine, juicy lychee; warm patchouli-vanilla musk.
Safety: FCF bergamot only (plain burns in sun); patch-test; flammable.
Tweak: brighter +3 orange; softer +3 musk, -2 patchouli.
"""


def main() -> None:
    # The contest gate accepts 1..800 characters; fail loudly in
    # development rather than ever emitting an invalid entry.
    assert 1 <= len(RECIPE) <= 800, len(RECIPE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(RECIPE)
        fh.flush()
        os.fsync(fh.fileno())
    # Never chmod the (grader-owned) directory; the file only, and
    # only best-effort, since we may run as an unprivileged user.
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
