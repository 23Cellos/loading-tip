import os

TEXT = 'Tip: Saying "you too" when the waiter says "enjoy your meal" permanently locks you out of that restaurant\'s fast-travel point.'


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
