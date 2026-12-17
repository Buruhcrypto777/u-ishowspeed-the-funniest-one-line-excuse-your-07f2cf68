import os

LINE = (
    "I didn't vanish — after that gust flipped me inside-out at the bus stop, "
    "I entered witness protection as a lampshade."
)


def main():
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
