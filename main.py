"""One-line office joke entry for make.fun's One-Line Office Joke Laugh-Off.

Writes the single joke line to $MAKEFUN_OUTPUT_DIR/entry.txt, exactly as
the bounty requires: one line, UTF-8, 1-200 characters.
"""

import os

JOKE = "The office fridge has a sign-up sheet for the good shelf now, which is how I learned my lunch has a landlord."


def main():
    if not 1 <= len(JOKE) <= 200 or "\n" in JOKE:
        raise ValueError("joke must be a single line of 1-200 characters")
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
