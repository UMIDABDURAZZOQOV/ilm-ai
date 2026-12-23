"""Read the Geografiya textbooks: page text, quote search, page hashes.

Every lesson fact must be traceable to a page of a registered textbook.
This tool is the only way lesson authors (people or agents) read the books,
so the text they quote is exactly the text the validator checks.

usage (run from the repo root):
  python scripts/curriculum/geografiya/tools/geosrc.py books
  python scripts/curriculum/geografiya/tools/geosrc.py pages geo-uz-g5-p1 8 12
  python scripts/curriculum/geografiya/tools/geosrc.py find geo-uz-g5-p1 "Harflarning ma’lum bir tartibda"
  python scripts/curriculum/geografiya/tools/geosrc.py toc geo-uz-g5-p1
  python scripts/curriculum/geografiya/tools/geosrc.py render geo-uz-g5-p1 12   # PNG path

The PDFs live outside Git. Set GEO_SOURCES_DIR, or keep them in
../ilm-ai-geografiya-sources/books next to the repository.
"""
from __future__ import annotations

import hashlib
import json
import os
import re
import sys
import unicodedata
from pathlib import Path

HERE = Path(__file__).resolve().parent
GEO_DIR = HERE.parent
REPO = GEO_DIR.parents[2]
BOOKS_FILE = GEO_DIR / "books.json"

# Every apostrophe-like mark the books use for o‘/g‘/tutuq belgisi.
APOSTROPHES = "‘’ʻʼ`´'"


def registry() -> dict:
    return json.loads(BOOKS_FILE.read_text(encoding="utf-8"))


def book(book_id: str) -> dict:
    for item in registry()["books"]:
        if item["book_id"] == book_id:
            return item
    raise SystemExit(f"unknown book_id {book_id!r}; run `geosrc.py books`")


def sources_dir() -> Path:
    env = os.environ.get("GEO_SOURCES_DIR")
    return Path(env) if env else (REPO / registry()["sources_dir_default"]).resolve()


def display_text(raw: str) -> str:
    """The page text as stored and hashed: NFC, single spaces, one apostrophe."""
    text = unicodedata.normalize("NFC", raw or "")
    text = re.sub(f"[{APOSTROPHES}]", "‘", text)
    text = text.replace(" ", " ").replace(" ", " ").replace(" ", " ")
    return re.sub(r"\s+", " ", text).strip()


def match_key(text: str) -> str:
    """Comparison form for quotes: no spaces, lower case, one apostrophe."""
    return re.sub(r"\s+", "", display_text(text)).casefold()


def sha256_text(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1 << 20), b""):
            digest.update(block)
    return digest.hexdigest()


TESSERACT = os.environ.get("TESSERACT_EXE", r"C:\Program Files\Tesseract-OCR\tesseract.exe")
TESSDATA = os.environ.get("TESSDATA_DIR", str(Path.home() / "tessdata"))


def ocr_page(pdf: Path, number: int) -> str:
    """Text of a scanned page: Tesseract 5 (uzb+eng) on a 300 dpi render.

    Prose comes out well; formulas do not, so read formulas from `render` and
    quote only prose. The output is cached once, so quotes always match it."""
    import subprocess
    import tempfile

    import pymupdf

    with tempfile.TemporaryDirectory() as folder:
        image = Path(folder) / "page.png"
        pymupdf.open(str(pdf))[number - 1].get_pixmap(dpi=300, colorspace=pymupdf.csGRAY).save(str(image))
        out = subprocess.run([TESSERACT, str(image), "stdout", "--tessdata-dir", TESSDATA,
                              "-l", "uzb+eng", "--psm", "3"],
                             capture_output=True, text=True, encoding="utf-8")
    if out.returncode != 0:
        raise SystemExit(f"tesseract failed on page {number}: {out.stderr[-200:]}")
    return out.stdout


