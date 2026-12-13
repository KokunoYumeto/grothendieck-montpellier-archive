"""Cache the already registered classical source for the S7 credit revision.

This lookup follows the complete production freeze and root's repetition check.
It fetches no EGA, SGA, or FGA scan and preserves all earlier receipts.
"""
from __future__ import annotations

import ch04_fetch_primary_s6_s7 as fetcher

fetcher.SOURCES = {
    "kunnemann1993":
        "https://gdz.sub.uni-goettingen.de/download/pdf/PPN356556735_0113/LOG_0011.pdf",
}

if __name__ == "__main__":
    fetcher.main()
