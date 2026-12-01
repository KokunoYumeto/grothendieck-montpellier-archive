# How the run worked: FIXA67_83_099

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA67_83_099

Page: cote 83, scan 99. Written by tools/done.py from out/progress.log, 2026-12-01 15:29:54 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 30 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 31 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

30 places listed.

| by choice | places |
|---|---|
| a letter | 20 |
| mine | 2 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SKELETON | 9 |
| STROKE | 15 |

| confidence | places |
|---|---|
| high | 17 |
| low | 3 |
| medium | 10 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 10:57:45 UTC  PLACES  places=30 pictures=4 his=0 placed_by_map=0
2026-12-01 10:59:14 UTC  CROP  P02 P02_c01.jpg scan_box=820,125,940,192 size=700x391
2026-12-01 10:59:17 UTC  CROP  P03 P03_c01.jpg scan_box=1312,121,1619,202 size=700x185
2026-12-01 10:59:21 UTC  CROP  P04 P04_c01.jpg scan_box=663,511,1024,604 size=700x180
2026-12-01 10:59:25 UTC  CROP  P06 P06_c01.jpg scan_box=1285,609,1568,686 size=700x190
2026-12-01 10:59:29 UTC  CROP  P07 P07_c01.jpg scan_box=561,782,775,867 size=700x278
2026-12-01 10:59:31 UTC  CROP  P07 P07_c02.jpg scan_box=881,774,1108,866 size=700x284
2026-12-01 10:59:32 UTC  CROP  P07 P07_c03.jpg scan_box=1162,774,1394,863 size=700x269
2026-12-01 10:59:36 UTC  CROP  P11 P11_c01.jpg scan_box=747,1155,1025,1253 size=700x247
2026-12-01 10:59:39 UTC  CROP  P16 P16_c01.jpg scan_box=657,1799,1124,1909 size=700x165
2026-12-01 10:59:42 UTC  CROP  P16 P16_c02.jpg scan_box=1122,1802,1624,1910 size=700x151
2026-12-01 10:59:46 UTC  CROP  P18 P18_c01.jpg scan_box=505,1961,612,2056 size=700x621
2026-12-01 10:59:48 UTC  CROP  P20 P20_c01.jpg scan_box=982,1955,1105,2050 size=700x541
2026-12-01 10:59:51 UTC  CROP  P22 P22_c01.jpg scan_box=1207,1964,1346,2034 size=700x353
2026-12-01 10:59:54 UTC  CROP  P23 P23_c01.jpg scan_box=613,2049,891,2148 size=700x249
2026-12-01 10:59:58 UTC  CROP  P25 P25_c01.jpg scan_box=1168,2040,1619,2143 size=700x160
2026-12-01 11:00:00 UTC  CROP  P27 P27_c01.jpg scan_box=1164,2230,1310,2289 size=700x283
2026-12-01 11:00:02 UTC  CROP  P30 P30_c01.jpg scan_box=528,2274,803,2342 size=700x173
2026-12-01 11:00:10 UTC  CROP  P17 P17_c01.jpg scan_box=1271,1875,1491,1939 size=700x204
2026-12-01 11:00:10 UTC  CROP  P08 P08_c01.jpg scan_box=614,1154,1025,1247 size=700x158
2026-12-01 11:00:10 UTC  CROP  P11 P11_c02.jpg scan_box=519,1511,756,1599 size=700x260
2026-12-01 11:00:10 UTC  CROP  P06 P06_c02.jpg scan_box=327,744,367,808 size=438x700
2026-12-01 11:00:10 UTC  CROP  P28 P28_c01.jpg scan_box=1400,2193,1597,2288 size=700x338
2026-12-01 11:00:10 UTC  CROP  P01 P01_c01.jpg scan_box=270,121,393,214 size=700x529
2026-12-01 11:00:10 UTC  CROP  P06 P06_c03.jpg scan_box=405,702,1135,776 size=700x71
2026-12-01 11:00:52 UTC  CROP  P10 P10_c01.jpg scan_box=269,1422,914,1505 size=700x90
2026-12-01 11:00:53 UTC  CROP  P14 P14_c01.jpg scan_box=278,1622,672,1754 size=700x235 on=G04
2026-12-01 11:00:53 UTC  CROP  P23 P23_c02.jpg scan_box=531,2052,719,2135 size=700x309
2026-12-01 11:00:53 UTC  CROP  P05 P05_c01.jpg scan_box=323,631,821,707 size=700x107
2026-12-01 11:00:53 UTC  CROP  P16 P16_c03.jpg scan_box=1371,1808,1636,1902 size=700x248
2026-12-01 11:00:53 UTC  CROP  P28 P28_c02.jpg scan_box=1175,2235,1382,2296 size=700x206
2026-12-01 11:00:53 UTC  CROP  P17 P17_c02.jpg scan_box=1062,1886,1495,1951 size=700x105
2026-12-01 11:02:03 UTC  READINGS  places=30 letters=49 seen_sha256=6b70a6f0c83eb6174836d91283426ccd7e365dfc9a0e3d0f2b43e6c88bf17815
2026-12-01 11:04:20 UTC  APPLY  places=30 changed=8 page_sha256=dc2cafda03a75ee8386f1657e028087337acabc3eefae01dfd7e468a7617f970 answers_sha256=9a4e8313dc75c9ac4caa482262ea3b48885ce321503726074c73822aae2efc06 unknown_commands=0
2026-12-01 11:05:35 UTC  DONE  all conditions hold
2026-12-01 15:29:54 UTC  DONE  all conditions hold
```
