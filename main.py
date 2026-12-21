import os

LINE = (
    "Three carrot bites is too many. "
    "Two bites and one lick — licks count, my tongue did the work."
)


def main():
    # Gate: one line of 1-120 characters, not only whitespace.
    assert 1 <= len(LINE) <= 120, len(LINE)
    assert LINE.strip()
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
