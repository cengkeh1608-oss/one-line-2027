"""One Line, 2027 — entry writer.

Writes the single-sentence 2027 prediction to /output/entry.txt
(MAKEFUN_OUTPUT_DIR when set by the grader, else /output).
"""

import os

LINE = (
    "In 2027, a pawnshop in Jakarta lends against gold bangles at 2% a month "
    "and turns away bitcoin wallets at any price: you can't weigh a password."
)


def check_gate(text):
    """Mirror the sealed scorer's gate: UTF-8 text, 1-200 chars, not only whitespace."""
    assert isinstance(text, str)
    assert 1 <= len(text) <= 200, f"entry is {len(text)} chars, gate is 1-200"
    assert text.strip(), "entry must not be only white space"
    text.encode("utf-8")  # raises if not encodable
    # Task shape: one sentence naming the year and a subject.
    assert text.count(".") == 1 and text.endswith("."), "entry must be one sentence"
    assert "2027" in text, "entry must predict 2027"
    assert "gold" in text and "bitcoin" in text, "entry must name its subjects"


def main():
    check_gate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
