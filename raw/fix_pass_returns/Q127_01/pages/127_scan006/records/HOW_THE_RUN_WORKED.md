# How the run worked: Q127_01_127_006

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q127_01_127_006

Page: cote 127, scan 6. Written by tools/done.py from out/progress.log, 2026-12-02 09:07:49 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 34 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 38 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

34 places listed.

| by choice | places |
|---|---|
| a letter | 19 |
| mine | 2 |
| open | 13 |

| decided by | places |
|---|---|
| INK | 13 |
| PAGE | 2 |
| SKELETON | 4 |
| STROKE | 15 |

| confidence | places |
|---|---|
| high | 21 |
| low | 3 |
| medium | 10 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 26 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:54:58 UTC  PLACES  places=34 pictures=7 his=0 placed_by_map=36
2026-12-02 08:56:30 UTC  CROP  P01 P01_c01.jpg scan_box=375,152,744,316 size=700x311
2026-12-02 08:56:31 UTC  CROP  P01 P01_c02.jpg scan_box=1270,265,1657,362 size=700x175
2026-12-02 08:56:31 UTC  CROP  P01 P01_c03.jpg scan_box=1331,381,1658,522 size=700x302
2026-12-02 08:56:31 UTC  CROP  P01 P01_c04.jpg scan_box=514,685,833,824 size=700x305
2026-12-02 08:56:31 UTC  CROP  P02 P02_c01.jpg scan_box=243,1062,402,1148 size=700x379
2026-12-02 08:56:31 UTC  CROP  P03 P03_c01.jpg scan_box=557,1056,640,1130 size=700x624
2026-12-02 08:56:31 UTC  CROP  P04 P04_c01.jpg scan_box=333,1177,608,1244 size=700x171
2026-12-02 08:56:32 UTC  CROP  P05 P05_c01.jpg scan_box=495,1120,558,1185 size=678x700
2026-12-02 08:56:32 UTC  CROP  P07 P07_c01.jpg scan_box=1262,1061,1499,1132 size=700x210
2026-12-02 08:56:32 UTC  CROP  P08 P08_c01.jpg scan_box=845,1176,1142,1249 size=700x172
2026-12-02 08:56:32 UTC  CROP  P09 P09_c01.jpg scan_box=958,1134,1050,1201 size=700x510
2026-12-02 08:56:32 UTC  CROP  P11 P11_c01.jpg scan_box=393,1257,472,1331 size=700x656
2026-12-02 08:56:32 UTC  CROP  P12 P12_c01.jpg scan_box=636,1177,818,1277 size=700x385
2026-12-02 08:56:33 UTC  CROP  P13 P13_c01.jpg scan_box=536,1230,1022,1310 size=700x115
2026-12-02 08:56:33 UTC  CROP  P14 P14_c01.jpg scan_box=45,1351,443,1454 size=700x181
2026-12-02 08:56:33 UTC  CROP  P15 P15_c01.jpg scan_box=460,1285,848,1374 size=700x161
2026-12-02 08:56:33 UTC  CROP  P18 P18_c01.jpg scan_box=214,1548,448,1634 size=700x257
2026-12-02 08:56:33 UTC  CROP  P19 P19_c01.jpg scan_box=752,1516,1192,1588 size=700x115
2026-12-02 08:56:33 UTC  CROP  P20 P20_c01.jpg scan_box=1082,1435,1306,1562 size=700x397
2026-12-02 08:56:34 UTC  CROP  P21 P21_c01.jpg scan_box=1273,1480,1416,1570 size=700x441
2026-12-02 08:57:09 UTC  CROP  P22 P22_c01.jpg scan_box=1357,1467,1640,1564 size=700x240
2026-12-02 08:57:09 UTC  CROP  P23 P23_c01.jpg scan_box=522,1679,601,1758 size=700x700
2026-12-02 08:57:09 UTC  CROP  P25 P25_c01.jpg scan_box=1445,1606,1578,1685 size=700x416
2026-12-02 08:57:09 UTC  CROP  P26 P26_c01.jpg scan_box=731,1734,878,1807 size=700x348
2026-12-02 08:57:10 UTC  CROP  P27 P27_c01.jpg scan_box=1354,1710,1642,1788 size=700x190 on=G05
2026-12-02 08:57:10 UTC  CROP  P28 P28_c01.jpg scan_box=628,1788,764,1854 size=700x340 on=G05
2026-12-02 08:57:10 UTC  CROP  P29 P29_c01.jpg scan_box=743,1774,1080,1850 size=700x158 on=G05
2026-12-02 08:57:10 UTC  CROP  P30 P30_c01.jpg scan_box=1075,1756,1368,1821 size=700x155 on=G05
2026-12-02 08:57:10 UTC  CROP  P31 P31_c01.jpg scan_box=1194,1780,1366,1854 size=700x301 on=G05
2026-12-02 08:57:10 UTC  CROP  P33 P33_c01.jpg scan_box=376,1906,515,1994 size=700x443 on=G05
2026-12-02 08:57:11 UTC  CROP  P36 P36_c01.jpg scan_box=345,2020,866,2136 size=700x156
2026-12-02 08:57:11 UTC  CROP  P37 P37_c01.jpg scan_box=32,369,258,585 size=700x669 on=G01
2026-12-02 08:57:11 UTC  CROP  P38 P38_c01.jpg scan_box=31,1110,193,1226 size=700x501 on=G03
2026-12-02 08:57:11 UTC  CROP  P39 P39_c01.jpg scan_box=26,1182,272,1334 size=700x433 on=G03
2026-12-02 08:57:11 UTC  CROP  P40 P40_c01.jpg scan_box=10,1354,284,1659 size=629x700 on=G03
2026-12-02 08:57:12 UTC  CROP  P41 P41_c01.jpg scan_box=20,1862,486,2097 size=700x353 on=G05
2026-12-02 08:57:12 UTC  CROP  P42 P42_c01.jpg scan_box=684,1940,875,1995 size=700x202 on=G05
2026-12-02 08:58:17 UTC  CROP  P41 P41_c02.jpg scan_box=34,1965,382,2060 size=700x191 on=G05
2026-12-02 08:59:04 UTC  READINGS  places=34 letters=66 seen_sha256=5e33308465a05ce0ad5e9b4b30e66808936f8bba1a35c4fe2941c4b15a88dab6
2026-12-02 09:03:57 UTC  APPLY  places=34 changed=8 page_sha256=aa7ef4a9f20f43c19ffbf3fcd2e0a8901b3d9a950ce3e7b70a3d1dc89a549ed5 answers_sha256=f77672acb50ab2d4c20af21205e653405d2d357ca85c144861d666ba5681b049 unknown_commands=0
2026-12-02 09:03:57 UTC  DONE  all conditions hold
2026-12-02 09:06:19 UTC  APPLY  places=34 changed=8 page_sha256=aa7ef4a9f20f43c19ffbf3fcd2e0a8901b3d9a950ce3e7b70a3d1dc89a549ed5 answers_sha256=3938798b68012786ac53bf9af3765d6da01ecdd7f2c9dd2461b6ac2df2f3f41f unknown_commands=0
2026-12-02 09:06:19 UTC  DONE  all conditions hold
2026-12-02 09:07:49 UTC  DONE  all conditions hold
```
