"""Last Cookie Excuse: one funny line, at most 120 characters."""

LINE = (
    "I ended the family's three-day staring contest with the last "
    "Christmas cookie; I refuse to be outlasted by baked goods."
)


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
