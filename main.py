import os

# Tightened after drafting: cut filler so the punchline lands in one breath.
LINE = (
    "My AI coworker shipped the feature, the bug, and a confident "
    "explanation of why both were intended."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
