# How the run worked: FIXS11_34_078

Model and effort: GPT-6.2 Sol at reasoning effort max (ChatGPT Work), run FIXS11_34_078

Page: cote 34, scan 78. Written by tools/done.py from out/progress.log, 2026-12-01 10:26:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 38 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 12 |
| crops refused (the page's crops used up) | 0 |

## Places

38 places listed.

| by choice | places |
|---|---|
| a letter | 25 |
| mine | 9 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 12 |
| PLAIN | 4 |
| SKELETON | 7 |
| STROKE | 15 |

| confidence | places |
|---|---|
| high | 27 |
| low | 4 |
| medium | 7 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 10:20:45 UTC  PLACES  places=38 pictures=6 his=0 placed_by_map=0
2026-12-01 10:22:43 UTC  CROP  P01 P01_c01.jpg scan_box=897,15,997,68 size=700x371
2026-12-01 10:22:43 UTC  CROP  P02 P02_c01.jpg scan_box=670,67,758,159 size=670x700
2026-12-01 10:22:44 UTC  CROP  P05 P05_c01.jpg scan_box=937,130,1199,213 size=700x222
2026-12-01 10:22:44 UTC  CROP  P07 P07_c01.jpg scan_box=1312,225,1569,295 size=700x191
2026-12-01 10:22:45 UTC  CROP  P09 P09_c01.jpg scan_box=768,307,867,388 size=700x573
2026-12-01 10:22:45 UTC  CROP  P12 P12_c01.jpg scan_box=1128,414,1252,477 size=700x356
2026-12-01 10:22:45 UTC  CROP  P14 P14_c01.jpg scan_box=796,476,886,579 size=612x700
2026-12-01 10:22:46 UTC  CROP  P26 P26_c01.jpg scan_box=1020,1620,1250,1709 size=700x271
2026-12-01 10:22:46 UTC  CROP  P27 P27_c01.jpg scan_box=1250,1534,1593,1635 size=700x206
2026-12-01 10:22:46 UTC  CROP  P28 P28_c01.jpg scan_box=147,1709,714,1821 size=700x138
2026-12-01 10:22:46 UTC  CROP  P34 P34_c01.jpg scan_box=143,1972,474,2068 size=700x203
2026-12-01 10:22:47 UTC  CROP  P35 P35_c01.jpg scan_box=1107,1965,1202,2034 size=700x508
2026-12-01 10:22:47 UTC  CROP  P38 P38_c01.jpg scan_box=1390,1971,1584,2072 size=700x364
2026-12-01 10:22:58 UTC  CROP  P04 P04_c01.jpg scan_box=617,136,901,229 size=700x229
2026-12-01 10:22:58 UTC  CROP  P06 P06_c01.jpg scan_box=1096,196,1230,280 size=700x439
2026-12-01 10:22:58 UTC  CROP  P16 P16_c01.jpg scan_box=913,1030,1196,1130 size=700x247
2026-12-01 10:22:59 UTC  CROP  P17 P17_c01.jpg scan_box=691,1093,890,1216 size=700x433
2026-12-01 10:22:59 UTC  CROP  P23 P23_c01.jpg scan_box=582,1480,881,1573 size=700x218
2026-12-01 10:22:59 UTC  CROP  P25 P25_c01.jpg scan_box=1269,1448,1506,1592 size=700x425
2026-12-01 10:22:59 UTC  CROP  P28 P28_c02.jpg scan_box=384,1732,654,1805 size=700x189
2026-12-01 10:23:00 UTC  CROP  P31 P31_c01.jpg scan_box=1401,1854,1549,1907 size=700x251
2026-12-01 10:23:00 UTC  CROP  P33 P33_c01.jpg scan_box=712,1923,847,1977 size=700x280
2026-12-01 10:23:34 UTC  READINGS  places=38 letters=65 seen_sha256=92ff60556cdef60009012e4b40a68e551fb7dc0fc2ab97953c6d18985a5e46f6
2026-12-01 10:23:52 UTC  CROP  P01 P01_c02.jpg scan_box=392,26,922,82 size=700x74 on=G02
2026-12-01 10:23:53 UTC  CROP  P01 P01_c03.jpg scan_box=1364,24,1617,86 size=700x172
2026-12-01 10:23:53 UTC  CROP  P12 P12_c02.jpg scan_box=1214,404,1446,471 size=700x202
2026-12-01 10:23:53 UTC  CROP  P19 P19_c01.jpg scan_box=518,1225,778,1320 size=700x256
2026-12-01 10:23:53 UTC  CROP  P33 P33_c02.jpg scan_box=848,1901,995,1967 size=700x314
2026-12-01 10:23:54 UTC  CROP  P34 P34_c02.jpg scan_box=220,1969,456,2041 size=700x214
2026-12-01 10:23:54 UTC  CROP  P31 P31_c02.jpg scan_box=1482,1874,1595,1924 size=700x310
2026-12-01 10:24:28 UTC  CROP  P28 P28_c03.jpg scan_box=95,1487,673,1750 size=700x319 on=page.jpg
2026-12-01 10:24:28 UTC  CROP  P33 P33_c03.jpg scan_box=857,1898,1224,1971 size=700x139
2026-12-01 10:24:29 UTC  CROP  P04 P04_c02.jpg scan_box=576,168,824,225 size=700x161
2026-12-01 10:24:39 UTC  CROP  P28 P28_c04.jpg scan_box=87,1684,586,1814 size=700x182 on=page.jpg
2026-12-01 10:24:40 UTC  CROP  P15 P15_c01.jpg scan_box=1290,697,1545,756 size=700x162
2026-12-01 10:26:02 UTC  APPLY  places=38 changed=13 page_sha256=7bfc85563cef52df1dd62382c5dcbce1c5608d1131c74ed5b1cca91295579caf answers_sha256=372dc1a3af72fe300ac5b6f03318daf57f1761a47633a0cac94a494afaa4b80e unknown_commands=0
2026-12-01 10:26:02 UTC  DONE  all conditions hold
```
