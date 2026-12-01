import os

LINE = "This ice was chiseled from a glacier older than your colony, hand-polished, and it arrives with a tiny umbrella \u2014 because even a penguin deserves a drink that isn't also his floor."

OUT_PATH = "/output/entry.txt"


def main():
    os.makedirs("/output", exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(OUT_PATH, 0o644)


if __name__ == "__main__":
    main()
