# How the run worked: FIXB01_70_009

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXB01_70_009

Page: cote 70, scan 9. Written by tools/done.py from out/progress.log, 2026-12-01 11:36:39 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SKELETON | 4 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 10 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 11:16:01 UTC  PLACES  places=17 pictures=3 his=0 placed_by_map=0
2026-12-01 11:16:16 UTC  CROP  P01 P01_c01.jpg scan_box=517,47,722,173 size=700x430
2026-12-01 11:16:17 UTC  CROP  P02 P02_c01.jpg scan_box=879,73,1195,179 size=700x235
2026-12-01 11:16:19 UTC  CROP  P03 P03_c01.jpg scan_box=676,174,754,240 size=700x592
2026-12-01 11:16:31 UTC  CROP  P04 P04_c01.jpg scan_box=743,153,857,239 size=700x528
2026-12-01 11:16:33 UTC  CROP  P05 P05_c01.jpg scan_box=1150,183,1257,240 size=700x373
2026-12-01 11:16:37 UTC  CROP  P06 P06_c01.jpg scan_box=1516,155,1654,277 size=700x619
2026-12-01 11:16:37 UTC  CROP  P07 P07_c01.jpg scan_box=232,399,578,475 size=700x154
2026-12-01 11:16:38 UTC  CROP  P07 P07_c02.jpg scan_box=724,386,969,463 size=700x220
2026-12-01 11:16:38 UTC  CROP  P07 P07_c03.jpg scan_box=1197,387,1540,466 size=700x161
2026-12-01 11:16:39 UTC  CROP  P08 P08_c01.jpg scan_box=188,498,397,669 size=700x573
2026-12-01 11:16:40 UTC  CROP  P09 P09_c01.jpg scan_box=418,499,874,662 size=700x250
2026-12-01 11:18:34 UTC  CROP  P10 P10_c01.jpg scan_box=175,697,1636,1024 size=700x157 on=page.jpg
2026-12-01 11:18:35 UTC  CROP  P11 P11_c01.jpg scan_box=733,1017,860,1087 size=700x386
2026-12-01 11:18:36 UTC  CROP  P12 P12_c01.jpg scan_box=234,1129,812,1248 size=700x144
2026-12-01 11:18:36 UTC  CROP  P13 P13_c01.jpg scan_box=243,1285,1058,1386 size=700x87
2026-12-01 11:18:37 UTC  CROP  P14 P14_c01.jpg scan_box=240,1394,853,1510 size=700x132 on=G03
2026-12-01 11:18:47 UTC  CROP  P15 P15_c01.jpg scan_box=256,1557,358,1616 size=700x405 on=G03
2026-12-01 11:18:47 UTC  CROP  P16 P16_c01.jpg scan_box=893,1518,1249,1626 size=700x212 on=page.jpg
2026-12-01 11:18:48 UTC  CROP  P17 P17_c01.jpg scan_box=223,1633,1297,1949 size=700x206 on=page.jpg
2026-12-01 11:18:48 UTC  CROP  P10 P10_c02.jpg scan_box=570,864,1217,972 size=700x117 on=page.jpg
2026-12-01 11:18:49 UTC  CROP  P06 P06_c02.jpg scan_box=1268,155,1652,287 size=700x241 on=page.jpg
2026-12-01 11:19:05 UTC  CROP  P17 P17_c02.jpg scan_box=682,1713,1046,1801 size=700x169 on=page.jpg
2026-12-01 11:19:06 UTC  CROP  P17 P17_c03.jpg scan_box=295,1813,627,1921 size=700x228 on=page.jpg
2026-12-01 11:19:06 UTC  CROP  P09 P09_c02.jpg scan_box=892,499,1631,594 size=700x90
2026-12-01 11:19:07 UTC  CROP  P10 P10_c03.jpg scan_box=227,709,934,809 size=700x99 on=page.jpg
2026-12-01 11:19:32 UTC  READINGS  places=17 letters=29 seen_sha256=d136846d38438fc3a4fe8bf7ea2423de19e9837294f6101161f8cee8228c0eb2
2026-12-01 11:19:44 UTC  CROP  P10 P10_c04.jpg scan_box=1221,773,1648,897 size=700x203 on=page.jpg
2026-12-01 11:19:44 UTC  CROP  P17 P17_c04.jpg scan_box=498,1629,694,1741 size=700x400 on=page.jpg
2026-12-01 11:19:45 UTC  CROP  P06 P06_c03.jpg scan_box=211,266,343,391 size=700x663 on=page.jpg
2026-12-01 11:19:45 UTC  CROP  P10 P10_c05.jpg scan_box=271,788,710,901 size=700x180 on=page.jpg
2026-12-01 11:20:39 UTC  APPLY  places=17 changed=8 page_sha256=8476d703e2bd7cedcd1502f20c2b0b447cafc107a2fbbc1507e0c581cefc918e answers_sha256=3059b359d5b8e5ac07eb50993cec37e51c045d6db4836c46f88f561338061598 unknown_commands=0
2026-12-01 11:20:54 UTC  DONE  all conditions hold
2026-12-01 11:36:39 UTC  DONE  all conditions hold
```
