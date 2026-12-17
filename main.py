# SPDX-License-Identifier: MIT
"""Just One More Dependency entry program."""

from pathlib import Path

ENTRY = (
    "Just one more tiny helper to delete my unused dependencies; its 212 "
    "transitive packages have already formed a support group for the survivors."
)


def main() -> None:
    text = ENTRY.strip()
    assert text, "entry must not be empty"
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 200, "gate: 1 to 200 characters"
    assert text.encode("utf-8").decode("utf-8") == text, "gate: UTF-8 text"
    assert not text.isspace(), "gate: not only white space"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
