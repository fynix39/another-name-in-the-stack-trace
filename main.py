"""Write the one-line excuse for needing just one more dependency."""

import os

# The agent can write the three lines itself; what it is really
# importing is someone else to blame when the stack trace lands.
LINE = (
    "Just one more tiny helper: I can write its three lines, but I need "
    "another maintainer's name in the stack trace when it breaks."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
