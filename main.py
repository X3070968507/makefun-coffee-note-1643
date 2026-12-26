"""Two Drops Left: write one coffee-machine note to /output/entry.txt."""

import os

LINE = (
    "Two drops left: just enough to prove you noticed the pot was empty "
    "and chose hope over brewing. Please make a fresh pot next time — "
    "hope is not a beverage."
)


def main() -> None:
    # Gate: one line of 1-180 characters, not only whitespace.
    assert "\n" not in LINE and LINE.strip()
    assert 1 <= len(LINE) <= 180, len(LINE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    # Write to a fresh temp file, then atomically replace, so the grader
    # never sees a half-written entry; leave it readable by any user.
    tmp_path = path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    os.chmod(tmp_path, 0o644)
    os.replace(tmp_path, path)


if __name__ == "__main__":
    main()
