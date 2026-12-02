# How the run worked: Q80_04_80_021

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q80_04_80_021

Page: cote 80, scan 21. Written by tools/done.py from out/progress.log, 2026-12-02 09:05:48 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| PLAIN | 1 |
| SKELETON | 4 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 13 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 10 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:21:26 UTC  PLACES  places=16 pictures=3 his=0 placed_by_map=12
2026-12-02 08:22:36 UTC  CROP  P01 P01_c01.jpg scan_box=250,373,420,480 size=700x441
2026-12-02 08:22:37 UTC  CROP  P02 P02_c01.jpg scan_box=755,322,943,470 size=700x551
2026-12-02 08:22:37 UTC  CROP  P03 P03_c01.jpg scan_box=601,389,735,485 size=700x501
2026-12-02 08:22:38 UTC  CROP  P04 P04_c01.jpg scan_box=1044,431,1162,526 size=700x564
2026-12-02 08:22:38 UTC  CROP  P05 P05_c01.jpg scan_box=1699,27,2163,388 size=700x545 on=page.jpg
2026-12-02 08:22:38 UTC  CROP  P06 P06_c01.jpg scan_box=1851,368,2210,503 size=700x263
2026-12-02 08:22:39 UTC  CROP  P07 P07_c01.jpg scan_box=1399,611,2235,744 size=700x111 on=page.jpg
2026-12-02 08:22:39 UTC  CROP  P08 P08_c01.jpg scan_box=391,746,632,853 size=700x311
2026-12-02 08:22:40 UTC  CROP  P09 P09_c01.jpg scan_box=656,744,1768,814 size=700x44
2026-12-02 08:22:40 UTC  CROP  P11 P11_c01.jpg scan_box=488,894,990,970 size=700x106
2026-12-02 08:22:41 UTC  CROP  P13 P13_c01.jpg scan_box=873,940,1116,1031 size=700x262
2026-12-02 08:22:41 UTC  CROP  P15 P15_c01.jpg scan_box=994,1043,1313,1148 size=700x230
2026-12-02 08:22:41 UTC  CROP  P16 P16_c01.jpg scan_box=1678,1149,1801,1223 size=700x421
2026-12-02 08:22:42 UTC  CROP  P17 P17_c01.jpg scan_box=1485,1346,1613,1429 size=700x454
2026-12-02 08:24:21 UTC  READINGS  places=16 letters=31 seen_sha256=19881da415f289896fa19f11c963cc4a1d72a729ba097525a1f683210e73fa93
2026-12-02 08:25:27 UTC  CROP  P06 P06_c02.jpg scan_box=2026,410,2126,477 size=700x469
2026-12-02 08:25:28 UTC  CROP  P09 P09_c02.jpg scan_box=719,702,1418,767 size=700x65
2026-12-02 08:25:28 UTC  CROP  P17 P17_c02.jpg scan_box=1492,1335,1720,1434 size=700x304
2026-12-02 08:25:29 UTC  CROP  P10 P10_c01.jpg scan_box=1132,753,1496,881 size=700x246
2026-12-02 08:25:29 UTC  CROP  P17 P17_c03.jpg scan_box=799,1386,1030,1474 size=700x267
2026-12-02 08:28:03 UTC  APPLY  places=16 changed=4 page_sha256=9b784e574b98795d0b014e71c02b0cab62b8c1a05fee91fbf0b0eb17b1233b7a answers_sha256=c9e5c6791f12e518f3a9d712619de8601bac166969abc0673eddc65cc72d0743 unknown_commands=0
2026-12-02 08:28:04 UTC  DONE  all conditions hold
2026-12-02 09:05:48 UTC  DONE  all conditions hold
```
