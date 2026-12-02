# How the run worked: Q118_05_118_022

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q118_05_118_022

Page: cote 118, scan 22. Written by tools/done.py from out/progress.log, 2026-12-02 12:57:27 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 5 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 10 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:35:37 UTC  PLACES  places=14 pictures=4 his=0 placed_by_map=22
2026-12-02 12:37:02 UTC  CROP  P01 P01_c01.jpg scan_box=499,181,771,394 size=700x548
2026-12-02 12:37:03 UTC  CROP  P02 P02_c01.jpg scan_box=1249,368,1336,458 size=677x700
2026-12-02 12:37:03 UTC  CROP  P03 P03_c01.jpg scan_box=633,488,904,585 size=700x251
2026-12-02 12:37:03 UTC  CROP  P04 P04_c01.jpg scan_box=968,439,1539,549 size=700x135
2026-12-02 12:37:03 UTC  CROP  P06 P06_c01.jpg scan_box=546,773,1022,1057 size=700x418
2026-12-02 12:37:03 UTC  CROP  P07 P07_c01.jpg scan_box=992,1057,1436,1164 size=700x169
2026-12-02 12:37:04 UTC  CROP  P09 P09_c01.jpg scan_box=1057,1245,1250,1363 size=700x428
2026-12-02 12:37:04 UTC  CROP  P10 P10_c01.jpg scan_box=233,1436,709,1555 size=700x175
2026-12-02 12:37:04 UTC  CROP  P13 P13_c01.jpg scan_box=227,1569,365,1660 size=700x462
2026-12-02 12:37:04 UTC  CROP  P14 P14_c01.jpg scan_box=788,1496,1088,1635 size=700x324
2026-12-02 12:37:04 UTC  CROP  P15 P15_c01.jpg scan_box=238,1730,709,1865 size=700x201
2026-12-02 12:37:05 UTC  CROP  P15 P15_c02.jpg scan_box=632,1730,1176,1840 size=700x142
2026-12-02 12:37:05 UTC  CROP  P16 P16_c01.jpg scan_box=1432,1675,1637,1813 size=700x471
2026-12-02 12:37:05 UTC  CROP  P17 P17_c01.jpg scan_box=260,1887,447,1993 size=700x397
2026-12-02 12:37:05 UTC  CROP  P18 P18_c01.jpg scan_box=506,1840,949,2060 size=700x348
2026-12-02 12:37:06 UTC  CROP  P20 P20_c01.jpg scan_box=404,2009,935,2125 size=700x153
2026-12-02 12:40:10 UTC  READINGS  places=14 letters=27 seen_sha256=115ca68af1c1337db418ebc0f9ccf37e193f400fd26581a5e62d6e1121044f10
2026-12-02 12:41:59 UTC  CROP  P21 P21_c01.jpg scan_box=1177,1983,1451,2118 size=700x345
2026-12-02 12:41:59 UTC  CROP  P15 P15_c03.jpg scan_box=238,1768,447,1862 size=700x315
2026-12-02 12:41:59 UTC  CROP  P15 P15_c04.jpg scan_box=480,1729,778,1842 size=700x265
2026-12-02 12:43:11 UTC  CROP  X01 X01_c01.jpg scan_box=1264,1981,1378,2112 size=609x700 on=G04
2026-12-02 12:44:37 UTC  APPLY  places=14 changed=11 page_sha256=fb13413d39cae52c18f68d0800c0fefc524409b97215d6ecfee8ffc24085ca2e answers_sha256=3697d96f3a1c04014c9fa2f7679404303b87c167a937bee8036f25f74ad4d681 unknown_commands=0
2026-12-02 12:44:37 UTC  DONE  all conditions hold
2026-12-02 12:57:27 UTC  DONE  all conditions hold
```
