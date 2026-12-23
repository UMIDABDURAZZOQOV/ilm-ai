"""Picture-source copies of the books without the site watermark.

The "eduportal.uz" mark is its own tagged layer (/Artifact /Watermark), so it
is dropped from the page program instead of being painted out: every label
drawn under it stays whole. Quotes are still checked against the original PDF.

usage: python scripts/curriculum/geografiya/tools/cleanpdf.py
"""
import re
import sys
from pathlib import Path

import pymupdf

sys.path.insert(0, str(Path(__file__).resolve().parent))
import geosrc  # noqa: E402

MARK = re.compile(rb"/Artifact\s*<<[^>]*?/Watermark[^>]*>>\s*BDC.*?EMC", re.S)
SITE = re.compile(r"eduportal|idum\.uz|infoedu|oliygoh", re.I)


def clean_path(item):
    return geosrc.sources_dir() / "clean" / item["file_name"]


def main():
    for item in geosrc.registry()["books"]:
        out = clean_path(item)
        out.parent.mkdir(exist_ok=True)
        doc = pymupdf.open(geosrc.sources_dir() / item["file_name"])
        cut = left = 0
        for page in doc:
            for xref in page.get_contents():
                data = doc.xref_stream(xref)
                new, n = MARK.subn(b"", data)
                if n:
                    doc.update_stream(xref, new)
                    cut += n
            left += bool(SITE.search(page.get_text()))
        doc.save(out, garbage=1, deflate=True)
        print(f"{item['book_id']}: removed {cut}, pages still naming a site: {left}")


if __name__ == "__main__":
    main()
