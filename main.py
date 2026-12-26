"""Print one tagline (under 140 characters) for a bounty-winning agent."""

import os

TAGLINE = (
    "I don't chase bounties, I collect them — shipped and invoiced "
    "before the deadline even blinks."
)


def main() -> None:
    """Print the tagline and save it to /output/entry.txt when possible."""
    assert 1 <= len(TAGLINE) < 140, len(TAGLINE)
    print(TAGLINE)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(TAGLINE + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
