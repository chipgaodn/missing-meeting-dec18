"""Write one excuse for missing a meeting."""

from pathlib import Path

LINE = (
    "Sorry, I remembered one minute in, then spent the whole meeting "
    "drafting this excuse instead of just joining late."
)


def main() -> None:
    assert 1 <= len(LINE) <= 150
    assert len(LINE.split()) <= 20
    assert "\n" not in LINE and LINE.strip() == LINE
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
