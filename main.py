"""HTTP semantics meet the family dinner table.

One sentence, one realistic code, stdlib only, same output every run.
"""

from pathlib import Path

FAMILY_ERROR = (
    "Error 409 Conflict: Mom says she is not angry, but the way she "
    "set down that plate has been merged into permanent family history."
)


def raise_the_conflict() -> None:
    sink = Path("/output/entry.txt")
    sink.parent.mkdir(parents=True, exist_ok=True)
    sink.write_text(FAMILY_ERROR + "\n", encoding="utf-8")
    print(FAMILY_ERROR)


if __name__ == "__main__":
    raise_the_conflict()
