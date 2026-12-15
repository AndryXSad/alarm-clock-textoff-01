"""The 5 A.M. Alarm Clock Text-Off entry.

Writes one short line: the text an alarm clock would send its owner at
5 A.M. The joke gives the blanket a long, doomed negotiation on the
sleeper's behalf, with the smug clock cheerfully announcing the result.
"""

import os

LINE = (
    "It's 5 A.M. Your blanket negotiated all night on your behalf, "
    "and I am pleased to announce it lost."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
