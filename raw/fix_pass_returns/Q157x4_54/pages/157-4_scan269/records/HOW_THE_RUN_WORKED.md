# How the run worked: Q157x4_54_157-4_269

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_54_157-4_269

Page: cote 157-4, scan 269. Written by tools/done.py from out/progress.log, 2026-12-03 15:21:14 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 28 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 30 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

28 places listed.

| by choice | places |
|---|---|
| mine | 23 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 3 |
| SENSE | 5 |
| SKELETON | 11 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 15 |
| low | 3 |
| medium | 10 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 23 |
| changed, without a close-up | 3 |
| kept, on a close-up | 3 |

Changed without a close-up: P07 (none (G02 x0.78)), P21 (none (G03 x0.84)), P23 (none (G03 x0.84)).

## The log

```
2026-12-03 15:15:18 UTC  PLACES  places=28 pictures=4 his=0 placed_by_map=32
2026-12-03 15:16:41 UTC  CROP  P01 P01_c01.jpg scan_box=1112,95,1345,198 size=700x309
2026-12-03 15:16:41 UTC  CROP  P02 P02_c01.jpg scan_box=711,191,852,260 size=700x343
2026-12-03 15:16:42 UTC  CROP  P03 P03_c01.jpg scan_box=1035,182,1357,268 size=700x187
2026-12-03 15:16:42 UTC  CROP  P04 P04_c01.jpg scan_box=1090,310,1488,420 size=700x193
2026-12-03 15:16:42 UTC  CROP  P06 P06_c01.jpg scan_box=1103,472,1290,568 size=700x359
2026-12-03 15:16:42 UTC  CROP  P08 P08_c01.jpg scan_box=1228,562,1389,662 size=700x435
2026-12-03 15:16:43 UTC  CROP  P10 P10_c01.jpg scan_box=877,661,1057,760 size=700x385
2026-12-03 15:16:43 UTC  CROP  P11 P11_c01.jpg scan_box=1304,657,1659,751 size=700x185
2026-12-03 15:16:43 UTC  CROP  P12 P12_c01.jpg scan_box=930,735,1163,834 size=700x297
2026-12-03 15:16:43 UTC  CROP  P13 P13_c01.jpg scan_box=1200,722,1499,820 size=700x229
2026-12-03 15:16:44 UTC  CROP  P14 P14_c01.jpg scan_box=1168,815,1255,898 size=700x668
2026-12-03 15:16:44 UTC  CROP  P15 P15_c01.jpg scan_box=1269,812,1433,892 size=700x341
2026-12-03 15:16:44 UTC  CROP  P16 P16_c01.jpg scan_box=1100,1008,1274,1101 size=700x374
2026-12-03 15:16:44 UTC  CROP  P17 P17_c01.jpg scan_box=1517,987,1626,1070 size=700x533
2026-12-03 15:16:45 UTC  CROP  P18 P18_c01.jpg scan_box=1118,1072,1237,1145 size=700x429
2026-12-03 15:16:45 UTC  CROP  P19 P19_c01.jpg scan_box=1504,1058,1637,1137 size=700x416
2026-12-03 15:16:45 UTC  CROP  P22 P22_c01.jpg scan_box=510,1234,751,1323 size=700x259
2026-12-03 15:16:45 UTC  CROP  P24 P24_c01.jpg scan_box=1361,1697,1544,1789 size=700x352
2026-12-03 15:16:45 UTC  CROP  P26 P26_c01.jpg scan_box=907,1786,1016,1858 size=700x462
2026-12-03 15:16:46 UTC  CROP  P27 P27_c01.jpg scan_box=237,1940,331,2012 size=700x536
2026-12-03 15:16:46 UTC  CROP  P28 P28_c01.jpg scan_box=348,1988,471,2056 size=700x387
2026-12-03 15:16:46 UTC  CROP  P29 P29_c01.jpg scan_box=1322,1933,1425,2027 size=700x639
2026-12-03 15:16:46 UTC  CROP  P30 P30_c01.jpg scan_box=367,2244,504,2332 size=700x450
2026-12-03 15:16:46 UTC  CROP  P31 P31_c01.jpg scan_box=510,2235,726,2319 size=700x272
2026-12-03 15:16:47 UTC  CROP  P33 P33_c01.jpg scan_box=19,2188,132,2332 size=549x700
2026-12-03 15:17:35 UTC  CROP  P25 P25_c01.jpg scan_box=684,1783,824,1868 size=700x425
2026-12-03 15:17:35 UTC  CROP  P32 P32_c01.jpg scan_box=1048,2217,1167,2294 size=700x453
2026-12-03 15:17:35 UTC  CROP  P33 P33_c02.jpg scan_box=179,1199,299,1316 size=700x682
2026-12-03 15:17:35 UTC  CROP  P33 P33_c03.jpg scan_box=722,27,842,120 size=700x542
2026-12-03 15:17:36 UTC  CROP  P29 P29_c02.jpg scan_box=1295,1916,1548,2027 size=700x307
2026-12-03 15:18:22 UTC  READINGS  places=28 letters=28 seen_sha256=3baa7584e62cb32a55f922f08cc0ea4a8eda2541087ff4e081904c2f5b1c1e96
2026-12-03 15:19:51 UTC  CROP  X01 X01_c01.jpg scan_box=1050,2218,1172,2298 size=700x459 on=G04
2026-12-03 15:21:14 UTC  APPLY  places=28 changed=26 page_sha256=9b1026259d0d4e05d9bfb254589107ca85e5e400552fd886c556cb29b810066a answers_sha256=ab20a673dabb6611fd09f8d5b94375ece27b81f5911e5d6f801001d31f1f7509 unknown_commands=0
2026-12-03 15:21:14 UTC  DONE  all conditions hold
```
