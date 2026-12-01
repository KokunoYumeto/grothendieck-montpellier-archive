# How the run worked: FIXA11_43_084

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA11_43_084

Page: cote 43, scan 84. Written by tools/done.py from out/progress.log, 2026-12-01 11:06:01 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 40 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 8 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 10 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 10:47:26 UTC  PLACES  places=14 pictures=3 his=0 placed_by_map=0
2026-12-01 10:47:47 UTC  CROP  P01 P01_c01.jpg scan_box=57,68,583,568 size=700x665 on=page.jpg
2026-12-01 10:47:47 UTC  CROP  P01 P01_c02.jpg scan_box=361,19,921,568 size=700x686 on=page.jpg
2026-12-01 10:47:48 UTC  CROP  P01 P01_c03.jpg scan_box=788,49,1279,625 size=597x700 on=page.jpg
2026-12-01 10:47:48 UTC  CROP  P01 P01_c04.jpg scan_box=1027,266,1588,472 size=700x257 on=page.jpg
2026-12-01 10:47:49 UTC  CROP  P01 P01_c05.jpg scan_box=87,453,598,910 size=700x626 on=page.jpg
2026-12-01 10:47:49 UTC  CROP  P01 P01_c06.jpg scan_box=453,441,1062,876 size=700x500 on=page.jpg
2026-12-01 10:47:50 UTC  CROP  P01 P01_c07.jpg scan_box=776,544,1477,876 size=700x332 on=page.jpg
2026-12-01 10:47:50 UTC  CROP  P01 P01_c08.jpg scan_box=559,838,1199,1196 size=700x392 on=page.jpg
2026-12-01 10:50:16 UTC  CROP  P01 P01_c09.jpg scan_box=1218,506,1656,632 size=700x201 on=page.jpg
2026-12-01 10:50:17 UTC  CROP  P01 P01_c10.jpg scan_box=685,647,925,762 size=700x335 on=page.jpg
2026-12-01 10:50:18 UTC  CROP  P02 P02_c01.jpg scan_box=670,1032,853,1116 size=700x321 on=page.jpg
2026-12-01 10:50:18 UTC  CROP  P03 P03_c01.jpg scan_box=898,1001,1523,1124 size=700x138 on=page.jpg
2026-12-01 10:50:19 UTC  CROP  P04 P04_c01.jpg scan_box=559,1135,1024,1227 size=700x138 on=page.jpg
2026-12-01 10:50:19 UTC  CROP  P04 P04_c02.jpg scan_box=555,1222,1116,1383 size=700x201 on=page.jpg
2026-12-01 10:50:20 UTC  CROP  P05 P05_c01.jpg scan_box=1054,1352,1378,1444 size=700x199 on=page.jpg
2026-12-01 10:50:34 UTC  CROP  P06 P06_c01.jpg scan_box=494,1514,628,1638 size=700x648 on=G02
2026-12-01 10:50:34 UTC  CROP  P06 P06_c02.jpg scan_box=599,1518,1100,1630 size=700x156 on=G02
2026-12-01 10:50:35 UTC  CROP  P07 P07_c01.jpg scan_box=269,1757,598,1874 size=700x249 on=G02
2026-12-01 10:50:35 UTC  CROP  P08 P08_c01.jpg scan_box=630,1751,729,1832 size=700x573 on=G02
2026-12-01 10:50:36 UTC  CROP  P09 P09_c01.jpg scan_box=940,1758,1307,1841 size=700x158 on=G02
2026-12-01 10:50:36 UTC  CROP  P10 P10_c01.jpg scan_box=751,1837,1206,1898 size=700x94 on=G02
2026-12-01 10:50:37 UTC  CROP  P10 P10_c02.jpg scan_box=1227,1831,1598,1899 size=700x128 on=G02
2026-12-01 10:50:37 UTC  CROP  P11 P11_c01.jpg scan_box=441,1950,806,2043 size=700x178 on=G02
2026-12-01 10:50:47 UTC  CROP  P11 P11_c02.jpg scan_box=835,1944,1238,2041 size=700x168 on=G02
2026-12-01 10:50:47 UTC  CROP  P11 P11_c03.jpg scan_box=517,2002,660,2058 size=700x274 on=G03
2026-12-01 10:50:48 UTC  CROP  P12 P12_c01.jpg scan_box=1119,2052,1443,2109 size=700x123 on=G03
2026-12-01 10:50:49 UTC  CROP  P13 P13_c01.jpg scan_box=1187,1138,1626,1390 size=700x402 on=page.jpg
2026-12-01 10:50:49 UTC  CROP  P14 P14_c01.jpg scan_box=1105,1498,1628,1610 size=700x150 on=G02
2026-12-01 10:50:50 UTC  CROP  P01 P01_c11.jpg scan_box=715,556,933,701 size=700x466 on=page.jpg
2026-12-01 10:50:50 UTC  CROP  P04 P04_c03.jpg scan_box=734,1146,845,1249 size=700x650 on=page.jpg
2026-12-01 10:51:08 UTC  CROP  P01 P01_c12.jpg scan_box=53,441,244,583 size=700x520 on=page.jpg
2026-12-01 10:51:08 UTC  CROP  P01 P01_c13.jpg scan_box=270,578,464,709 size=700x473 on=page.jpg
2026-12-01 10:51:09 UTC  CROP  P01 P01_c14.jpg scan_box=437,559,678,705 size=700x424 on=page.jpg
2026-12-01 10:51:09 UTC  CROP  P01 P01_c15.jpg scan_box=894,514,1119,609 size=700x296 on=page.jpg
2026-12-01 10:51:10 UTC  CROP  P01 P01_c16.jpg scan_box=913,658,1378,758 size=700x151 on=page.jpg
2026-12-01 10:51:10 UTC  CROP  P14 P14_c02.jpg scan_box=1134,1485,1649,1615 size=700x177 on=page.jpg
2026-12-01 10:51:26 UTC  CROP  P01 P01_c17.jpg scan_box=1043,300,1553,442 size=700x195 on=page.jpg
2026-12-01 10:51:27 UTC  CROP  P01 P01_c18.jpg scan_box=30,213,739,590 size=700x372 on=page.jpg
2026-12-01 10:51:27 UTC  CROP  P03 P03_c02.jpg scan_box=898,1028,1058,1097 size=700x302 on=page.jpg
2026-12-01 10:51:28 UTC  CROP  P10 P10_c03.jpg scan_box=437,1885,876,1958 size=700x116 on=page.jpg
2026-12-01 10:52:24 UTC  READINGS  places=14 letters=20 seen_sha256=99af3c7dcfdc03a4abc215d73c0eeeede41841fb58c6fd410f109bdad783acb9
2026-12-01 10:53:24 UTC  CROP  P01 P01_c19.jpg scan_box=776,194,868,270 size=700x578 on=page.jpg
2026-12-01 10:53:24 UTC  CROP  P14 P14_c03.jpg scan_box=1312,1540,1612,1607 size=700x156 on=G02
2026-12-01 10:54:57 UTC  APPLY-STOPPED  rows P06 and P14 cover the same stretch of the page; decide them as one: give both the same reading of the whole stretch.
2026-12-01 10:55:11 UTC  APPLY-STOPPED  rows P06 and P14 cover the same stretch of the page; decide them as one: give both the same reading of the whole stretch.
2026-12-01 10:55:20 UTC  APPLY  places=14 changed=10 page_sha256=0f68a8d5503ccba6a60b9f10de9bb1f9a9c503f98031bf70cb9c3229d683697a answers_sha256=7b48d8f77275048cd1adfae54aacaab002d8c58b3345a51a3bbf0c9870271433 unknown_commands=0
2026-12-01 10:55:52 UTC  DONE  all conditions hold
2026-12-01 11:06:01 UTC  DONE  all conditions hold
```
