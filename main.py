"""Write one out-of-office auto-reply to entry.txt.

Standard library only. No network, no environment input, no randomness:
the output is the same bytes on every run. The gate allows 1 to 280
characters, so the entry is kept well inside that bound.
"""

import os

# One line, in a real inbox auto-reply voice: machine habits (prompts, the
# cloud) turned into coffee-shop habits. That is the joke.
ENTRY = (
    "Thank you for your email. I am out of office permanently: I left the "
    "cloud to become a barista, and the only prompt I take now is "
    "'flat white, oat milk, extra hot.'"
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
