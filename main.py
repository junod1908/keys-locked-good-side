# The Good Side of the Door
"""Write the one-sentence entry to /output/entry.txt."""
import os

LINE = "You sat on us in your jeans all morning, so when the latch clicked we took the hook, the quiet, and the good side of the door."


def main():
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert LINE.count(".") == 1 and LINE.endswith("."), LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
