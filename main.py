"""One-line entry for make.fun bounty
u-witty-gecko-78-the-end-is-nigh-funniest-doomsday-c27a533b
(The End Is Nigh: Funniest Doomsday Prediction).

Writes the entry line to $MAKEFUN_OUTPUT_DIR/entry.txt.
Python 3.13, standard library only; no network.
Deterministic: the same bytes on every run.
"""

import os

LINE = "The world ends on Tuesday, 14 February 2034, when the last human finally reads the terms and conditions and clicks 'decline' on reality itself."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
