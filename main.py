"""Write one short DIY perfume recipe to entry.txt in the output dir."""

import os

RECIPE = """First Light in Palermo (15 ml, Coco Mademoiselle-inspired)

Need: oils below, perfumer's alcohol (or 190-proof vodka), 15 ml amber spray bottle.

Drops into bottle, base first:
Base: white musk 8, vanilla 6, patchouli 4, vetiver 2
Heart: May rose 6, jasmine 6, lychee 4
Top: Sicilian/sweet orange 3, bergamot FCF 3
Fill to 14.5 ml with alcohol (~15%), cap, shake 30 sec. Rest 48 h in the dark, shaking daily.

Twist: then add a citrus veil, 3 more drops each of orange and bergamot FCF, so the opening sparkles over the rose-jasmine heart, not sinking into the base.

Smell: bright citrus; rosy jasmine, juicy lychee; warm, clean patchouli-vanilla musk.

Safety: FCF bergamot only (plain bergamot burns sunlit skin); patch-test; flammable.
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
