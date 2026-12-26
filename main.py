"""Entry for make.fun bounty: Santa's Backup Reindeer: The One-Line Naming Contest."""

import os

LIMIT = 160
LINE = "Sir Reginald von Snackhoof, who only flies if the route passes a bakery and accepts carrots as bribes, not payment."


def main() -> None:
    assert len(LINE) <= LIMIT, f"line is {len(LINE)} chars, over the {LIMIT}-char limit"
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
