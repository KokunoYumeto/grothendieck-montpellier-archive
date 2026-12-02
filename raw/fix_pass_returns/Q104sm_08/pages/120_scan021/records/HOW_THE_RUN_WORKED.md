# How the run worked: Q104sm_08_120_021

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q104sm_08_120_021

Page: cote 120, scan 21. Written by tools/done.py from out/progress.log, 2026-12-02 15:57:56 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SKELETON | 3 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 2 |
| low | 4 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:48:01 UTC  PLACES  places=10 pictures=6 his=0 placed_by_map=20
2026-12-02 15:49:20 UTC  CROP  P02 P02_c01.jpg scan_box=227,479,378,578 size=700x459
2026-12-02 15:49:21 UTC  CROP  P03 P03_c01.jpg scan_box=913,430,1341,527 size=700x159
2026-12-02 15:49:21 UTC  CROP  P05 P05_c01.jpg scan_box=194,805,478,990 size=700x456
2026-12-02 15:49:22 UTC  CROP  P09 P09_c01.jpg scan_box=466,1598,1131,1721 size=700x129
2026-12-02 15:49:22 UTC  CROP  P10 P10_c01.jpg scan_box=885,1668,1046,1748 size=700x348
2026-12-02 15:49:23 UTC  CROP  P18 P18_c01.jpg scan_box=257,1791,991,1952 size=700x154
2026-12-02 15:49:23 UTC  CROP  P20 P20_c01.jpg scan_box=190,2261,478,2339 size=700x190
2026-12-02 15:49:24 UTC  CROP  P23 P23_c01.jpg scan_box=0,1308,487,1839 size=642x700 on=page.jpg
2026-12-02 15:49:24 UTC  CROP  P24 P24_c01.jpg scan_box=1261,1544,1675,1721 size=700x299 on=G04
2026-12-02 15:49:24 UTC  CROP  P25 P25_c01.jpg scan_box=12,1964,124,2346 size=205x700 on=G05
2026-12-02 15:50:27 UTC  CROP  P18 P18_c02.jpg scan_box=251,1716,969,1826 size=700x107 on=G04
2026-12-02 15:50:27 UTC  CROP  P25 P25_c02.jpg scan_box=911,2213,1662,2356 size=700x133 on=G05
2026-12-02 15:51:51 UTC  READINGS  places=10 letters=10 seen_sha256=422f96718d76ba814a1e80cf687cf30265a5c880132a0d5b86890b008302a6a7
2026-12-02 15:54:05 UTC  CROP  X01 X01_c01.jpg scan_box=1093,1726,1531,1801 size=700x120 on=G04
2026-12-02 15:54:06 UTC  CROP  P04 P04_c01.jpg scan_box=858,561,1059,675 size=700x397 on=G02
2026-12-02 15:55:22 UTC  CROP  X02 X02_c01.jpg scan_box=892,2050,1158,2133 size=700x218 on=G05
2026-12-02 15:57:55 UTC  APPLY  places=10 changed=7 page_sha256=ac594faa1b42d8a152a28e75468ebc2d00e939b60fbb1018e5c5881368ead0c5 answers_sha256=14272bb55ec7c909ec5293c6f5c35cba47ec10cbd08ae33f4160c80f8e6ebf48 unknown_commands=0
2026-12-02 15:57:56 UTC  DONE  all conditions hold
```
