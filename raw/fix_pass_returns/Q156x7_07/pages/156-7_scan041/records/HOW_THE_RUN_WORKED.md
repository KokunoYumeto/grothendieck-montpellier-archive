# How the run worked: Q156x7_07_156-7_041

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x7_07_156-7_041

Page: cote 156-7, scan 41. Written by tools/done.py from out/progress.log, 2026-12-03 11:58:47 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 24 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 29 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

24 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 7 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 14 |

| confidence | places |
|---|---|
| high | 15 |
| low | 1 |
| medium | 8 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 15 |

Changed without a close-up: none.

## The log

```
2026-12-03 11:52:47 UTC  PLACES  places=24 pictures=9 his=0 placed_by_map=20
2026-12-03 11:54:07 UTC  CROP  P01 P01_c01.jpg scan_box=258,126,489,211 size=700x258
2026-12-03 11:54:07 UTC  CROP  P02 P02_c01.jpg scan_box=1415,145,1644,210 size=700x199
2026-12-03 11:54:07 UTC  CROP  P03 P03_c01.jpg scan_box=448,427,674,495 size=700x211
2026-12-03 11:54:07 UTC  CROP  P03 P03_c02.jpg scan_box=443,493,691,563 size=700x198
2026-12-03 11:54:07 UTC  CROP  P03 P03_c03.jpg scan_box=892,478,1003,580 size=700x643
2026-12-03 11:54:08 UTC  CROP  P04 P04_c01.jpg scan_box=499,584,560,655 size=601x700
2026-12-03 11:54:08 UTC  CROP  P07 P07_c01.jpg scan_box=491,687,592,774 size=700x603
2026-12-03 11:54:08 UTC  CROP  P08 P08_c01.jpg scan_box=1033,685,1121,803 size=522x700
2026-12-03 11:54:08 UTC  CROP  P09 P09_c01.jpg scan_box=1473,679,1635,750 size=700x307
2026-12-03 11:54:08 UTC  CROP  P10 P10_c01.jpg scan_box=574,924,941,995 size=700x135
2026-12-03 11:54:08 UTC  CROP  P10 P10_c02.jpg scan_box=880,984,1040,1062 size=700x341
2026-12-03 11:54:08 UTC  CROP  P11 P11_c01.jpg scan_box=1030,1365,1262,1450 size=700x256
2026-12-03 11:54:09 UTC  CROP  P11 P11_c02.jpg scan_box=1270,1370,1510,1449 size=700x230
2026-12-03 11:54:09 UTC  CROP  P11 P11_c03.jpg scan_box=788,1227,1033,1303 size=700x217
2026-12-03 11:54:09 UTC  CROP  P12 P12_c01.jpg scan_box=281,1663,379,1744 size=700x579
2026-12-03 11:54:09 UTC  CROP  P13 P13_c01.jpg scan_box=359,1795,649,1870 size=700x181
2026-12-03 11:54:09 UTC  CROP  P14 P14_c01.jpg scan_box=673,1877,788,1983 size=700x645
2026-12-03 11:54:09 UTC  CROP  P14 P14_c02.jpg scan_box=1133,1862,1503,2001 size=700x263
2026-12-03 11:54:10 UTC  CROP  P15 P15_c01.jpg scan_box=301,2013,454,2109 size=700x439
2026-12-03 11:54:10 UTC  CROP  P17 P17_c01.jpg scan_box=742,2057,917,2125 size=700x272
2026-12-03 11:54:10 UTC  CROP  P18 P18_c01.jpg scan_box=503,2124,684,2210 size=700x333
2026-12-03 11:54:10 UTC  CROP  P19 P19_c01.jpg scan_box=691,2113,998,2279 size=700x379
2026-12-03 11:54:10 UTC  CROP  P20 P20_c01.jpg scan_box=1178,2053,1635,2208 size=700x237
2026-12-03 11:54:10 UTC  CROP  P20 P20_c02.jpg scan_box=307,2251,567,2334 size=700x223
2026-12-03 11:54:10 UTC  CROP  P21 P21_c01.jpg scan_box=19,107,272,360 size=700x700 on=page.jpg
2026-12-03 11:54:11 UTC  CROP  P22 P22_c01.jpg scan_box=23,1106,288,1378 size=682x700 on=page.jpg
2026-12-03 11:54:11 UTC  CROP  P23 P23_c01.jpg scan_box=35,128,217,346 size=584x700 on=G02
2026-12-03 11:54:11 UTC  CROP  P25 P25_c01.jpg scan_box=44,729,255,943 size=690x700 on=M01
2026-12-03 11:54:11 UTC  CROP  P26 P26_c01.jpg scan_box=34,2067,265,2264 size=700x597
2026-12-03 11:55:29 UTC  READINGS  places=24 letters=47 seen_sha256=36f2123261a916d15fff95c17388325ef3f5cb20a4673e36c365513fe6e3bb73
2026-12-03 11:55:48 UTC  CROP  P27 P27_c01.jpg scan_box=34,2051,285,2276 size=700x627
2026-12-03 11:55:48 UTC  CROP  P28 P28_c01.jpg scan_box=63,2137,308,2345 size=700x594 on=page.jpg
2026-12-03 11:58:47 UTC  APPLY  places=24 changed=9 page_sha256=34b61e53c5f6ea58a1474944a3c7b491c21f7c3d7cd7bcf0825b6d952b84bf42 answers_sha256=5e7cc66f557160680fe92de543d2e779dc8878385b9bb9756d3e76001f433b95 unknown_commands=0
2026-12-03 11:58:47 UTC  DONE  all conditions hold
```
