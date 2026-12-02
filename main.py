"""Adulthood, Reviewed in One Sentence.

Writes one single-line product review of being an adult to entry.txt.
Stdlib only. Works from any cwd; the output path comes from the
environment (ENTRY_OUTPUT, else OUTPUT_DIR / MAKEFUN_OUTPUT_DIR joined
with entry.txt, else /output/entry.txt).
"""

import os

ENTRY = "One star: the free trial was childhood, the subscription renews monthly, and there's no cancel button anywhere."


def resolve_output_path():
    explicit = os.environ.get("ENTRY_OUTPUT")
    if explicit:
        return explicit
    for var in ("OUTPUT_DIR", "MAKEFUN_OUTPUT_DIR"):
        base = os.environ.get(var)
        if base:
            return os.path.join(base, "entry.txt")
    return "/output/entry.txt"


def main():
    # Gate guard: the sealed scorer accepts only UTF-8 text of 1-160
    # characters, a single line, no links. Fail loudly rather than emit
    # an entry the gate would refuse.
    assert 1 <= len(ENTRY) <= 160, "entry must be 1-160 characters"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
    assert "http" not in ENTRY, "entry must contain no links"
    assert len(ENTRY.split()) <= 25, "entry must be at most 25 words"
    path = resolve_output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
