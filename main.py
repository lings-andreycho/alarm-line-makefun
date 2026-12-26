"""One line said to an alarm clock, for the make.fun bounty.

Writes the single line to /output/entry.txt (UTF-8, one line).
"""
import os

LINE = (
    "Five more minutes and I swear I'll become the kind of person "
    "who exercises, answers emails, and never again negotiates "
    "with a clock at dawn."
)


def main():
    assert 1 <= len(LINE) <= 160
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
