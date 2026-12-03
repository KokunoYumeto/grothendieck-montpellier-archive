# How the run worked: Q57_11_57_180

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_11_57_180

Page: cote 57, scan 180. Written by tools/done.py from out/progress.log, 2026-12-03 14:43:47 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 5 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| SENSE | 3 |
| SKELETON | 8 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 12 |
| low | 3 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 13 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:21:36 UTC  PLACES  places=21 pictures=5 his=0 placed_by_map=35
2026-12-03 14:22:37 UTC  CROP  P01 P01_c01.jpg scan_box=365,88,498,170 size=700x432
2026-12-03 14:22:37 UTC  CROP  P02 P02_c01.jpg scan_box=809,303,1248,386 size=700x132
2026-12-03 14:22:37 UTC  CROP  P05 P05_c01.jpg scan_box=1062,374,1205,440 size=700x323
2026-12-03 14:22:37 UTC  CROP  P07 P07_c01.jpg scan_box=684,579,839,676 size=700x438
2026-12-03 14:22:37 UTC  CROP  P08 P08_c01.jpg scan_box=1434,570,1505,642 size=690x700
2026-12-03 14:22:37 UTC  CROP  P11 P11_c01.jpg scan_box=785,762,889,818 size=700x377
2026-12-03 14:22:38 UTC  CROP  P12 P12_c01.jpg scan_box=1240,731,1636,813 size=700x145
2026-12-03 14:22:38 UTC  CROP  P13 P13_c01.jpg scan_box=968,821,1114,901 size=700x384
2026-12-03 14:22:38 UTC  CROP  P14 P14_c01.jpg scan_box=1175,818,1263,895 size=700x612
2026-12-03 14:22:38 UTC  CROP  P15 P15_c01.jpg scan_box=430,916,1205,1001 size=700x77
2026-12-03 14:22:38 UTC  CROP  P17 P17_c01.jpg scan_box=1163,1102,1293,1160 size=700x312
2026-12-03 14:22:38 UTC  CROP  P21 P21_c01.jpg scan_box=1211,1332,1306,1388 size=700x413
2026-12-03 14:22:39 UTC  CROP  P22 P22_c01.jpg scan_box=1454,1332,1600,1392 size=700x288
2026-12-03 14:22:39 UTC  CROP  P23 P23_c01.jpg scan_box=437,1452,583,1512 size=700x288
2026-12-03 14:22:39 UTC  CROP  P25 P25_c01.jpg scan_box=446,1516,867,1618 size=700x170
2026-12-03 14:22:39 UTC  CROP  P26 P26_c01.jpg scan_box=1101,1437,1328,1591 size=700x475
2026-12-03 14:22:39 UTC  CROP  P29 P29_c01.jpg scan_box=482,1739,729,1847 size=700x306
2026-12-03 14:22:39 UTC  CROP  P29 P29_c02.jpg scan_box=765,1735,980,1844 size=700x355
2026-12-03 14:22:39 UTC  CROP  P31 P31_c01.jpg scan_box=1407,1918,1626,2022 size=700x332
2026-12-03 14:22:40 UTC  CROP  P33 P33_c01.jpg scan_box=1309,2043,1436,2108 size=700x358
2026-12-03 14:22:40 UTC  CROP  P34 P34_c01.jpg scan_box=654,2126,849,2202 size=700x273
2026-12-03 14:24:03 UTC  CROP  P15 P15_c02.jpg scan_box=939,910,1219,993 size=700x208
2026-12-03 14:24:03 UTC  CROP  P14 P14_c02.jpg scan_box=1500,908,1721,987 size=700x250
2026-12-03 14:24:03 UTC  CROP  P12 P12_c02.jpg scan_box=422,830,596,893 size=700x253
2026-12-03 14:24:40 UTC  READINGS  places=21 letters=40 seen_sha256=04adcaa2d6a8da207d226154a31fd26997703a6564b265fec209f5548e2e9690
2026-12-03 14:26:22 UTC  CROP  X01 X01_c01.jpg scan_box=1434,1080,1624,1160 size=700x295 on=G03
2026-12-03 14:28:41 UTC  APPLY  places=21 changed=8 page_sha256=5e423270974c610b7704aa7f9331bf263d40db49181a7b09241972320a83a04e answers_sha256=c6ac6e34076e817448aa5d8937e5b15feb300bcf6ff247d5f71d1fa70a31fc21 unknown_commands=0
2026-12-03 14:28:41 UTC  DONE  all conditions hold
2026-12-03 14:43:47 UTC  DONE  all conditions hold
```
