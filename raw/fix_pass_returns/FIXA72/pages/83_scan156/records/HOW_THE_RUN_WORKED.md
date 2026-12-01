# How the run worked: FIXA72_83_156

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA72_83_156

Page: cote 83, scan 156. Written by tools/done.py from out/progress.log, 2026-12-01 11:08:23 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 36 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 15 |

| confidence | places |
|---|---|
| high | 13 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## The log

```
2026-12-01 10:59:11 UTC  PLACES  places=17 pictures=7 his=0 placed_by_map=0
2026-12-01 10:59:55 UTC  CROP  P01 P01_c01.jpg scan_box=1218,242,1448,347 size=700x320
2026-12-01 10:59:56 UTC  CROP  P02 P02_c01.jpg scan_box=1316,314,1430,376 size=700x381
2026-12-01 10:59:56 UTC  CROP  P03 P03_c01.jpg scan_box=396,360,621,489 size=700x401
2026-12-01 10:59:57 UTC  CROP  P04 P04_c01.jpg scan_box=907,378,1148,501 size=700x357
2026-12-01 10:59:57 UTC  CROP  P05 P05_c01.jpg scan_box=466,623,701,740 size=700x349 on=G02
2026-12-01 10:59:57 UTC  CROP  P05 P05_c02.jpg scan_box=889,631,1195,736 size=700x240 on=G02
2026-12-01 10:59:57 UTC  CROP  P07 P07_c01.jpg scan_box=1066,1087,1267,1167 size=700x279
2026-12-01 10:59:57 UTC  CROP  P08 P08_c01.jpg scan_box=559,1449,1042,1550 size=700x146
2026-12-01 10:59:58 UTC  CROP  P09 P09_c01.jpg scan_box=587,1583,1078,1668 size=700x121 on=G05
2026-12-01 10:59:58 UTC  CROP  P10 P10_c01.jpg scan_box=307,1709,538,1817 size=700x327 on=G05
2026-12-01 10:59:58 UTC  CROP  P11 P11_c01.jpg scan_box=531,1808,986,1887 size=700x122
2026-12-01 10:59:58 UTC  CROP  P11 P11_c02.jpg scan_box=1255,1768,1477,1847 size=700x249
2026-12-01 10:59:58 UTC  CROP  P12 P12_c01.jpg scan_box=405,1973,794,2075 size=700x184 on=G06
2026-12-01 10:59:58 UTC  CROP  P12 P12_c02.jpg scan_box=784,1949,1004,2052 size=700x328 on=G06
2026-12-01 10:59:58 UTC  CROP  P12 P12_c03.jpg scan_box=1203,1934,1573,2039 size=700x199 on=G06
2026-12-01 10:59:59 UTC  CROP  P12 P12_c04.jpg scan_box=810,2041,1086,2136 size=700x241 on=G06
2026-12-01 10:59:59 UTC  CROP  P13 P13_c01.jpg scan_box=1185,2158,1294,2221 size=700x405
2026-12-01 10:59:59 UTC  CROP  P14 P14_c01.jpg scan_box=1395,2138,1640,2211 size=700x209
2026-12-01 10:59:59 UTC  CROP  P15 P15_c01.jpg scan_box=719,2255,1114,2330 size=700x133
2026-12-01 11:00:00 UTC  CROP  P15 P15_c02.jpg scan_box=1079,2260,1395,2327 size=700x148
2026-12-01 11:01:02 UTC  CROP  P06 P06_c01.jpg scan_box=481,848,1064,992 size=700x173 on=page.jpg
2026-12-01 11:01:02 UTC  CROP  P06 P06_c02.jpg scan_box=1059,828,1629,964 size=700x167 on=page.jpg
2026-12-01 11:01:02 UTC  CROP  P06 P06_c03.jpg scan_box=1031,959,1510,1103 size=700x210 on=page.jpg
2026-12-01 11:01:02 UTC  CROP  P06 P06_c04.jpg scan_box=1473,955,1677,1103 size=700x508 on=page.jpg
2026-12-01 11:01:03 UTC  CROP  P12 P12_c05.jpg scan_box=835,2052,949,2101 size=700x301 on=G06
2026-12-01 11:01:03 UTC  CROP  P12 P12_c06.jpg scan_box=818,1994,933,2047 size=700x323 on=G06
2026-12-01 11:01:03 UTC  CROP  P16 P16_c01.jpg scan_box=11,1680,542,2139 size=700x605 on=page.jpg
2026-12-01 11:01:03 UTC  CROP  P17 P17_c01.jpg scan_box=7,2011,570,2346 size=700x417 on=page.jpg
2026-12-01 11:01:03 UTC  CROP  P10 P10_c02.jpg scan_box=454,1748,558,1824 size=700x512 on=page.jpg
2026-12-01 11:01:04 UTC  CROP  P15 P15_c03.jpg scan_box=549,2276,786,2328 size=700x154 on=G06
2026-12-01 11:02:54 UTC  CROP  P06 P06_c05.jpg scan_box=1163,840,1311,952 size=700x530 on=page.jpg
2026-12-01 11:02:54 UTC  CROP  P06 P06_c06.jpg scan_box=1314,963,1398,1083 size=490x700 on=page.jpg
2026-12-01 11:02:54 UTC  CROP  P14 P14_c02.jpg scan_box=1552,2137,1668,2204 size=700x404
2026-12-01 11:02:55 UTC  CROP  P10 P10_c03.jpg scan_box=310,1708,562,1836 size=700x356 on=page.jpg
2026-12-01 11:02:55 UTC  CROP  P12 P12_c07.jpg scan_box=1373,1950,1658,2021 size=700x174 on=G06
2026-12-01 11:02:55 UTC  CROP  P12 P12_c08.jpg scan_box=892,2044,1042,2114 size=700x327 on=G06
2026-12-01 11:05:42 UTC  READINGS  places=17 letters=25 seen_sha256=4e8fd48782100c94ae006a0817cfce1d0346c81dbc8e9b693f685411922dce69
2026-12-01 11:06:53 UTC  CROP  P02 P02_c02.jpg scan_box=1266,231,1625,410 size=700x349 on=page.jpg
2026-12-01 11:06:53 UTC  CROP  P03 P03_c02.jpg scan_box=390,350,741,502 size=700x303 on=page.jpg
2026-12-01 11:06:53 UTC  CROP  P06 P06_c07.jpg scan_box=1481,987,1649,1079 size=700x383 on=page.jpg
2026-12-01 11:06:53 UTC  CROP  P12 P12_c09.jpg scan_box=848,1939,1139,2071 size=700x318 on=page.jpg
2026-12-01 11:06:53 UTC  CROP  P17 P17_c02.jpg scan_box=294,1927,641,2199 size=700x549 on=page.jpg
2026-12-01 11:08:17 UTC  APPLY  places=17 changed=5 page_sha256=b1dc1d767916e4046ca403f918c69a1d12433248a5279545a176f48ef95885d0 answers_sha256=7fd667e83c2fc9a14172c82fe339a4accd8649be7e937d6dda6435384d3594b4 unknown_commands=0
2026-12-01 11:08:23 UTC  DONE  all conditions hold
```
