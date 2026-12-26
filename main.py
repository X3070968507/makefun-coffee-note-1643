"""Two Drops Left: write one coffee-machine note to /output/entry.txt."""

import os

LINE = (
    "Two drops left: just enough to prove you noticed the pot was empty "
    "and chose hope over brewing. Please make a fresh pot next time — "
    "hope is not a beverage."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
