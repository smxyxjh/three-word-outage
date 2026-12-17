"""A three-word horror story, plus a sighing pager."""

from pathlib import Path

CAP = 140
OUT_FILE = Path("/output/entry.txt")
LINE = "Friday Deploy, Naturally (the pager sighed before it rang)"


def guard(value: str) -> None:
    assert value == value.strip(), "no stray whitespace"
    assert 0 < len(value) <= CAP, f"too long: {len(value)} > {CAP}"


def publish() -> None:
    guard(LINE)
    OUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUT_FILE.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    publish()
