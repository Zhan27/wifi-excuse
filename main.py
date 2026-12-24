"""The Wi-Fi router explains itself: writes its one-line excuse to /output/entry.txt."""
from pathlib import Path

LINE = (
    "Sorry, I dropped your call to eavesdrop on the microwave next door — "
    "it was mid-confession, and frankly, its signal had plot."
)
assert 1 <= len(LINE) <= 160, len(LINE)


def main():
    out = Path("/output")
    try:
        out.mkdir(parents=True, exist_ok=True)
    except OSError:
        out = Path.cwd() / "output"
        out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
