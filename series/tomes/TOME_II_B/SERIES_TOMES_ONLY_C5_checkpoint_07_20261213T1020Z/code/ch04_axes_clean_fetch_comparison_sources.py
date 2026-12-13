"""Fetch only the three already-opened S7 comparison primary PDFs.

This source-informed cache operation is separate from the frozen clean reproof.
The imported fetcher checks the PDF signature and refuses receipt/cache overwrite.
No EGA, SGA, or FGA scans are fetched.
"""
from __future__ import annotations

import ch04_fetch_primary_s6_s7 as fetcher


fetcher.SOURCES = {
    "katz_lammlf": "https://web.math.princeton.edu/~nmk/LAMMLF.pdf",
    "oort_agroots": "https://webspace.science.uu.nl/~oort0109/AGRoots-final.pdf",
    "olsson65": "https://library.slmath.org/books/Book59/files/65olsson.pdf",
}


if __name__ == "__main__":
    fetcher.main()
