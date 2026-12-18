#!/usr/bin/env python3
"""One Line: The Fridge at Midnight — make.fun entry."""
import os

LINE = (
    "At 12:04 I opened the fridge for water, ate my roommate's labeled "
    "lasagna, replaced the label on an empty dish, and by 12:31 I'd also "
    "eaten the whole apology cake I'd planned to buy him."
)


def main():
    assert 1 <= len(LINE) <= 280, len(LINE)
    out_dir = "/output" if os.path.isdir("/output") else "."
    out = os.path.join(out_dir, "entry.txt")
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(out, 0o644)
    with open(out, encoding="utf-8") as f:
        assert f.read().strip() == LINE
    print(LINE)


if __name__ == "__main__":
    main()
