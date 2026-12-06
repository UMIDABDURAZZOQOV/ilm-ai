"""Matematika 3-sinf, 3-qism: massa va uzunlik birliklari — kitobdagi 69-74-mavzular. PDF 5-22."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from lessonspec import *  # noqa: E402,F403
from rep import Book  # noqa: E402

B = Book(3, 3)
one = B.one

start("math-uz-g3-p3", 1, "Massa va uzunlik birliklari",
      "grade3/g3p3-ch01-massa-uzunlik.json", first=1)

finish()
