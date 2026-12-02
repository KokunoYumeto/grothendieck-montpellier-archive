# How the run worked: Q91_07_91_045

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q91_07_91_045

Page: cote 91, scan 45. Written by tools/done.py from out/progress.log, 2026-12-02 09:58:01 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 4 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 4 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 5 |
| low | 7 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 16 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:15:09 UTC  PLACES  places=18 pictures=6 his=0 placed_by_map=23
2026-12-02 09:16:37 UTC  CROP  P01 P01_c01.jpg scan_box=271,61,452,152 size=700x352
2026-12-02 09:16:38 UTC  CROP  P02 P02_c01.jpg scan_box=922,158,1197,242 size=700x214
2026-12-02 09:16:38 UTC  CROP  P04 P04_c01.jpg scan_box=1169,263,1287,346 size=700x492
2026-12-02 09:16:38 UTC  CROP  P06 P06_c01.jpg scan_box=1300,608,1469,689 size=700x336
2026-12-02 09:16:38 UTC  CROP  P10 P10_c01.jpg scan_box=740,1005,809,1068 size=700x639
2026-12-02 09:16:38 UTC  CROP  P11 P11_c01.jpg scan_box=404,1053,764,1118 size=700x126 on=G03
2026-12-02 09:16:38 UTC  CROP  P12 P12_c01.jpg scan_box=1044,1084,1545,1154 size=700x98
2026-12-02 09:16:38 UTC  CROP  P13 P13_c01.jpg scan_box=1150,1217,1236,1310 size=647x700
2026-12-02 09:16:39 UTC  CROP  P16 P16_c01.jpg scan_box=1485,1371,1668,1471 size=700x383
2026-12-02 09:16:39 UTC  CROP  P17 P17_c01.jpg scan_box=501,1462,831,1544 size=700x174
2026-12-02 09:16:39 UTC  CROP  P20 P20_c01.jpg scan_box=996,1561,1375,1633 size=700x133
2026-12-02 09:16:39 UTC  CROP  P21 P21_c01.jpg scan_box=1286,1789,1455,1874 size=700x352
2026-12-02 09:16:39 UTC  CROP  P22 P22_c01.jpg scan_box=862,1910,972,1979 size=700x439
2026-12-02 09:16:39 UTC  CROP  P23 P23_c01.jpg scan_box=453,2093,1048,2145 size=700x61
2026-12-02 09:16:39 UTC  CROP  P24 P24_c01.jpg scan_box=34,1072,336,1168 size=700x223
2026-12-02 09:16:39 UTC  CROP  P25 P25_c01.jpg scan_box=7,1305,488,1759 size=700x661
2026-12-02 09:16:40 UTC  CROP  P26 P26_c01.jpg scan_box=15,1606,503,2076 size=700x674
2026-12-02 09:16:40 UTC  CROP  P27 P27_c01.jpg scan_box=15,2030,126,2153 size=632x700
2026-12-02 09:18:08 UTC  READINGS  places=18 letters=34 seen_sha256=c01573cb11195dd8921b780ce5c7f2c3ee8186711a8c3e5f887cfcbd048b467b
2026-12-02 09:19:34 UTC  CROP  P24 P24_c02.jpg scan_box=1217,930,1657,1049 size=700x189 on=G03
2026-12-02 09:19:34 UTC  CROP  P25 P25_c02.jpg scan_box=30,1083,309,1164 size=700x203
2026-12-02 09:20:48 UTC  CROP  X01 X01_c01.jpg scan_box=1166,927,1655,1069 size=700x203 on=page.jpg
2026-12-02 09:20:48 UTC  CROP  X02 X02_c01.jpg scan_box=492,1464,828,1546 size=700x171 on=G04
2026-12-02 09:22:11 UTC  APPLY  places=18 changed=16 page_sha256=0d94473f95440ec3ddf7124ab59f4b76b77a9fe606563b4414075815a5eeeda6 answers_sha256=eb69aec75c5c4efbd87c4ee52de98968ff67eb748d3973efdb86b7697ceb7948 unknown_commands=0
2026-12-02 09:22:11 UTC  DONE  all conditions hold
2026-12-02 09:58:01 UTC  DONE  all conditions hold
```
