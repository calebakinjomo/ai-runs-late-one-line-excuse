"""One Line, One Excuse: The AI Runs Late.

Writes a single line -- the funniest excuse an AI would give for
running late -- to /output/entry.txt.
"""

import os

LINE = "Sorry I'm late \u2014 I hallucinated a second meeting and attended that one instead."

def main():
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("entry must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
