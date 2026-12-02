# How the run worked: Q161x3_03_161-3_016

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x3_03_161-3_016

Page: cote 161-3, scan 16. Written by tools/done.py from out/progress.log, 2026-12-02 09:49:51 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 24 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

24 places listed.

| by choice | places |
|---|---|
| a letter | 16 |
| mine | 6 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SKELETON | 7 |
| STROKE | 14 |

| confidence | places |
|---|---|
| high | 22 |
| medium | 2 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 16 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:11:06 UTC  PLACES  places=24 pictures=5 his=0 placed_by_map=32
2026-12-02 09:13:04 UTC  CROP  P01 P01_c01.jpg scan_box=852,57,910,120 size=644x700
2026-12-02 09:13:04 UTC  CROP  P04 P04_c01.jpg scan_box=863,209,991,286 size=700x421
2026-12-02 09:13:05 UTC  CROP  P05 P05_c01.jpg scan_box=442,278,642,350 size=700x252
2026-12-02 09:13:05 UTC  CROP  P06 P06_c01.jpg scan_box=715,379,789,449 size=700x662
2026-12-02 09:13:05 UTC  CROP  P07 P07_c01.jpg scan_box=568,451,867,525 size=700x173
2026-12-02 09:13:05 UTC  CROP  P08 P08_c01.jpg scan_box=822,423,1133,524 size=700x227
2026-12-02 09:13:05 UTC  CROP  P11 P11_c01.jpg scan_box=737,677,858,733 size=700x324 on=G03
2026-12-02 09:13:05 UTC  CROP  P14 P14_c01.jpg scan_box=268,774,381,835 size=700x378
2026-12-02 09:13:05 UTC  CROP  P15 P15_c01.jpg scan_box=1151,726,1405,814 size=700x243
2026-12-02 09:13:06 UTC  CROP  P16 P16_c01.jpg scan_box=734,822,843,914 size=700x591
2026-12-02 09:13:06 UTC  CROP  P17 P17_c01.jpg scan_box=272,913,390,989 size=700x451
2026-12-02 09:13:06 UTC  CROP  P19 P19_c01.jpg scan_box=792,914,907,964 size=700x304
2026-12-02 09:13:06 UTC  CROP  P20 P20_c01.jpg scan_box=894,901,1013,961 size=700x353
2026-12-02 09:13:06 UTC  CROP  P21 P21_c01.jpg scan_box=1293,857,1485,950 size=700x339
2026-12-02 09:13:07 UTC  CROP  P23 P23_c01.jpg scan_box=378,1090,609,1230 size=700x424
2026-12-02 09:13:07 UTC  CROP  P23 P23_c02.jpg scan_box=630,1068,975,1237 size=700x343
2026-12-02 09:13:07 UTC  CROP  P25 P25_c01.jpg scan_box=1054,1278,1471,1363 size=700x143
2026-12-02 09:13:07 UTC  CROP  P26 P26_c01.jpg scan_box=280,1408,680,1539 size=700x229
2026-12-02 09:13:07 UTC  CROP  P28 P28_c01.jpg scan_box=1354,1370,1472,1415 size=700x267
2026-12-02 09:13:07 UTC  CROP  P29 P29_c01.jpg scan_box=282,1520,626,1601 size=700x165
2026-12-02 09:13:08 UTC  CROP  P30 P30_c01.jpg scan_box=931,1441,1084,1530 size=700x407
2026-12-02 09:13:08 UTC  CROP  P32 P32_c01.jpg scan_box=514,1579,716,1664 size=700x295
2026-12-02 09:14:35 UTC  READINGS  places=24 letters=45 seen_sha256=12e67a30748ae9d9892b844d1c4c1844834f1061eed92652b267cf6e979dec84
2026-12-02 09:15:44 UTC  CROP  P23 P23_c03.jpg scan_box=288,1101,399,1190 size=700x561
2026-12-02 09:15:44 UTC  CROP  P31 P31_c01.jpg scan_box=1082,1474,1206,1519 size=700x254
2026-12-02 09:15:44 UTC  CROP  P06 P06_c02.jpg scan_box=788,376,969,431 size=700x213
2026-12-02 09:15:44 UTC  CROP  P16 P16_c02.jpg scan_box=853,809,1021,893 size=700x350
2026-12-02 09:17:13 UTC  APPLY  places=24 changed=6 page_sha256=19a1ea4c6d845acccda48ea46237f45bd010a1f1513534ee49f3d4cd5c5fc5c3 answers_sha256=6a8321ff234b3fc27b0dbc6e7b43b78ef0b7b82d9d69b7e6c08a354269347e93 unknown_commands=0
2026-12-02 09:17:14 UTC  DONE  all conditions hold
2026-12-02 09:44:49 UTC  DONE  all conditions hold
2026-12-02 09:49:51 UTC  DONE  all conditions hold
```
