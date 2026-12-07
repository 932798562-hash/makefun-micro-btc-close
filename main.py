# Bitcoin Closing Price on 7 December - make.fun entry
# Program/v1 harness: this program writes the entry text to /output/entry.txt.
import os

LINE = (
    "$47,214 - Sunday's capitulation low at $40,953 sparked a short-covering "
    "relief bounce that reclaims the $47,000 intraday shelf into the close, "
    "as dip buyers outweigh the AI-encryption fear behind the month's slide."
)


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)

    for p in ("/output/entry.txt", "entry.txt"):
        if os.path.exists(p):
            os.chmod(p, 0o644)
if __name__ == "__main__":
    main()
