"""make.fun entry: "The 3-Ingredient Home Recipe That Tastes Expensive".

Writes one recipe line (at most 160 characters) to /output/entry.txt.
The three ingredients are potato gnocchi, salted butter and sage leaves;
the elevating trick is browning the butter and crisping the gnocchi
undisturbed so the shells crackle while the centres stay pillowy.

Python 3, standard library only. No network, no file reads.
"""

from pathlib import Path

LINE = (
    "Crisp 500g potato gnocchi undisturbed 4 min in 60g browning salted "
    "butter, add 12 sage leaves till crisp: nutty, crackling shells, "
    "pillowy centres\u2014pure bistro."
)

OUT = Path("/output/entry.txt")
LIMIT = 160  # competition gate: one line, 1-160 characters, UTF-8


def main():
    text = LINE
    if not (1 <= len(text) <= LIMIT):
        raise ValueError(f"line is {len(text)} chars, gate is 1-{LIMIT}")
    if not text.strip():
        raise ValueError("line must not be blank")
    if "\n" in text or "\r" in text:
        raise ValueError("line must be a single line")
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(text, encoding="utf-8")
    # Round-trip guard (parent revision): exactly the 3-ingredient line on disk.
    assert OUT.read_text(encoding="utf-8") == text, "round-trip mismatch"


if __name__ == "__main__":
    main()
