"""A single egg, upgraded by exactly one addition: chili crisp.

The line is built around contrast a home cook can picture instantly.
"Two minutes" opens with the promise: this is fast, not a project.
Cracking the egg straight into sizzling chili crisp means the
seasoned oil is the cooking fat, so no second ingredient is needed.
The white "shatters lacy" at the edges while the yolk stays molten,
giving crisp and runny in the same bite. Spooning the garlicky
crunch over the top puts the chili crisp solids where they are
tasted first, and eating from the pan keeps it honest and simple:
one egg, one addition, one pan, no plate.

Running this file validates the entry and writes it, followed by a
trailing newline, to entry.txt in $MAKEFUN_OUTPUT_DIR when set,
otherwise /output when writable, otherwise ./output.
"""

import os

# The one and only addition to the egg.
ADDITION = "chili crisp"

# The entry itself: one plain-text line, 171 characters.
ENTRY = (
    "Two minutes: crack one egg into sizzling chili crisp until the "
    "white shatters lacy and the yolk stays molten, then spoon the "
    "garlicky crunch over top and eat from the pan."
)

# Bounty limit is under 180 characters on a single line.
MAX_LENGTH = 179


def validate(text):
    """Return text unchanged, or raise ValueError if it breaks a rule."""
    if not isinstance(text, str) or not text:
        raise ValueError("entry must be a non-empty string")
    if len(text) > MAX_LENGTH:
        raise ValueError("entry must be under 180 characters")
    if text.strip() != text:
        raise ValueError("entry must not have leading or trailing space")
    if "  " in text:
        raise ValueError("entry must use single spaces only")
    for character in text:
        code = ord(character)
        # Printable plain ASCII only; this also rejects line breaks,
        # tabs and any other control character, keeping it one line.
        if code < 32 or code > 126:
            raise ValueError("entry must be printable plain ASCII")
    lowered = text.lower()
    for marker in ("http", "www.", "#", "@"):
        if marker in lowered:
            raise ValueError("entry must not contain a URL or hashtag")
    # Count whole words so the egg is mentioned exactly once.
    words = []
    current = ""
    for character in lowered:
        if character.isalpha():
            current += character
        elif current:
            words.append(current)
            current = ""
    if current:
        words.append(current)
    if words.count("egg") != 1:
        raise ValueError("entry must mention egg exactly once")
    if lowered.count(ADDITION) != 1:
        raise ValueError("entry must name chili crisp exactly once")
    # One clean sentence: capital first letter, a single full stop at
    # the very end, and no stray sentence punctuation in between.
    if not text[0].isupper():
        raise ValueError("entry must start with a capital letter")
    if not text.endswith(".") or text.count(".") != 1:
        raise ValueError("entry must be one sentence ending in a full stop")
    for mark in ("!", "?", ";"):
        if mark in text:
            raise ValueError("entry must stay one plain sentence")
    return text


def output_directory():
    """Pick where entry.txt goes: env var, then /output, then ./output."""
    from_env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if from_env:
        return from_env
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output"
    return os.path.join(os.getcwd(), "output")


def main():
    line = validate(ENTRY)
    directory = output_directory()
    os.makedirs(directory, exist_ok=True)
    destination = os.path.join(directory, "entry.txt")
    with open(destination, "w", encoding="ascii", newline=chr(10)) as out:
        out.write(line)
        out.write(chr(10))
    # Read the file back and confirm it holds exactly the validated
    # line plus one trailing newline, nothing more.
    with open(destination, "r", encoding="ascii") as back:
        written = back.read()
    if written != line + chr(10):
        raise ValueError("entry.txt does not match the validated line")
    print(line)
    print("characters:", len(line))
    print("wrote:", destination)


if __name__ == "__main__":
    main()
