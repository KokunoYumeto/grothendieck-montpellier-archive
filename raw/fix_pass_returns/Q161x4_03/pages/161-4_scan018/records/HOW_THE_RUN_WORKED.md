# How the run worked: Q161x4_03_161-4_018

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x4_03_161-4_018

Page: cote 161-4, scan 18. Written by tools/done.py from out/progress.log, 2026-12-02 09:44:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 25 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 35 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

25 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 6 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 13 |
| low | 6 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 14 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:30:20 UTC  PLACES  places=25 pictures=9 his=0 placed_by_map=28
2026-12-02 09:31:50 UTC  CROP  P01 P01_c01.jpg scan_box=419,124,1017,221 size=700x114
2026-12-02 09:31:50 UTC  CROP  P02 P02_c01.jpg scan_box=219,325,492,399 size=700x190
2026-12-02 09:31:50 UTC  CROP  P04 P04_c01.jpg scan_box=583,414,922,505 size=700x188
2026-12-02 09:31:51 UTC  CROP  P04 P04_c02.jpg scan_box=919,397,1287,537 size=700x266
2026-12-02 09:31:51 UTC  CROP  P05 P05_c01.jpg scan_box=216,496,457,603 size=700x311
2026-12-02 09:31:51 UTC  CROP  P06 P06_c01.jpg scan_box=311,542,628,620 size=700x172
2026-12-02 09:31:51 UTC  CROP  P07 P07_c01.jpg scan_box=1046,680,1255,755 size=700x251
2026-12-02 09:31:51 UTC  CROP  P08 P08_c01.jpg scan_box=420,730,891,812 size=700x122
2026-12-02 09:31:51 UTC  CROP  P09 P09_c01.jpg scan_box=1277,800,1674,898 size=700x173
2026-12-02 09:31:51 UTC  CROP  P10 P10_c01.jpg scan_box=951,863,1332,945 size=700x151
2026-12-02 09:31:52 UTC  CROP  P11 P11_c01.jpg scan_box=627,1006,996,1101 size=700x180 on=G04
2026-12-02 09:31:52 UTC  CROP  P11 P11_c02.jpg scan_box=971,1003,1372,1197 size=700x339 on=G04
2026-12-02 09:31:52 UTC  CROP  P11 P11_c03.jpg scan_box=630,1188,1187,1388 size=700x251 on=G04
2026-12-02 09:31:52 UTC  CROP  P12 P12_c01.jpg scan_box=559,1493,973,1584 size=700x154
2026-12-02 09:31:52 UTC  CROP  P12 P12_c02.jpg scan_box=968,1491,1249,1609 size=700x294
2026-12-02 09:31:52 UTC  CROP  P12 P12_c03.jpg scan_box=827,1571,1418,1750 size=700x212
2026-12-02 09:31:53 UTC  CROP  P13 P13_c01.jpg scan_box=530,1771,1044,1885 size=700x155
2026-12-02 09:31:53 UTC  CROP  P15 P15_c01.jpg scan_box=613,1904,1227,1985 size=700x92
2026-12-02 09:31:53 UTC  CROP  P15 P15_c02.jpg scan_box=533,1977,837,2047 size=700x161
2026-12-02 09:31:53 UTC  CROP  P16 P16_c01.jpg scan_box=481,2075,687,2145 size=700x238
2026-12-02 09:31:53 UTC  CROP  P18 P18_c01.jpg scan_box=342,2163,497,2241 size=700x352
2026-12-02 09:31:53 UTC  CROP  P19 P19_c01.jpg scan_box=1019,2159,1307,2240 size=700x197
2026-12-02 09:31:53 UTC  CROP  P20 P20_c01.jpg scan_box=495,2241,640,2314 size=700x352
2026-12-02 09:31:54 UTC  CROP  P22 P22_c01.jpg scan_box=1247,2234,1365,2307 size=700x433
2026-12-02 09:31:54 UTC  CROP  P23 P23_c01.jpg scan_box=235,2312,584,2395 size=700x166
2026-12-02 09:31:54 UTC  CROP  P24 P24_c01.jpg scan_box=624,2338,750,2396 size=700x322
2026-12-02 09:31:54 UTC  CROP  P26 P26_c01.jpg scan_box=1212,2382,1487,2492 size=700x280
2026-12-02 09:31:54 UTC  CROP  P27 P27_c01.jpg scan_box=592,2458,870,2641 size=700x461
2026-12-02 09:31:54 UTC  CROP  P27 P27_c02.jpg scan_box=1307,2502,1663,2589 size=700x171
2026-12-02 09:31:55 UTC  CROP  P28 P28_c01.jpg scan_box=654,2629,1315,2711 size=700x87
2026-12-02 09:31:55 UTC  CROP  P29 P29_c01.jpg scan_box=1352,1152,1700,1400 size=700x499 on=G04
2026-12-02 09:31:55 UTC  CROP  P29 P29_c02.jpg scan_box=1368,1291,1692,1493 size=700x436 on=G05
2026-12-02 09:33:34 UTC  CROP  P04 P04_c03.jpg scan_box=1052,416,1125,515 size=516x700
2026-12-02 09:33:34 UTC  CROP  P01 P01_c02.jpg scan_box=740,119,840,218 size=700x693
2026-12-02 09:33:34 UTC  CROP  P13 P13_c02.jpg scan_box=859,1828,1010,1889 size=700x283
2026-12-02 09:34:39 UTC  READINGS  places=25 letters=50 seen_sha256=38fbf5244b808fbac83791d48cd0879e12049565d46c1d82354ea4584cb1a798
2026-12-02 09:39:12 UTC  APPLY  places=25 changed=10 page_sha256=0c85bf1cb210c606f516b717dddc9df104e4547e0b4996edf39ef255bd635c3c answers_sha256=79a67299c0c48b5bdc0d4de1794d4911eb2e2fb0f2fe50218e75bef7ca06544d unknown_commands=0
2026-12-02 09:39:12 UTC  DONE  all conditions hold
2026-12-02 09:44:13 UTC  DONE  all conditions hold
```
