# How the run worked: Q117_03_117_022

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q117_03_117_022

Page: cote 117, scan 22. Written by tools/done.py from out/progress.log, 2026-12-02 20:02:04 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 6 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 4 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 14 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 17 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:50:45 UTC  PLACES  places=20 pictures=3 his=0 placed_by_map=18
2026-12-02 19:51:52 UTC  CROP  P01 P01_c01.jpg scan_box=766,112,1107,230 size=700x242
2026-12-02 19:51:52 UTC  CROP  P03 P03_c01.jpg scan_box=353,368,841,549 size=700x260
2026-12-02 19:51:52 UTC  CROP  P03 P03_c02.jpg scan_box=929,331,1575,465 size=700x145
2026-12-02 19:51:53 UTC  CROP  P04 P04_c01.jpg scan_box=316,569,579,676 size=700x285
2026-12-02 19:51:54 UTC  CROP  P05 P05_c01.jpg scan_box=572,626,921,835 size=700x419
2026-12-02 19:51:54 UTC  CROP  P06 P06_c01.jpg scan_box=211,904,577,1117 size=700x407
2026-12-02 19:51:54 UTC  CROP  P07 P07_c01.jpg scan_box=1150,894,1311,1012 size=700x513
2026-12-02 19:51:55 UTC  CROP  P08 P08_c01.jpg scan_box=758,1054,1079,1199 size=700x316
2026-12-02 19:51:56 UTC  CROP  P08 P08_c02.jpg scan_box=780,1191,1087,1327 size=700x310
2026-12-02 19:51:56 UTC  CROP  P09 P09_c01.jpg scan_box=1379,1145,1716,1256 size=700x231
2026-12-02 19:51:57 UTC  CROP  P10 P10_c01.jpg scan_box=1372,1246,1612,1341 size=700x277
2026-12-02 19:51:58 UTC  CROP  P11 P11_c01.jpg scan_box=241,1135,516,1496 size=533x700
2026-12-02 19:51:58 UTC  CROP  P13 P13_c01.jpg scan_box=1576,1405,1742,1546 size=700x595
2026-12-02 19:51:59 UTC  CROP  P14 P14_c01.jpg scan_box=272,1614,529,1779 size=700x449
2026-12-02 19:52:00 UTC  CROP  P15 P15_c01.jpg scan_box=1116,1520,1498,1709 size=700x346
2026-12-02 19:52:00 UTC  CROP  P17 P17_c01.jpg scan_box=613,1987,1204,2166 size=700x212
2026-12-02 19:52:01 UTC  CROP  P17 P17_c02.jpg scan_box=1014,2127,1213,2264 size=700x482
2026-12-02 19:52:01 UTC  CROP  P18 P18_c01.jpg scan_box=126,2140,474,2241 size=700x203
2026-12-02 19:52:02 UTC  CROP  P19 P19_c01.jpg scan_box=156,2174,528,2278 size=700x196
2026-12-02 19:52:02 UTC  CROP  P20 P20_c01.jpg scan_box=112,2252,283,2337 size=700x348
2026-12-02 19:52:03 UTC  CROP  P21 P21_c01.jpg scan_box=118,2374,672,2432 size=700x73
2026-12-02 19:52:04 UTC  CROP  P22 P22_c01.jpg scan_box=20,346,410,1015 size=408x700 on=page.jpg
2026-12-02 19:52:04 UTC  CROP  P24 P24_c01.jpg scan_box=20,2096,623,2431 size=700x389 on=page.jpg
2026-12-02 19:53:34 UTC  CROP  P22 P22_c02.jpg scan_box=60,556,339,805 size=700x625 on=G01
2026-12-02 19:53:34 UTC  CROP  P22 P22_c03.jpg scan_box=61,716,339,980 size=700x665 on=G01
2026-12-02 19:53:35 UTC  CROP  P23 P23_c01.jpg scan_box=1316,2231,1750,2432 size=700x324 on=G03
2026-12-02 19:53:35 UTC  CROP  P20 P20_c02.jpg scan_box=169,2226,346,2329 size=700x407 on=G03
2026-12-02 19:55:09 UTC  READINGS  places=20 letters=39 seen_sha256=a975fc01db9a2d36545f90256b6adff36c452d59dcfbf3d3f88a7d2ad55b959f
2026-12-02 19:56:54 UTC  CROP  P09 P09_c02.jpg scan_box=1207,1250,1359,1337 size=700x401
2026-12-02 19:58:28 UTC  CROP  X03 X03_c01.jpg scan_box=1011,635,1198,776 size=700x528 on=G01
2026-12-02 20:02:03 UTC  APPLY  places=20 changed=17 page_sha256=1056a5d185a84d65ff4e3de1926094a7f469086365d709ed74fd9eb0e946bafa answers_sha256=f89158b9138667b7ad4ea26132dd74b30d3cc42d984154d4e9b8d1f619e7e30b unknown_commands=0
2026-12-02 20:02:03 UTC  DONE  all conditions hold
```
