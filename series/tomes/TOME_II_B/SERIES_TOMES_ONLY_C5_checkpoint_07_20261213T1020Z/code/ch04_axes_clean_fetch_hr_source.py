"""Cache the primary Hodge--Riemann reference opened for S7 production.

This post-comparison source lookup is separate from all independent freezes.
It fetches no EGA, SGA, or FGA scan and refuses to replace an earlier receipt.
"""
from __future__ import annotations

import ch04_fetch_primary_s6_s7 as fetcher

fetcher.SOURCES = {
    "decataldo_migliorini2005":
        "https://www.numdam.org/article/ASENS_2005_4_38_5_693_0.pdf",
}

if __name__ == "__main__":
    fetcher.main()
