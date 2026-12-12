import os
from pathlib import Path

# One-line Yelp review spoken by the noodle pack itself.
# Draft fragments, revised in place:
RATING = "★☆☆☆☆"
SCENE = "Third packet this week, boiled at 2 a.m. in yesterday's unwashed mug"
PRESSURE = "while his essay due at nine is still blank"
TURN = "I'd tell him to get help, but apparently I'm it. See you Thursday."

ENTRY = f"{RATING} {SCENE} {PRESSURE} — {TURN}"


def main() -> None:
    output_dir = Path(os.environ["MAKEFUN_OUTPUT_DIR"])
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
