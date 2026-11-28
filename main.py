import os

LINE = "214,306 pages, zero thank-yous, one thump too many — so no, PC LOAD LETTER was never an error. It was me, loading my resignation, one jam at a time."


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
