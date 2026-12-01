# How the run worked: FIXA11_43_078

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA11_43_078

Page: cote 43, scan 78. Written by tools/done.py from out/progress.log, 2026-12-01 11:06:01 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 31 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 8 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 4 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 6 |
| low | 1 |
| medium | 9 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 10:39:28 UTC  PLACES  places=16 pictures=5 his=0 placed_by_map=0
2026-12-01 10:39:52 UTC  CROP  P02 P02_c01.jpg scan_box=942,76,1031,173 size=642x700
2026-12-01 10:39:52 UTC  CROP  P03 P03_c01.jpg scan_box=682,170,975,231 size=700x146
2026-12-01 10:39:53 UTC  CROP  P05 P05_c01.jpg scan_box=1331,299,1411,388 size=629x700
2026-12-01 10:39:53 UTC  CROP  P06 P06_c01.jpg scan_box=449,433,523,505 size=700x681 on=G02
2026-12-01 10:39:54 UTC  CROP  P06 P06_c02.jpg scan_box=833,403,1103,506 size=700x267 on=G02
2026-12-01 10:39:54 UTC  CROP  P06 P06_c03.jpg scan_box=1234,432,1335,507 size=700x520 on=G02
2026-12-01 10:39:55 UTC  CROP  P06 P06_c04.jpg scan_box=1480,428,1653,589 size=700x651 on=G02
2026-12-01 10:39:55 UTC  CROP  P06 P06_c05.jpg scan_box=1463,545,1677,687 size=700x464 on=page.jpg
2026-12-01 10:39:56 UTC  CROP  P07 P07_c01.jpg scan_box=335,652,898,722 size=700x87 on=G03
2026-12-01 10:40:13 UTC  CROP  P08 P08_c01.jpg scan_box=935,644,1046,731 size=700x549
2026-12-01 10:40:13 UTC  CROP  P08 P08_c02.jpg scan_box=1234,649,1332,746 size=700x693
2026-12-01 10:40:14 UTC  CROP  P10 P10_c01.jpg scan_box=664,870,967,1084 size=700x494 on=page.jpg
2026-12-01 10:40:14 UTC  CROP  P10 P10_c02.jpg scan_box=974,866,1269,993 size=700x301 on=page.jpg
2026-12-01 10:40:15 UTC  CROP  P10 P10_c03.jpg scan_box=294,1130,619,1275 size=700x312 on=page.jpg
2026-12-01 10:40:15 UTC  CROP  P11 P11_c01.jpg scan_box=758,1189,840,1269 size=700x683 on=G04
2026-12-01 10:40:16 UTC  CROP  P14 P14_c01.jpg scan_box=962,1267,1498,1382 size=700x150 on=page.jpg
2026-12-01 10:40:16 UTC  CROP  P14 P14_c02.jpg scan_box=978,1362,1620,1466 size=700x113 on=page.jpg
2026-12-01 10:40:17 UTC  CROP  P15 P15_c01.jpg scan_box=947,1500,1154,1607 size=700x362 on=page.jpg
2026-12-01 10:40:26 UTC  CROP  P16 P16_c01.jpg scan_box=171,1591,516,1771 size=700x365 on=page.jpg
2026-12-01 10:40:26 UTC  CROP  P16 P16_c02.jpg scan_box=225,1752,470,1943 size=700x546 on=page.jpg
2026-12-01 10:40:27 UTC  CROP  P16 P16_c03.jpg scan_box=229,1947,535,2138 size=700x437 on=page.jpg
2026-12-01 10:40:27 UTC  CROP  P16 P16_c04.jpg scan_box=542,1668,676,2058 size=241x700 on=page.jpg
2026-12-01 10:40:28 UTC  CROP  P16 P16_c05.jpg scan_box=668,1656,825,1871 size=511x700 on=page.jpg
2026-12-01 10:40:28 UTC  CROP  P16 P16_c06.jpg scan_box=691,1851,833,2138 size=346x700 on=page.jpg
2026-12-01 10:40:44 UTC  CROP  P06 P06_c06.jpg scan_box=332,423,627,527 size=700x247 on=page.jpg
2026-12-01 10:40:44 UTC  CROP  P06 P06_c07.jpg scan_box=626,419,852,531 size=700x347 on=page.jpg
2026-12-01 10:40:45 UTC  CROP  P07 P07_c02.jpg scan_box=424,633,948,760 size=700x170 on=page.jpg
2026-12-01 10:40:45 UTC  CROP  P13 P13_c01.jpg scan_box=1179,1192,1275,1263 size=700x518
2026-12-01 10:40:45 UTC  CROP  P16 P16_c07.jpg scan_box=221,1637,302,1718 size=700x700 on=page.jpg
2026-12-01 10:40:46 UTC  CROP  P16 P16_c08.jpg scan_box=271,1591,359,1680 size=692x700 on=page.jpg
2026-12-01 10:40:46 UTC  CROP  P16 P16_c09.jpg scan_box=733,2065,810,2134 size=700x627 on=page.jpg
2026-12-01 10:41:15 UTC  READINGS  places=16 letters=31 seen_sha256=4b086f7955eabd4c7ea2c8eb3cfb8f0924ffb636714f66c58fc23e60c1b29589
2026-12-01 10:41:40 UTC  CROP  P08 P08_c03.jpg scan_box=1015,668,1174,728 size=700x264
2026-12-01 10:41:40 UTC  CROP  P05 P05_c02.jpg scan_box=1314,278,1547,386 size=700x324 on=page.jpg
2026-12-01 10:41:41 UTC  CROP  P06 P06_c08.jpg scan_box=848,427,1188,523 size=700x198 on=page.jpg
2026-12-01 10:41:41 UTC  CROP  P06 P06_c09.jpg scan_box=1226,423,1647,538 size=700x191 on=page.jpg
2026-12-01 10:42:24 UTC  APPLY  places=16 changed=12 page_sha256=934ca76a14bf96bd831bb28c5cc9d4aa4cd419ae6a67ff07bc0db595eccbe88e answers_sha256=ba89783ffd6d2846e3317b7a72feb1c20551b4fbc9ed780d8d56278ba52acbc4 unknown_commands=0
2026-12-01 10:42:47 UTC  DONE  all conditions hold
2026-12-01 11:06:01 UTC  DONE  all conditions hold
```
