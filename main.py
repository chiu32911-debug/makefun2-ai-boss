"""Write the entry line to /output/entry.txt (and print it). Stdlib only."""

from pathlib import Path

# The one-line entry, exactly as the house judge reads it.
ENTRY = "Hire me: I prompt clearly, verify every output, and never blame the model in the post-mortem."


def main() -> None:
    try:
        out = Path("/output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(ENTRY + "\n", encoding="utf-8")
    except OSError:
        out = Path("output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
