# How the run worked: QA08A_34_043

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run QA08A_34_043

Page: cote 34, scan 43. Written by tools/done.py from out/progress.log, 2026-12-01 13:02:58 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 35 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 32 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

35 places listed.

| by choice | places |
|---|---|
| a letter | 23 |
| mine | 8 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 20 |

| confidence | places |
|---|---|
| high | 21 |
| low | 2 |
| medium | 12 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 12:16:58 UTC  PLACES  places=35 pictures=6 his=0 placed_by_map=0
2026-12-01 12:17:31 UTC  CROP  P01 P01_c01.jpg scan_box=831,73,1006,139 size=700x264
2026-12-01 12:17:32 UTC  CROP  P02 P02_c01.jpg scan_box=1083,79,1199,138 size=700x356
2026-12-01 12:17:33 UTC  CROP  P03 P03_c01.jpg scan_box=1504,83,1660,158 size=700x337
2026-12-01 12:17:33 UTC  CROP  P05 P05_c01.jpg scan_box=1173,217,1244,284 size=700x661
2026-12-01 12:17:34 UTC  CROP  P06 P06_c01.jpg scan_box=531,351,780,432 size=700x228
2026-12-01 12:17:34 UTC  CROP  P06 P06_c02.jpg scan_box=867,351,1177,424 size=700x165
2026-12-01 12:17:35 UTC  CROP  P06 P06_c03.jpg scan_box=1376,348,1561,423 size=700x284
2026-12-01 12:17:35 UTC  CROP  P07 P07_c01.jpg scan_box=606,536,1067,603 size=700x102
2026-12-01 12:17:47 UTC  CROP  P08 P08_c01.jpg scan_box=1076,604,1290,678 size=700x242
2026-12-01 12:17:47 UTC  CROP  P09 P09_c01.jpg scan_box=655,687,879,749 size=700x194
2026-12-01 12:17:48 UTC  CROP  P11 P11_c01.jpg scan_box=358,840,609,906 size=700x184 on=G04
2026-12-01 12:17:48 UTC  CROP  P12 P12_c01.jpg scan_box=458,933,730,996 size=700x162
2026-12-01 12:17:49 UTC  CROP  P12 P12_c02.jpg scan_box=727,924,985,993 size=700x187
2026-12-01 12:17:49 UTC  CROP  P12 P12_c03.jpg scan_box=1015,917,1365,975 size=700x116
2026-12-01 12:17:50 UTC  CROP  P13 P13_c01.jpg scan_box=787,1080,1048,1166 size=700x231
2026-12-01 12:17:50 UTC  CROP  P14 P14_c01.jpg scan_box=409,1176,486,1257 size=665x700
2026-12-01 12:17:51 UTC  CROP  P15 P15_c01.jpg scan_box=246,1286,350,1349 size=700x424
2026-12-01 12:18:01 UTC  CROP  P17 P17_c01.jpg scan_box=523,1257,627,1337 size=700x538
2026-12-01 12:18:02 UTC  CROP  P18 P18_c01.jpg scan_box=1227,1234,1333,1317 size=700x548
2026-12-01 12:18:02 UTC  CROP  P19 P19_c01.jpg scan_box=1419,1223,1530,1310 size=700x549
2026-12-01 12:18:03 UTC  CROP  P21 P21_c01.jpg scan_box=1073,1327,1187,1402 size=700x461
2026-12-01 12:18:04 UTC  CROP  P22 P22_c01.jpg scan_box=513,1441,624,1521 size=700x505
2026-12-01 12:18:04 UTC  CROP  P24 P24_c01.jpg scan_box=580,1624,994,1736 size=700x189
2026-12-01 12:18:05 UTC  CROP  P24 P24_c02.jpg scan_box=989,1614,1376,1728 size=700x206
2026-12-01 12:18:05 UTC  CROP  P25 P25_c01.jpg scan_box=689,1727,1329,1809 size=700x90
2026-12-01 12:18:14 UTC  CROP  P26 P26_c01.jpg scan_box=245,1740,631,1833 size=700x169
2026-12-01 12:18:14 UTC  CROP  P27 P27_c01.jpg scan_box=658,1788,1276,1863 size=700x85
2026-12-01 12:18:15 UTC  CROP  P29 P29_c01.jpg scan_box=1360,1828,1465,1903 size=700x500
2026-12-01 12:18:15 UTC  CROP  P32 P32_c01.jpg scan_box=1016,1955,1282,2031 size=700x200
2026-12-01 12:18:16 UTC  CROP  P33 P33_c01.jpg scan_box=739,2025,881,2093 size=700x335
2026-12-01 12:18:16 UTC  CROP  P34 P34_c01.jpg scan_box=887,2001,1550,2101 size=700x106
2026-12-01 12:18:17 UTC  CROP  P35 P35_c01.jpg scan_box=53,1897,330,2111 size=700x541 on=G06
2026-12-01 12:18:56 UTC  READINGS  places=35 letters=55 seen_sha256=3cee2c792549329b36e4869dc36d4902bc4c6b4d87475c34da69effdf1b456f4
2026-12-01 12:19:12 UTC  CROP  P27 P27_c02.jpg scan_box=928,1795,1101,1865 size=700x283
2026-12-01 12:19:13 UTC  CROP  P34 P34_c02.jpg scan_box=1384,2021,1538,2081 size=700x273
2026-12-01 12:19:13 UTC  CROP  P26 P26_c02.jpg scan_box=412,1781,643,1846 size=700x197
2026-12-01 12:19:14 UTC  CROP  P23 P23_c01.jpg scan_box=1007,1424,1339,1508 size=700x177
2026-12-01 12:19:14 UTC  CROP  P28 P28_c01.jpg scan_box=960,1844,1248,1909 size=700x158
2026-12-01 12:20:12 UTC  APPLY  places=35 changed=13 page_sha256=d0c7d3c2fc6852968be2f9608a80280543081ef64fbf27df23d207962a2a17da answers_sha256=a66b70a478452ba80121ef42385bf633f602a78e9ec7fd9282cf2c085baa7004 unknown_commands=0
2026-12-01 12:20:33 UTC  DONE  all conditions hold
2026-12-01 13:02:58 UTC  DONE  all conditions hold
```
