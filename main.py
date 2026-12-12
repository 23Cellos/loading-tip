"""Write the fixed loading-screen tip to /output/entry.txt.

Running this module creates /output if needed and writes the entry
text below, verbatim, plus one trailing newline, encoded as UTF-8.
"""

import os

# Fixed entry text: do not edit, paraphrase, or change punctuation.
TEXT = 'Tip: Saying "you too" when the waiter says "enjoy your meal" permanently locks you out of that restaurant\'s fast-travel point.'


def main():
    # Ensure the output directory exists before writing the entry file.
    os.makedirs("/output", exist_ok=True)
    # Write UTF-8 with a single trailing newline; "\n" avoids translation.
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
