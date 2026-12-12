import os
from pathlib import Path

RATING = "★☆☆☆☆"
PACKET_COUNT = "Third packet this week,"
SCENE = "boiled at 2 a.m. in yesterday's unwashed mug"
ESSAY = "while his essay due at nine is still blank"
TURN = "I'd tell him to get help, but apparently I'm it."
NEXT_VISIT = "See you Thursday."


def compose_review():
    pieces = [RATING, PACKET_COUNT, SCENE, ESSAY, "—", TURN, NEXT_VISIT]
    return " ".join(pieces)


def main():
    out_dir = Path(os.environ["MAKEFUN_OUTPUT_DIR"])
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(compose_review() + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
