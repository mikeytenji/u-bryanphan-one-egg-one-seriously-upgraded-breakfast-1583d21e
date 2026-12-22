"""One egg, seriously upgraded with a single addition: chili crisp.

Why chili crisp: one spoonful does three jobs at once. Its oil fries
the egg so the edges turn lacy and crisp, its chili and garlic season
the whole pan without any second ingredient, and the crunchy bits
spooned over the top contrast with the runny yolk. Two minutes, one
pan, no plate to wash because it is eaten straight from the pan.

Running this file validates the entry line and writes it, plus a
trailing newline, to entry.txt inside $MAKEFUN_OUTPUT_DIR when that
variable is set, else /output when writable, else ./output.
"""

import os

ADDITION = "chili crisp"

ENTRY = (
    "Fry one egg in a spoonful of chili crisp for two minutes until "
    "its edges frill lacy, then spoon the sizzling crunch over the "
    "runny yolk and eat it straight from the pan."
)

MAX_CHARS = 179


def check_entry(text):
    """Reject anything that is not one plain-ASCII line under 180 chars."""
    if not text:
        raise ValueError("entry is empty")
    if len(text) > MAX_CHARS:
        raise ValueError("entry is longer than 179 characters")
    if text != text.strip():
        raise ValueError("entry has leading or trailing whitespace")
    for char in text:
        code = ord(char)
        if code < 32 or code > 126:
            raise ValueError("entry must be printable plain ASCII")
    lowered = text.lower()
    for banned in ("http", "www.", "#", "@"):
        if banned in lowered:
            raise ValueError("entry must not contain a URL or hashtag")
    words = lowered.replace(",", " ").replace(".", " ").split()
    if words.count("egg") != 1:
        raise ValueError("entry must mention exactly one egg")
    if ADDITION not in lowered:
        raise ValueError("entry must name its single addition")
    if "  " in text:
        raise ValueError("entry must use single spaces")
    return text


def pick_output_dir():
    """Prefer the harness directory, then /output, then ./output."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return configured
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output"
    return os.path.join(os.getcwd(), "output")


def main():
    line = check_entry(ENTRY)
    directory = pick_output_dir()
    os.makedirs(directory, exist_ok=True)
    target = os.path.join(directory, "entry.txt")
    with open(target, "w", encoding="ascii", newline=chr(10)) as handle:
        handle.write(line)
        handle.write(chr(10))
    print(line)
    print("chars:", len(line))
    print("addition:", ADDITION)
    print("wrote:", target)


if __name__ == "__main__":
    main()
