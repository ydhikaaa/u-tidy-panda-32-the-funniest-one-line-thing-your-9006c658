"""Last words of a laptop dying at 1% battery.

The program writes exactly one line to /output/entry.txt: the laptop's
funny, dramatic farewell, spoken to the people about to lose it.
"""

import os

# Final farewell, sharpened after the first draft: the charger gets the
# love confession, and the 47 Chrome tabs get buried with it because
# they never closed either. One breath, no setup, pure laptop voice.
LINE = (
    "Tell my charger I loved her; bury my 47 Chrome tabs with me, "
    "they never closed either."
)

assert 1 <= len(LINE) <= 120, "the gate allows 1 to 120 characters"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