def pages(book_id: str) -> list[str]:
    """All page texts of a book (index 0 = PDF page 1), cached next to the PDFs."""
    item = book(book_id)
    pdf = sources_dir() / item["file_name"]
    if not pdf.exists():
        raise SystemExit(f"missing {pdf}; set GEO_SOURCES_DIR")
    # Some older books use a font whose text layer maps letters to other code
    # points (Geometriya 8: "oærta" for "o‘rta"). books.json lists the book's
    # fixes; they change the cache name so fixed and raw text never mix.
    fixes = item.get("text_fixes") or {}
    suffix = "-" + hashlib.sha256(json.dumps(fixes, sort_keys=True).encode()).hexdigest()[:8] if fixes else ""
    if item.get("ocr"):
        suffix += "-ocr"
    cache = sources_dir() / ".cache" / f"{item['sha256']}{suffix}.json"
    if item.get("ocr"):
        if cache.exists():
            return json.loads(cache.read_text(encoding="utf-8"))
        if sha256_file(pdf) != item["sha256"]:
            raise SystemExit(f"{pdf.name} does not match the registered sha256")
        texts = [display_text(ocr_page(pdf, number)) for number in range(1, item["pdf_pages"] + 1)]
        cache.parent.mkdir(parents=True, exist_ok=True)
        cache.write_text(json.dumps(texts, ensure_ascii=False), encoding="utf-8")
        return texts
    if cache.exists():
        return json.loads(cache.read_text(encoding="utf-8"))
    if sha256_file(pdf) != item["sha256"]:
        raise SystemExit(f"{pdf.name} does not match the registered sha256")
    import pypdf  # imported lazily so `books` works without it

    expected = registry()["extractor_version"]
    if pypdf.__version__ != expected:
        raise SystemExit(f"pypdf {pypdf.__version__} != registered {expected}; page hashes would differ")
    reader = pypdf.PdfReader(str(pdf))
    def fixed(raw):
        raw = raw or ""
        if fixes:
            # pypdf prints glyphs of this font as "/G6F" (hex of a cp1252 byte).
            raw = re.sub(r"/G([0-9A-F]{2})", lambda m: bytes([int(m[1], 16)]).decode("cp1252", "replace"), raw)
        for wrong, right in fixes.items():
            raw = raw.replace(wrong, right)
        return raw

    texts = [display_text(fixed(page.extract_text())) for page in reader.pages]
    cache.parent.mkdir(parents=True, exist_ok=True)
    cache.write_text(json.dumps(texts, ensure_ascii=False), encoding="utf-8")
    return texts


def page_text(book_id: str, pdf_page: int) -> str:
    texts = pages(book_id)
    if not 1 <= pdf_page <= len(texts):
        raise SystemExit(f"{book_id} has PDF pages 1..{len(texts)}, not {pdf_page}")
    return texts[pdf_page - 1]


def quote_on_page(book_id: str, pdf_page: int, quote: str) -> bool:
    return match_key(quote) in match_key(page_text(book_id, pdf_page))


def source_ref(book_id: str, pdf_pages: list[int]) -> dict:
    item = book(book_id)
    ordered = sorted(set(pdf_pages))
    return {
        "book_id": book_id,
        "file_name": item["file_name"],
        "sha256": item["sha256"],
        "pdf_pages": ordered,
        "page_text_sha256": [sha256_text(page_text(book_id, p)) for p in ordered],
        "verification": "pdf_text_quote_checked",
    }


def render(book_id: str, pdf_page: int) -> Path:
    """A PNG of one PDF page, to read formulas and drawings the text layer
    scrambles (algebra books set formulas as MathType objects). The picture
    only helps reading: quotes are still checked against the page text."""
    item = book(book_id)
    pdf = sources_dir() / item["file_name"]
    if not 1 <= pdf_page <= item["pdf_pages"]:
        raise SystemExit(f"{book_id} has PDF pages 1..{item['pdf_pages']}, not {pdf_page}")
    out = sources_dir() / ".cache" / "render" / f"{book_id}-p{pdf_page:03d}.png"
    if not out.exists() or out.stat().st_size == 0:  # an interrupted render leaves an empty file
        if sha256_file(pdf) != item["sha256"]:
            raise SystemExit(f"{pdf.name} does not match the registered sha256")
        import pymupdf  # imported lazily: only `render` needs it

        out.parent.mkdir(parents=True, exist_ok=True)
        with pymupdf.open(str(pdf)) as document:
            document[pdf_page - 1].get_pixmap(dpi=150).save(str(out))
    return out


def main(argv: list[str]) -> None:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    if not argv or argv[0] in {"-h", "--help"}:
        print(__doc__)
        return
    command, args = argv[0], argv[1:]
    if command == "books":
        for item in registry()["books"]:
            print(f"{item['book_id']}: {item['title']} — {item['pdf_pages']} PDF pages ({item['file_name']})")
    elif command == "pages":
        book_id, first = args[0], int(args[1])
        last = int(args[2]) if len(args) > 2 else first
        for number in range(first, last + 1):
            print(f"===== {book_id} PDF page {number} =====")
            print(page_text(book_id, number))
    elif command == "find":
        book_id, needle = args[0], " ".join(args[1:])
        hits = [i + 1 for i, text in enumerate(pages(book_id)) if match_key(needle) in match_key(text)]
        print(f"found on PDF pages: {hits}" if hits else "not found")
    elif command == "toc":
        texts = pages(args[0])
        for number, text in enumerate(texts, start=1):
            if "MUNDARIJA" in text.upper() or "MUNDARIJA" in text.upper().replace(" ", ""):
                print(f"===== PDF page {number} =====\n{text}")
    elif command == "render":
        print(render(args[0], int(args[1])))
    else:
        raise SystemExit(f"unknown command {command!r}")


if __name__ == "__main__":
    main(sys.argv[1:])
