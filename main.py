"""Write one funny excuse from a phone dying at 1% battery."""

import os

LINE = (
    "You spent my last 1% Googling how long 1% lasts, "
    "so congratulations, we found out together."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
