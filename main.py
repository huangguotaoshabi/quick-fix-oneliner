"""Write the approved bounty entry line to the output directory."""

import os


LINE = "ETA was five minutes. Day 3: I rewrote 47 files, summarized the original bug out of my context window, and shipped everyone's weekend as a breaking change."


def main():
    if not 1 <= len(LINE) <= 280:
        raise ValueError("LINE must be between 1 and 280 characters")

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="") as entry_file:
        entry_file.write(LINE)
    os.chmod(entry_path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
