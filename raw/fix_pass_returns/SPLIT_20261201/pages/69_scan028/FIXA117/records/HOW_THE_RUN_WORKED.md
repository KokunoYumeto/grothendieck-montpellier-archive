# How the run worked: FIXA117_69_028

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA117_69_028

Page: cote 69, scan 28. Written by tools/done.py from out/progress.log, 2026-12-01 15:44:45 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 25 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 32 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

25 places listed.

| by choice | places |
|---|---|
| a letter | 16 |
| mine | 4 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| STROKE | 18 |

| confidence | places |
|---|---|
| high | 17 |
| low | 1 |
| medium | 7 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 15:14:33 UTC  PLACES  places=25 pictures=7 his=0 placed_by_map=24
2026-12-01 15:14:57 UTC  CROP  P01 P01_c01.jpg scan_box=602,187,730,261 size=700x405
2026-12-01 15:14:57 UTC  CROP  P02 P02_c01.jpg scan_box=468,258,574,316 size=700x383
2026-12-01 15:14:57 UTC  CROP  P03 P03_c01.jpg scan_box=1081,247,1229,313 size=700x312
2026-12-01 15:14:57 UTC  CROP  P04 P04_c01.jpg scan_box=998,308,1190,365 size=700x208
2026-12-01 15:14:57 UTC  CROP  P07 P07_c01.jpg scan_box=888,436,1428,554 size=700x153 on=page.jpg
2026-12-01 15:14:57 UTC  CROP  P09 P09_c01.jpg scan_box=428,646,1026,722 size=700x89
2026-12-01 15:14:57 UTC  CROP  P09 P09_c02.jpg scan_box=1007,647,1278,721 size=700x191
2026-12-01 15:14:57 UTC  CROP  P10 P10_c01.jpg scan_box=1149,713,1417,789 size=700x199
2026-12-01 15:14:57 UTC  CROP  P11 P11_c01.jpg scan_box=673,792,848,848 size=700x224
2026-12-01 15:14:57 UTC  CROP  P12 P12_c01.jpg scan_box=1061,782,1207,844 size=700x297
2026-12-01 15:14:57 UTC  CROP  P14 P14_c01.jpg scan_box=952,858,1203,919 size=700x170
2026-12-01 15:14:57 UTC  CROP  P15 P15_c01.jpg scan_box=649,920,817,995 size=700x312
2026-12-01 15:14:57 UTC  CROP  P16 P16_c01.jpg scan_box=954,921,1122,989 size=700x283
2026-12-01 15:14:57 UTC  CROP  P17 P17_c01.jpg scan_box=1197,917,1313,980 size=700x380
2026-12-01 15:14:57 UTC  CROP  P18 P18_c01.jpg scan_box=269,967,471,1043 size=700x263
2026-12-01 15:14:57 UTC  CROP  P21 P21_c01.jpg scan_box=426,1102,503,1184 size=657x700
2026-12-01 15:14:57 UTC  CROP  P22 P22_c01.jpg scan_box=269,1233,476,1381 size=700x500
2026-12-01 15:14:57 UTC  CROP  P23 P23_c01.jpg scan_box=591,1342,725,1462 size=700x627
2026-12-01 15:14:57 UTC  CROP  P24 P24_c01.jpg scan_box=733,1381,928,1439 size=700x208
2026-12-01 15:14:57 UTC  CROP  P25 P25_c01.jpg scan_box=1094,1376,1417,1443 size=700x145
2026-12-01 15:14:57 UTC  CROP  P26 P26_c01.jpg scan_box=847,1464,1102,1542 size=700x214
2026-12-01 15:14:58 UTC  CROP  P30 P30_c01.jpg scan_box=614,1854,923,1933 size=700x179
2026-12-01 15:14:58 UTC  CROP  P30 P30_c02.jpg scan_box=458,1929,796,1997 size=700x141
2026-12-01 15:14:58 UTC  CROP  P31 P31_c01.jpg scan_box=1088,1960,1380,2042 size=700x197
2026-12-01 15:14:58 UTC  CROP  P32 P32_c01.jpg scan_box=370,2038,709,2124 size=700x178
2026-12-01 15:14:58 UTC  CROP  P33 P33_c01.jpg scan_box=470,2027,827,2123 size=700x188 on=G06
2026-12-01 15:14:58 UTC  CROP  P35 P35_c01.jpg scan_box=49,1799,428,2129 size=700x609 on=G06
2026-12-01 15:18:41 UTC  CROP  P33 P33_c02.jpg scan_box=756,2110,1056,2185 size=700x175 on=G07
2026-12-01 15:18:41 UTC  CROP  P30 P30_c03.jpg scan_box=662,1737,1052,1819 size=700x147 on=G06
2026-12-01 15:18:41 UTC  CROP  P35 P35_c02.jpg scan_box=66,1744,441,2118 size=700x698 on=G06
2026-12-01 15:19:07 UTC  CROP  P35 P35_c03.jpg scan_box=41,1767,438,2188 size=660x700 on=G07
2026-12-01 15:19:07 UTC  CROP  P33 P33_c03.jpg scan_box=521,2097,791,2177 size=700x207 on=G07
2026-12-01 15:19:42 UTC  READINGS  places=25 letters=41 seen_sha256=bf2df85bf22474ff4f00c4067a8f2b2d9433e6763dddbaf5111edac31e5597e5
2026-12-01 15:20:04 UTC  CROP  P35 P35_c04.jpg scan_box=197,1804,306,1889 size=700x546 on=G07
2026-12-01 15:20:04 UTC  CROP  P31 P31_c02.jpg scan_box=761,2199,1173,2230 size=700x53 on=G07
2026-12-01 15:20:04 UTC  CROP  P31 P31_c03.jpg scan_box=875,1972,1184,2057 size=700x193 on=G07
2026-12-01 15:20:04 UTC  CROP  P22 P22_c02.jpg scan_box=249,1224,470,1347 size=700x390 on=G04
2026-12-01 15:20:17 UTC  CROP  P35 P35_c05.jpg scan_box=287,1811,351,1866 size=700x602 on=G07
2026-12-01 15:21:49 UTC  APPLY  places=25 changed=10 page_sha256=b352380bd62c3b77e13f1a716d9c37ce13e922853050fdc12ada6e813a0ce829 answers_sha256=fc341c017ebd270c49dc9cb6fa11bb0d14ccd035dd7c5e7595d42b5e0f0ba671 unknown_commands=0
2026-12-01 15:21:58 UTC  APPLY  places=25 changed=9 page_sha256=6eebdba43f8c5062db73d96969e89b53ddf91e7faa6645cf1f84356c7fe6d540 answers_sha256=8e236e8990db352eecc30bf406a839298c04ac1d90a2ae01ddc386f1a13d21b0 unknown_commands=0
2026-12-01 15:22:16 UTC  DONE  all conditions hold
2026-12-01 15:44:45 UTC  DONE  all conditions hold
```
