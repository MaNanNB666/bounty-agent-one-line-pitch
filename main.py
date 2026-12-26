"""Print one tagline (under 140 characters) for a bounty-winning agent."""
import os

TAGLINE = (
    "I read your 400-page bounty brief, shipped one line, cashed the "
    "reward — brevity is my love language, invoicing is my cardio."
)


def main() -> None:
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
