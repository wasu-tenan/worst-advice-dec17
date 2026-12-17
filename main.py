# Worst advice confessed in one line: cheap shortcut, flooded rooms, koi.
import os

LINE = (
    'My uncle Dedi said "never pay a plumber, YouTube it"; '
    "3 flooded rooms and $900 later, a koi lives in my bathtub."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as entry:
        entry.write(LINE)


if __name__ == "__main__":
    main()
