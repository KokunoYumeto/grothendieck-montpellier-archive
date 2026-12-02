# How the run worked: Q121_11_121_021

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q121_11_121_021

Page: cote 121, scan 21. Written by tools/done.py from out/progress.log, 2026-12-02 09:51:21 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 29 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 31 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

29 places listed.

| by choice | places |
|---|---|
| a letter | 19 |
| mine | 7 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 14 |
| SKELETON | 8 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 26 |
| low | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 19 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:38:45 UTC  PLACES  places=29 pictures=5 his=0 placed_by_map=33
2026-12-02 09:40:35 UTC  CROP  P01 P01_c01.jpg scan_box=995,40,1122,139 size=700x546
2026-12-02 09:40:35 UTC  CROP  P02 P02_c01.jpg scan_box=1185,248,1478,330 size=700x196
2026-12-02 09:40:35 UTC  CROP  P04 P04_c01.jpg scan_box=203,282,498,389 size=700x254
2026-12-02 09:40:36 UTC  CROP  P06 P06_c01.jpg scan_box=1042,338,1175,410 size=700x379
2026-12-02 09:40:36 UTC  CROP  P07 P07_c01.jpg scan_box=221,409,633,520 size=700x189
2026-12-02 09:40:36 UTC  CROP  P08 P08_c01.jpg scan_box=1028,403,1576,456 size=700x68
2026-12-02 09:40:36 UTC  CROP  P09 P09_c01.jpg scan_box=1362,446,1667,525 size=700x181
2026-12-02 09:40:36 UTC  CROP  P10 P10_c01.jpg scan_box=580,526,676,608 size=700x598
2026-12-02 09:40:36 UTC  CROP  P11 P11_c01.jpg scan_box=229,658,321,719 size=700x464
2026-12-02 09:40:37 UTC  CROP  P12 P12_c01.jpg scan_box=1475,738,1575,822 size=700x588
2026-12-02 09:40:37 UTC  CROP  P13 P13_c01.jpg scan_box=238,743,399,839 size=700x417
2026-12-02 09:40:37 UTC  CROP  P15 P15_c01.jpg scan_box=245,843,340,949 size=627x700
2026-12-02 09:40:37 UTC  CROP  P16 P16_c01.jpg scan_box=796,948,943,1024 size=700x362
2026-12-02 09:40:37 UTC  CROP  P17 P17_c01.jpg scan_box=456,1054,541,1123 size=700x568
2026-12-02 09:40:38 UTC  CROP  P18 P18_c01.jpg scan_box=297,1158,730,1258 size=700x162
2026-12-02 09:40:38 UTC  CROP  P20 P20_c01.jpg scan_box=264,1331,675,1409 size=700x133
2026-12-02 09:40:38 UTC  CROP  P21 P21_c01.jpg scan_box=515,1408,727,1502 size=700x310
2026-12-02 09:40:38 UTC  CROP  P22 P22_c01.jpg scan_box=1309,1507,1438,1603 size=700x521
2026-12-02 09:40:38 UTC  CROP  P24 P24_c01.jpg scan_box=1515,1707,1643,1802 size=700x520
2026-12-02 09:40:39 UTC  CROP  P25 P25_c01.jpg scan_box=468,1808,573,1904 size=700x640
2026-12-02 09:40:39 UTC  CROP  P26 P26_c01.jpg scan_box=1300,1799,1575,1904 size=700x267
2026-12-02 09:40:39 UTC  CROP  P27 P27_c01.jpg scan_box=547,1917,727,1984 size=700x261
2026-12-02 09:40:39 UTC  CROP  P28 P28_c01.jpg scan_box=1213,1904,1357,1980 size=700x369
2026-12-02 09:40:39 UTC  CROP  P29 P29_c01.jpg scan_box=1092,2003,1340,2084 size=700x229
2026-12-02 09:40:40 UTC  CROP  P30 P30_c01.jpg scan_box=1492,2090,1648,2167 size=700x346
2026-12-02 09:40:40 UTC  CROP  P31 P31_c01.jpg scan_box=278,2178,540,2284 size=700x283
2026-12-02 09:40:40 UTC  CROP  P32 P32_c01.jpg scan_box=872,2169,1094,2273 size=700x328
2026-12-02 09:40:40 UTC  CROP  P33 P33_c01.jpg scan_box=1239,2182,1314,2263 size=648x700
2026-12-02 09:42:51 UTC  CROP  P08 P08_c02.jpg scan_box=620,392,994,514 size=700x228
2026-12-02 09:42:52 UTC  CROP  P08 P08_c03.jpg scan_box=1508,378,1667,487 size=700x480
2026-12-02 09:42:52 UTC  CROP  P25 P25_c02.jpg scan_box=444,216,532,305 size=692x700 on=G02
2026-12-02 09:43:32 UTC  READINGS  places=29 letters=54 seen_sha256=73aebc0f2a43ab89f393f3c241a3621676db772036d793c17482e66e6a248419
2026-12-02 09:45:10 UTC  CROP  P02 P02_c02.jpg scan_box=649,1702,980,1801 size=700x209 on=G04
2026-12-02 09:47:17 UTC  APPLY  places=29 changed=9 page_sha256=17583eee97d1e36f77522a905a50414f181ce3204e25aef97969c059afd80498 answers_sha256=f292d84583f4ca370cc6657fe0da67125b3837ade047c9a0b8a552421fd96165 unknown_commands=0
2026-12-02 09:47:17 UTC  DONE  all conditions hold
2026-12-02 09:51:21 UTC  DONE  all conditions hold
```
