"""Export UniNote Figure 2 from the author's CC BY 4.0 PDF."""

import sys
from pathlib import Path

import fitz


source = Path(sys.argv[1]).expanduser().resolve()
target = Path(sys.argv[2]).expanduser().resolve()
target.parent.mkdir(parents=True, exist_ok=True)

with fitz.open(source) as document:
    page = document[3]
    figure = fitz.Rect(50, 80, 562, 330)
    page.get_pixmap(matrix=fitz.Matrix(2, 2), clip=figure).save(target)

print(target)
