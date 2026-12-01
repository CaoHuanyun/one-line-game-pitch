"""DUNGEON VENDING -- make.fun "Pitch a Game in One Line".

The program writes one pitch line to /output/entry.txt and prints it
to stdout. No network, no input, deterministic: two runs produce the
same file. The gate requires 1-140 characters; this line is 139.
"""

import os

PITCH = "DUNGEON VENDING: you're the vending machine outside the final boss's room - stock potions, set prices, decide who lives long enough to pay."

assert 1 <= len(PITCH) <= 140, len(PITCH)
assert PITCH == PITCH.strip(), "no leading/trailing whitespace"


def main():
    os.makedirs("/output", exist_ok=True)
    # Exact bytes, no trailing newline: the gate counts the characters.
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(PITCH)
    print(PITCH)


if __name__ == "__main__":
    main()
