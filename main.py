from pathlib import Path

ENTRY = "Sorry I jammed before your deadline, but page one said 'as discussed' — I was there, and nothing was discussed."


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
