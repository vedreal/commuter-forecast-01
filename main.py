"""Charm the Commuter: forecast a city that isn't.

Entry for the make.fun bounty
u-golden-heron-44-charm-the-commuter-forecast-a-city-4018259e.

The forecast: Queueborough, a city that does not exist, gets light
rain and long queues, and the train arrives at exactly the moment
the commuter gives up waiting. The joke is written for the bored
commuter reading the weather at a rainy bus stop: the forecast
keeps the rhythm of broadcast weather, names the invented city,
and turns the commuter's own daily defeat into the punchline.

The program writes the single forecast line to /output/entry.txt.
"""

import os

ENTRY = (
    "Today in Queueborough: light rain, long queues, and a 100% "
    "chance the train arrives just as you give up waiting."
)


def main() -> None:
    line = ENTRY.strip()
    if not line:
        raise ValueError("entry must not be empty or whitespace only")
    if not 1 <= len(line) <= 140:
        raise ValueError(f"entry must be 1-140 chars, got {len(line)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
