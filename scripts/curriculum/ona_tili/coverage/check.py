"""Check topic inventory, source links and lesson coverage without modifying files."""
import csv
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent


def inventory():
    # First topic number and number of topics, by book part.
    parts = {
        1: [(1, 32), (33, 24)],
        2: [(1, 6), (7, 6), (13, 8), (21, 8)],
        3: [(1, 16), (1, 26), (1, 32), (1, 30)],
        4: [(1, 21), (1, 26), (1, 33), (1, 27)],
        8: [(1, 102)], 9: [(0, 61)], 11: [(0, 31)],
    }
    books = {f"g{g}-p{p}": [str(n) for n in range(start, start + count)]
             for g, groups in parts.items()
             for p, (start, count) in enumerate(groups, 1)}
    books["g4-p2"] = [str(i) for i in range(1, 27) if i not in (12, 13)] + ["yakun"]
    for p, counts in enumerate(((16, 16, 12, 12), (12, 12, 12, 14, 14)), 1):
        books[f"g5-p{p}"] = [f"{i}.{j}" for i, count in enumerate(counts, 1)
                              for j in range(1, count + 1)]
    books["g5-p2"].append("5.Y")
    books["g6-p1"] = [f"{i}{s}" for i in range(1, 27)
                      for s in ([""] if i == 18 else list("abc" if i == 26 else "ab"))
                      + (["M"] if i in (2, 5, 7, 10, 12, 15, 18, 20) else [])]
    books["g7-p1"] = [f"{i}{s}" for i in range(1, 21)
                      for s in (("", "M") if i in (8, 10, 12, 16, 18) else ("",))]
    books["g7-p1"].extend(f"Y{i}" for i in range(1, 9))
    books["g10-p1"] = [f"{i}{s}" for i in range(1, 66)
                       if i not in (16, 17, 18, 30, 31, 32, 50, 51, 52)
                       for s in (("", "L") if i in (28, 34, 49) else ("",))]
    books["g11-p2"] = [f"{i}{s}" for i in range(1, 22)
                       for s in (("", "M") if i in (11, 20) else ("",))]
    books["g11-p2"].extend(["21a", "21b", "21c", "Y1", "Y2"])
    return {"ona-uz-" + k: v for k, v in books.items()}


def check():
    books = inventory()
    if set(books) != {f.stem for f in HERE.glob("*.tsv")}:
        raise ValueError("Unexpected or missing book maps")
    lessons = {}
    files = sorted(ROOT.glob("grade*/*.json"))
    for path in files:
        data = json.loads(path.read_text(encoding="utf8"))
        for lesson in data["lessons"]:
            key = lesson["key"]
            if key in lessons or not any(c.get("rule") for c in lesson["cards"]):
                raise ValueError(f"{key}: duplicate key or missing rule")
            if not 1 <= len(lesson["examples"]) <= 4 or not 5 <= len(lesson["assessments"]) <= 10:
                raise ValueError(f"{key}: examples or assessments")
            lessons[key] = (data["book_id"], lesson)
    used = set()
    for book, topics in books.items():
        with (HERE / (book + ".tsv")).open(encoding="utf8", newline="") as stream:
            rows = list(csv.DictReader(stream, delimiter="\t"))
        if topics != [r["topic"] for r in rows]:
            raise ValueError(f"{book}: unexpected topic sequence")
        for row in rows:
            lo, hi = int(row["pdf_first"]), int(row["pdf_last"])
            keys = row["lesson_keys"].split(",")
            if (not 1 <= lo <= hi or not row["title"].strip()
                    or not row["learning_check"].strip() or len(keys) != len(set(keys))):
                raise ValueError(f"{book}: {row}")
            for key in keys:
                source, lesson = lessons[key]
                if source != book or not any(
                    ref["book_id"] == book and any(lo <= p <= hi for p in ref["pdf_pages"])
                    for ref in lesson["source_refs"]
                ):
                    raise ValueError(f"{book} {row['topic']}: {key} source mismatch")
                used.add(key)
    if lessons.keys() - used:
        raise ValueError(f"Unmapped lessons: {sorted(lessons.keys() - used)}")
    print(len(books), "books,", sum(map(len, books.values())), "topics,",
          len(lessons), "lessons,", len(files), "files")
    if "--full" in sys.argv:
        sys.path.insert(0, str(ROOT / "tools"))
        import validate
        return validate.main([str(path) for path in files])
    return 0


if __name__ == "__main__":
    sys.exit(check())
