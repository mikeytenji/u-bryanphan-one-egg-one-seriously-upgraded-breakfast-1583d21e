"""One egg, one seriously upgraded breakfast.

Writes a single plain-text line (one egg plus exactly one addition)
to entry.txt in MAKEFUN_OUTPUT_DIR, or /output, or ./output.
"""

import os

LINE = (
    "Fry one egg in a spoonful of chili crisp for two minutes until "
    "its edges frill lacy, then spoon the sizzling crunch over the "
    "runny yolk and eat it straight from the pan."
)


def validate(line):
    if not 1 <= len(line) <= 179:
        raise ValueError("line must be 1-179 characters")
    for char in line:
        code = ord(char)
        if code < 32 or code == 127:
            raise ValueError("line must not contain control characters")
        if code > 126:
            raise ValueError("line must be plain ASCII")
    if chr(10) in line or chr(13) in line:
        raise ValueError("line must be a single line")


def output_dir():
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return configured
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output"
    return os.path.join(os.getcwd(), "output")


def main():
    validate(LINE)
    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="ascii", newline=chr(10)) as handle:
        handle.write(LINE + chr(10))
    print(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()
