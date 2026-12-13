"""Write a single Bitcoin price call for Friday 18 December 2026.

Reasoning behind the number: after nine down weeks, US spot-ETF
flows turned positive again last week ($571M in, ending a six-week
outflow streak), which argues the relief bounce has a real bid
under it. Against that, the 10 December push through $50K was
rejected the same day, so trapped buyers from higher up are likely
sellers into strength. Net: higher by Friday, but capped well
below the level that just failed.
"""

import os
from pathlib import Path

CALL = {
    "price": "$48,650",
    "when": "next Friday, Dec 18",
    "why": (
        "spot ETFs snapped six outflow weeks with $571M in, "
        "but Dec 10's failed $50K reclaim leaves trapped sellers "
        "capping the bounce."
    ),
}


def render(call=CALL):
    """Assemble the entry line from its three parts."""
    return "{price} {when}: {why}".format(**call)


def output_directory():
    """First harness-provided output folder, else /output."""
    for variable in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        folder = os.getenv(variable)
        if folder:
            return Path(folder)
    return Path("/output")


def main():
    folder = output_directory()
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(render() + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
