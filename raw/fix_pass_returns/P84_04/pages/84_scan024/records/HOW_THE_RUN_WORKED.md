# How the run worked: P84_04_84_024

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P84_04_84_024

Page: cote 84, scan 24. Written by tools/done.py from out/progress.log, 2026-12-02 08:20:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 3 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 8 |
| low | 1 |
| medium | 7 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| changed, without a close-up | 1 |
| kept, on a close-up | 12 |

Changed without a close-up: P08 (none (G03 x0.86)).

## The log

```
2026-12-02 08:09:43 UTC  PLACES  places=16 pictures=5 his=0 placed_by_map=19
2026-12-02 08:10:55 UTC  CROP  P01 P01_c01.jpg scan_box=437,201,661,287 size=700x269
2026-12-02 08:10:55 UTC  CROP  P02 P02_c01.jpg scan_box=971,134,1157,233 size=700x373
2026-12-02 08:10:55 UTC  CROP  P04 P04_c01.jpg scan_box=561,287,741,389 size=700x397
2026-12-02 08:10:55 UTC  CROP  P05 P05_c01.jpg scan_box=1035,375,1267,461 size=700x259
2026-12-02 08:10:56 UTC  CROP  P06 P06_c01.jpg scan_box=661,477,993,592 size=700x242
2026-12-02 08:10:56 UTC  CROP  P07 P07_c01.jpg scan_box=1079,776,1287,847 size=700x239
2026-12-02 08:10:56 UTC  CROP  P09 P09_c01.jpg scan_box=307,1309,654,1423 size=700x230
2026-12-02 08:10:56 UTC  CROP  P10 P10_c01.jpg scan_box=833,1298,987,1369 size=700x323
2026-12-02 08:10:56 UTC  CROP  P12 P12_c01.jpg scan_box=184,1456,389,1535 size=700x270
2026-12-02 08:10:56 UTC  CROP  P13 P13_c01.jpg scan_box=1232,1406,1641,1559 size=700x262
2026-12-02 08:10:57 UTC  CROP  P14 P14_c01.jpg scan_box=746,1707,839,1780 size=700x549
2026-12-02 08:10:57 UTC  CROP  P15 P15_c01.jpg scan_box=752,1784,1000,1878 size=700x265
2026-12-02 08:10:57 UTC  CROP  P16 P16_c01.jpg scan_box=567,2015,1041,2134 size=700x176
2026-12-02 08:10:57 UTC  CROP  P17 P17_c01.jpg scan_box=1069,2033,1336,2122 size=700x233
2026-12-02 08:10:57 UTC  CROP  P18 P18_c01.jpg scan_box=1190,2090,1278,2144 size=700x430
2026-12-02 08:10:57 UTC  CROP  P19 P19_c01.jpg scan_box=1432,2184,1683,2289 size=700x293
2026-12-02 08:13:28 UTC  READINGS  places=16 letters=32 seen_sha256=39f2cb44852886d248c7fadefaeb9553694a5acf1d37f6c7bda03c3da4c2ba01
2026-12-02 08:14:36 UTC  CROP  P02 P02_c02.jpg scan_box=1013,192,1240,262 size=700x216
2026-12-02 08:14:36 UTC  CROP  P07 P07_c02.jpg scan_box=1292,688,1637,765 size=700x156
2026-12-02 08:18:15 UTC  APPLY  places=16 changed=5 page_sha256=c34af8d0cef7afc079cd58912de9b8ce12f17003d88cf1ca46c43898dad9a541 answers_sha256=788cdc293090f3d207dd331437b79032334e281b786df67556d972a5778685a9 unknown_commands=0
2026-12-02 08:18:15 UTC  DONE  all conditions hold
2026-12-02 08:20:08 UTC  DONE  all conditions hold
```
