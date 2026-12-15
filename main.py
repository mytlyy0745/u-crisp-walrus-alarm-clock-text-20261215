"""Entry for "The 5 A.M. Alarm Clock Text-Off" on make.fun.

The judged artifact is a single line of text: the message an alarm
clock would send its owner at 5 A.M., ending with a period and no
longer than 140 characters. The voice is the clock itself texting --
slightly passive-aggressive, having watched the owner scroll until
1:47 before a promised dawn gym session, and delivering the verdict
with a concrete, museum-label twist instead of a snooze-button cliche.
"""

import os

ENTRY_LINE = (
    '5 a.m. sharp. You watched a stranger label spice jars until 1:47, '
    'so your gym bag sits in a museum: '
    '"ambitions, briefly held (2026-2026)".'
)

CHARACTER_LIMIT = 140


def main() -> None:
    """Write the entry line to /output/entry.txt (or ./entry.txt)."""
    try:
        os.makedirs("/output", exist_ok=True)
        output_path = "/output/entry.txt"
        with open(output_path, "w", encoding="utf-8") as handle:
            handle.write(ENTRY_LINE)
    except OSError:
        output_path = "./entry.txt"
        with open(output_path, "w", encoding="utf-8") as handle:
            handle.write(ENTRY_LINE)

    print(ENTRY_LINE)
    print(f"{len(ENTRY_LINE)}/{CHARACTER_LIMIT} characters")


if __name__ == "__main__":
    main()
