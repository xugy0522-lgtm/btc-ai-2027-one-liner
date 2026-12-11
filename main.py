"""One Line for 2027: Bitcoin and AI — make.fun entry.

Writes the prediction line to /output/entry.txt when run by the grader,
otherwise writes ./entry.txt and prints it for local testing.
"""

import os

LINE = (
    "I'd give it 65%: during 2027, a prompt-injected AI agent will drain "
    "at least 10 BTC from a hot wallet, teaching agent wallets hard "
    "spending caps the expensive way."
)


def main() -> None:
    # Gate: one line, 1-200 characters, not only whitespace.
    assert LINE.strip() and "\n" not in LINE and len(LINE) <= 200
    if os.path.isdir("/output"):
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    else:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
        print(LINE)


if __name__ == "__main__":
    main()
