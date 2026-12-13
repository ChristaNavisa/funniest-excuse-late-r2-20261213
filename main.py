"""Write one excuse for being late to entry.txt."""

import os

LINE = (
    "I left early, then spent 25 minutes in my car rehearsing "
    "a 'good morning' that didn't sound like a threat."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
