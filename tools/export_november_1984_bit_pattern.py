"""Export 비트 패턴 from the November 1984 paper review, preserving printed characters."""
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REVIEW = ROOT / "archive/scans/1984-11/restoration/batch-02/review/listing-review.json"
DIGEST = "f9b303c714a7801237df86a360373d1b558d8712590b8be1236f47093bee269d"
OUTPUT = ROOT / "work/logical-lines/1984-11/0014/bit-pattern.bas"


def build():
    data = REVIEW.read_bytes()
    if hashlib.sha256(data).hexdigest() != DIGEST:
        raise ValueError("Physical row review has changed")
    rows = json.loads(data)["rows"]
    lines = []
    for row in rows:
        fragment = row["text"].removesuffix("\n")
        if row["number"] is not None:
            lines.append(fragment)
        else:
            if not lines[-1].startswith(f"{row['belongs_to']} "):
                raise ValueError(f"Unexpected continuation in {row['region']}")
            lines[-1] += fragment
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_bytes(("\n".join(lines) + "\n").encode("utf-8"))


if __name__ == "__main__":
    build()
