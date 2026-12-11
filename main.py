"""Write the dog's one-line Yelp review to /output/entry.txt."""

import os

LINE = (
    "★★☆☆☆ From floor level he's one sock, overdue toenails, and "
    "'walk in five minutes' since 2023. But he pre-warms my sofa dent "
    "with his own butt and shares the toast crust. Renewing my lease again."
)

# Bounty contract: exactly one line, 1-199 characters, not only whitespace.
assert 1 <= len(LINE) <= 199, f"line is {len(LINE)} characters"
assert "\n" not in LINE and LINE.strip()


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        # Local-run fallback when /output is not writable.
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE + "\n")


if __name__ == "__main__":
    main()
