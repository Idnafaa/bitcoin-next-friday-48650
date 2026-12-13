"""Publish a one-line Bitcoin call for Friday, 18 December 2026.

The forecast, in brief: spot-ETF money has started coming back after
six weeks of leaving, which supports a continued relief bounce, but
the market already showed on 10 December that sellers are waiting
above $50K, so the bounce should stall well short of a breakout.
This program simply writes that call, unchanged, to ``entry.txt``
inside the output directory the harness points it at.
"""

import os

# The call itself: one exact dollar figure first, then the reason.
# Kept as two fragments so the price and the reasoning stay readable
# side by side when the line is reviewed.
PRICE_CALL = "$48,650 next Friday, Dec 18: "
REASONING = (
    "spot ETFs snapped six outflow weeks with $571M in, "
    "but Dec 10's failed $50K reclaim leaves trapped sellers "
    "capping the bounce."
)

# Where the harness may say output belongs, most specific first.
OUTPUT_HINTS = ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR")
DEFAULT_OUTPUT = "/output"


def forecast_line():
    """Return the complete one-line forecast."""
    return PRICE_CALL + REASONING


def pick_output_directory(env=None):
    """Resolve the output directory from the environment."""
    env = os.environ if env is None else env
    for name in OUTPUT_HINTS:
        value = env.get(name)
        if value:
            return value
    return DEFAULT_OUTPUT


def emit(directory):
    """Write the forecast line into ``directory/entry.txt``."""
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(forecast_line() + "\n")
    return path


if __name__ == "__main__":
    emit(pick_output_directory())
