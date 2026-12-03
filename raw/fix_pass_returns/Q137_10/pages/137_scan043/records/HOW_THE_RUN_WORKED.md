# How the run worked: Q137_10_137_043

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q137_10_137_043

Page: cote 137, scan 43. Written by tools/done.py from out/progress.log, 2026-12-03 12:28:01 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 28 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 2 |
| open | 12 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 5 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 10 |
| low | 6 |
| medium | 7 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 17 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:21:00 UTC  PLACES  places=23 pictures=7 his=0 placed_by_map=22
2026-12-03 12:22:01 UTC  CROP  P01 P01_c01.jpg scan_box=206,48,750,118 size=700x90 on=page.jpg
2026-12-03 12:22:01 UTC  CROP  P02 P02_c01.jpg scan_box=350,99,635,181 size=700x201 on=page.jpg
2026-12-03 12:22:02 UTC  CROP  P02 P02_c02.jpg scan_box=966,62,1418,122 size=700x93
2026-12-03 12:22:02 UTC  CROP  P03 P03_c01.jpg scan_box=930,156,1397,255 size=700x148
2026-12-03 12:22:02 UTC  CROP  P04 P04_c01.jpg scan_box=358,177,909,255 size=700x99 on=page.jpg
2026-12-03 12:22:02 UTC  CROP  P05 P05_c01.jpg scan_box=504,301,991,395 size=700x135
2026-12-03 12:22:02 UTC  CROP  P06 P06_c01.jpg scan_box=506,361,1030,520 size=700x212
2026-12-03 12:22:02 UTC  CROP  P07 P07_c01.jpg scan_box=254,687,1123,769 size=700x66
2026-12-03 12:22:02 UTC  CROP  P08 P08_c01.jpg scan_box=523,834,806,982 size=700x366
2026-12-03 12:22:03 UTC  CROP  P09 P09_c01.jpg scan_box=406,1051,572,1118 size=700x283 on=G04
2026-12-03 12:22:03 UTC  CROP  P10 P10_c01.jpg scan_box=897,1172,1387,1234 size=700x89
2026-12-03 12:22:03 UTC  CROP  P11 P11_c01.jpg scan_box=511,1226,897,1295 size=700x125
2026-12-03 12:22:03 UTC  CROP  P12 P12_c01.jpg scan_box=1169,1223,1354,1277 size=700x204
2026-12-03 12:22:03 UTC  CROP  P13 P13_c01.jpg scan_box=569,1274,815,1316 size=700x120
2026-12-03 12:22:03 UTC  CROP  P15 P15_c01.jpg scan_box=1187,1262,1421,1321 size=700x176
2026-12-03 12:22:03 UTC  CROP  P16 P16_c01.jpg scan_box=764,1485,1289,1575 size=700x120
2026-12-03 12:22:04 UTC  CROP  P17 P17_c01.jpg scan_box=704,1449,1023,1547 size=700x215
2026-12-03 12:22:04 UTC  CROP  P17 P17_c02.jpg scan_box=630,1556,963,1713 size=700x330
2026-12-03 12:22:04 UTC  CROP  P18 P18_c01.jpg scan_box=348,1729,922,1856 size=700x155
2026-12-03 12:22:04 UTC  CROP  P19 P19_c01.jpg scan_box=343,1867,878,1948 size=700x106
2026-12-03 12:22:04 UTC  CROP  P20 P20_c01.jpg scan_box=454,2000,706,2053 size=700x147
2026-12-03 12:22:04 UTC  CROP  P21 P21_c01.jpg scan_box=753,1991,1083,2045 size=700x115
2026-12-03 12:22:05 UTC  CROP  P22 P22_c01.jpg scan_box=477,2043,1059,2121 size=700x94
2026-12-03 12:22:05 UTC  CROP  P22 P22_c02.jpg scan_box=443,2106,933,2193 size=700x124
2026-12-03 12:22:05 UTC  CROP  P23 P23_c01.jpg scan_box=44,350,281,698 size=477x700 on=page.jpg
2026-12-03 12:22:05 UTC  CROP  P25 P25_c01.jpg scan_box=66,1126,421,1674 size=453x700 on=page.jpg
2026-12-03 12:22:05 UTC  CROP  P25 P25_c02.jpg scan_box=59,1662,425,2117 size=563x700 on=page.jpg
2026-12-03 12:22:36 UTC  CROP  P16 P16_c02.jpg scan_box=300,1309,907,1439 size=700x150 on=G05
2026-12-03 12:24:02 UTC  READINGS  places=23 letters=46 seen_sha256=90dddca2b9adc942ef4176280589a1f069701fda4895f1aedb53e26b0658f5e2
2026-12-03 12:26:21 UTC  CROP  X01 X01_c01.jpg scan_box=181,1027,358,1241 size=579x700 on=page.jpg
2026-12-03 12:28:01 UTC  APPLY  places=23 changed=17 page_sha256=66f634d6bf89a7e641b032f2f4d81a268e9aeecb50803e7aaf38d129a3d973a1 answers_sha256=d9583cd4fb8a54c8ee832420a5be7e102a12cc59339002527808f3daa7f271f9 unknown_commands=0
2026-12-03 12:28:01 UTC  DONE  all conditions hold
```
