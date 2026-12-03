# How the run worked: Q156x6_12_156-6_090

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x6_12_156-6_090

Page: cote 156-6, scan 90. Written by tools/done.py from out/progress.log, 2026-12-03 09:21:32 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 33 place pictures, 7 `_his` pictures |
| step 2, cut with crop.py | 34 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

33 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 8 |
| open | 10 |

| decided by | places |
|---|---|
| HIS | 3 |
| INK | 7 |
| PAGE | 6 |
| SENSE | 3 |
| SKELETON | 3 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 18 |
| low | 4 |
| medium | 11 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 23 |

Changed without a close-up: none.

## The log

```
2026-12-03 09:15:36 UTC  PLACES  places=33 pictures=6 his=7 placed_by_map=34
2026-12-03 09:16:24 UTC  CROP  P01 P01_c01.jpg scan_box=241,50,743,152 size=700x142
2026-12-03 09:16:24 UTC  CROP  P02 P02_c01.jpg scan_box=289,191,401,255 size=700x400
2026-12-03 09:16:24 UTC  CROP  P03 P03_c01.jpg scan_box=278,281,373,364 size=700x612
2026-12-03 09:16:25 UTC  CROP  P04 P04_c01.jpg scan_box=1133,283,1243,390 size=700x681
2026-12-03 09:16:25 UTC  CROP  P05 P05_c01.jpg scan_box=352,399,523,490 size=700x373
2026-12-03 09:16:25 UTC  CROP  P06 P06_c01.jpg scan_box=264,483,871,653 size=700x196
2026-12-03 09:16:25 UTC  CROP  P07 P07_c01.jpg scan_box=982,516,1110,575 size=700x323
2026-12-03 09:16:25 UTC  CROP  P08 P08_c01.jpg scan_box=273,663,774,742 size=700x110
2026-12-03 09:16:25 UTC  CROP  P09 P09_c01.jpg scan_box=1149,548,1428,662 size=700x286
2026-12-03 09:16:25 UTC  CROP  P10 P10_c01.jpg scan_box=1316,626,1465,719 size=700x437
2026-12-03 09:16:26 UTC  CROP  P12 P12_c01.jpg scan_box=1075,902,1659,1051 size=700x179
2026-12-03 09:16:26 UTC  CROP  P13 P13_c01.jpg scan_box=265,1072,379,1153 size=700x497
2026-12-03 09:16:26 UTC  CROP  P14 P14_c01.jpg scan_box=274,1162,583,1271 size=700x247
2026-12-03 09:16:26 UTC  CROP  P15 P15_c01.jpg scan_box=216,1240,612,1359 size=700x210
2026-12-03 09:16:26 UTC  CROP  P16 P16_c01.jpg scan_box=689,1206,1066,1312 size=700x197
2026-12-03 09:16:26 UTC  CROP  P17 P17_c01.jpg scan_box=1084,1088,1667,1254 size=700x199
2026-12-03 09:16:27 UTC  CROP  P18 P18_c01.jpg scan_box=306,1369,474,1473 size=700x433
2026-12-03 09:16:27 UTC  CROP  P19 P19_c01.jpg scan_box=537,1344,785,1419 size=700x212
2026-12-03 09:17:11 UTC  CROP  P06 P06_c02.jpg scan_box=544,504,734,645 size=700x519 on=G02
2026-12-03 09:17:11 UTC  CROP  P20 P20_c01.jpg scan_box=307,1635,548,1757 size=700x354
2026-12-03 09:17:11 UTC  CROP  P21 P21_c01.jpg scan_box=699,1621,919,1723 size=700x325
2026-12-03 09:17:11 UTC  CROP  P22 P22_c01.jpg scan_box=508,1755,657,1870 size=700x540
2026-12-03 09:17:12 UTC  CROP  P23 P23_c01.jpg scan_box=715,1717,1086,1823 size=700x200
2026-12-03 09:17:12 UTC  CROP  P25 P25_c01.jpg scan_box=315,1970,620,2085 size=700x264
2026-12-03 09:17:12 UTC  CROP  P26 P26_c01.jpg scan_box=791,1952,968,2050 size=700x388
2026-12-03 09:17:12 UTC  CROP  P27 P27_c01.jpg scan_box=943,1956,1097,2041 size=700x386
2026-12-03 09:17:12 UTC  CROP  P28 P28_c01.jpg scan_box=1136,1941,1310,2023 size=700x330
2026-12-03 09:17:12 UTC  CROP  P29 P29_c01.jpg scan_box=1145,2007,1649,2135 size=700x178
2026-12-03 09:17:13 UTC  CROP  P30 P30_c01.jpg scan_box=613,2155,786,2247 size=700x372
2026-12-03 09:17:13 UTC  CROP  P31 P31_c01.jpg scan_box=831,2150,984,2251 size=700x462
2026-12-03 09:17:13 UTC  CROP  P32 P32_c01.jpg scan_box=966,2150,1088,2217 size=700x384
2026-12-03 09:17:13 UTC  CROP  P33 P33_c01.jpg scan_box=383,2231,558,2294 size=700x252
2026-12-03 09:17:13 UTC  CROP  P34 P34_c01.jpg scan_box=563,2235,749,2314 size=700x297
2026-12-03 09:17:13 UTC  CROP  P35 P35_c01.jpg scan_box=4,1661,288,2142 size=413x700 on=page.jpg
2026-12-03 09:18:14 UTC  READINGS  places=33 letters=65 seen_sha256=08a793646864c9cdbdbff911c6ba09a397b4adcb26e663390bc6fd37f08124c9
2026-12-03 09:19:34 UTC  CROP  P08 P08_c02.jpg scan_box=1487,496,1628,567 size=700x352
2026-12-03 09:19:34 UTC  CROP  P28 P28_c02.jpg scan_box=275,2049,363,2316 size=231x700
2026-12-03 09:19:35 UTC  CROP  P29 P29_c02.jpg scan_box=1292,2016,1640,2079 size=700x127
2026-12-03 09:21:32 UTC  APPLY  places=33 changed=10 page_sha256=1d9c7e7f33fcf5c2eba2b86a6108ca3e97b41ca2e12dae6c22a3ea67114701f2 answers_sha256=43e3a94320e6a3b5539a9f19e6ad4ec121e4a74b1e566c5bbb222afd01aa15d1 unknown_commands=0
2026-12-03 09:21:32 UTC  DONE  all conditions hold
```
