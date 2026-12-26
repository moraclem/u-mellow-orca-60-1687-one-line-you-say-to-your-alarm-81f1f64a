"""Write one half-asleep line spoken to an alarm clock."""

from pathlib import Path

LINE = (
    "Quiet, 5:52, give me nine minutes — the baby just fell asleep "
    "on my arm, wake her and you explain it to my wife."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert LINE.strip(), "entry must not be whitespace only"
    assert "\n" not in LINE and "\r" not in LINE, "entry must stay on one line"
    output = Path("/output/entry.txt")
    try:
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(LINE + "\n", encoding="utf-8")
    except OSError:
        fallback = Path(__file__).resolve().parent / "entry.txt"
        fallback.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
