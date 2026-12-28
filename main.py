"""Write the song-on-repeat one-liner entry to /output/entry.txt (1-200 chars)."""

import os

LINE = (
    "'The Night We Met' by Lord Huron — 1,906 plays since March, and I "
    "always restart it before the final line, because in my version "
    "she hasn't left yet."
)


def main():
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
