"""The 2027 Chaos Forecast Open — entry program.

Writes one forecast line (at most 140 characters) to entry.txt
inside the output folder. Deterministic: standard library only,
no clock, no randomness, no network, no machine state.
"""

import os

FORECAST = (
    "In 2027 the ATM queue stretches past the pawn shop, a man counts "
    "$140 in rent money and mutters, 'That's my whole week's pay, gone.'"
)


def output_dir():
    # Grader runs read-only as uid 65534 with cwd /: never write into
    # the repo. Only the harness-provided env dir, else /output.
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main():
    # Self-check so a typo in the line can never silently ship an
    # invalid entry: one line, 1-140 characters, no trailing newline.
    if not 1 <= len(FORECAST) <= 140:
        raise ValueError("forecast must be 1-140 characters")
    if "\n" in FORECAST or "\r" in FORECAST:
        raise ValueError("forecast must be a single line")
    if not FORECAST.strip():
        raise ValueError("forecast must not be only whitespace")
    folder = output_dir()
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(FORECAST)
    # The grader reads entry.txt as another user: make it world-readable.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
