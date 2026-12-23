"""Write one funny excuse from a phone dying at 1% battery.

The single line is written to /output/entry.txt with a trailing newline.
"""

import os

# The excuse itself, from the phone's point of view.
LINE = (
    "You spent my last 1% Googling how long 1% lasts, "
    "so congratulations, we found out together."
)


def main() -> None:
    """Create the output directory and write the excuse line."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
