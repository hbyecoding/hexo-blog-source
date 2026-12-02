"""Extract PDF text and render selected one-based pages for review."""

import sys
from pathlib import Path

import fitz


source = Path(sys.argv[1]).expanduser().resolve()
output_dir = Path(sys.argv[2]).expanduser().resolve()
page_numbers = [int(value) for value in sys.argv[3:]]
output_dir.mkdir(parents=True, exist_ok=True)

with fitz.open(source) as document:
    page_count = len(document)
    text = "".join(
        f"\n\n===== PAGE {number} =====\n\n{page.get_text()}"
        for number, page in enumerate(document, 1)
    )
    for number in page_numbers:
        if number < 1 or number > len(document):
            raise ValueError(f"Page {number} is outside 1-{len(document)}")
        image = document[number - 1].get_pixmap(matrix=fitz.Matrix(1.6, 1.6))
        image.save(output_dir / f"page-{number}.png")

(output_dir / "paper.extracted.txt").write_text(text, encoding="utf-8")
print(f"Extracted {page_count} pages to {output_dir}")
