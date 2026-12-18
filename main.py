import os

TEXT = (
    "It dangled there like a lonely Christmas ornament, so I adopted "
    "the last cookie into my stomach for safekeeping."
)


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
