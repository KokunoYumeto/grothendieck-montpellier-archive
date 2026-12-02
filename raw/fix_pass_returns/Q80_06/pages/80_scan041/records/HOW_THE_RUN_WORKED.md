# How the run worked: Q80_06_80_041

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q80_06_80_041

Page: cote 80, scan 41. Written by tools/done.py from out/progress.log, 2026-12-02 12:20:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 5 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 12 |
| low | 3 |
| medium | 6 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 12 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:04:41 UTC  PLACES  places=21 pictures=5 his=0 placed_by_map=33
2026-12-02 12:06:42 UTC  CROP  P01 P01_c01.jpg scan_box=741,76,1047,154 size=700x178
2026-12-02 12:06:42 UTC  CROP  P03 P03_c01.jpg scan_box=407,148,632,285 size=700x426
2026-12-02 12:06:43 UTC  CROP  P05 P05_c01.jpg scan_box=1014,500,1435,590 size=700x150
2026-12-02 12:06:43 UTC  CROP  P06 P06_c01.jpg scan_box=1028,602,1132,672 size=700x471
2026-12-02 12:06:43 UTC  CROP  P14 P14_c01.jpg scan_box=1091,888,1577,994 size=700x153
2026-12-02 12:06:43 UTC  CROP  P15 P15_c01.jpg scan_box=201,1046,519,1154 size=700x238
2026-12-02 12:06:43 UTC  CROP  P17 P17_c01.jpg scan_box=195,1172,313,1254 size=700x486
2026-12-02 12:06:43 UTC  CROP  P18 P18_c01.jpg scan_box=307,1161,456,1245 size=700x395
2026-12-02 12:06:43 UTC  CROP  P19 P19_c01.jpg scan_box=1395,1078,1620,1200 size=700x380
2026-12-02 12:06:44 UTC  CROP  P20 P20_c01.jpg scan_box=876,1150,1579,1322 size=700x171 on=G03
2026-12-02 12:06:44 UTC  CROP  P21 P21_c01.jpg scan_box=618,1266,787,1347 size=700x336
2026-12-02 12:06:44 UTC  CROP  P22 P22_c01.jpg scan_box=1027,1477,1324,1573 size=700x226
2026-12-02 12:06:44 UTC  CROP  P23 P23_c01.jpg scan_box=1290,1548,1571,1655 size=700x267
2026-12-02 12:06:44 UTC  CROP  P24 P24_c01.jpg scan_box=191,1650,472,1796 size=700x364
2026-12-02 12:06:44 UTC  CROP  P26 P26_c01.jpg scan_box=700,1724,1237,1871 size=700x192
2026-12-02 12:06:44 UTC  CROP  P28 P28_c01.jpg scan_box=365,1850,1054,1985 size=700x137
2026-12-02 12:06:45 UTC  CROP  P28 P28_c02.jpg scan_box=1027,1832,1669,1925 size=700x101
2026-12-02 12:06:45 UTC  CROP  P30 P30_c01.jpg scan_box=668,2015,806,2087 size=700x365 on=G05
2026-12-02 12:06:45 UTC  CROP  P32 P32_c01.jpg scan_box=240,2138,567,2232 size=700x201 on=G05
2026-12-02 12:06:45 UTC  CROP  P33 P33_c01.jpg scan_box=1190,2197,1515,2297 size=700x215 on=G05
2026-12-02 12:06:45 UTC  CROP  P34 P34_c01.jpg scan_box=20,1338,418,1715 size=700x663 on=G04
2026-12-02 12:06:45 UTC  CROP  P34 P34_c02.jpg scan_box=127,1172,523,1472 size=700x530 on=G04
2026-12-02 12:06:46 UTC  CROP  P35 P35_c01.jpg scan_box=20,1923,312,2314 size=523x700 on=G04
2026-12-02 12:06:46 UTC  CROP  P35 P35_c02.jpg scan_box=116,1630,498,2086 size=586x700 on=G04
2026-12-02 12:08:27 UTC  CROP  P24 P24_c02.jpg scan_box=186,1730,443,1835 size=700x286 on=G04
2026-12-02 12:09:26 UTC  CROP  P34 P34_c03.jpg scan_box=155,1350,274,1464 size=700x671 on=G04
2026-12-02 12:10:58 UTC  READINGS  places=21 letters=41 seen_sha256=da4f5cf3c1befc3f99209a88e147dd9a7a44e5b06fb9372ddb007ea3642ee08d
2026-12-02 12:13:30 UTC  CROP  X01 X01_c01.jpg scan_box=693,782,781,859 size=700x612 on=G03
2026-12-02 12:13:30 UTC  CROP  X02 X02_c01.jpg scan_box=217,1493,397,1591 size=700x381 on=G04
2026-12-02 12:16:44 UTC  APPLY  places=21 changed=8 page_sha256=bcaa098cebe41cc2c817328a2b6219058d92880d3d9286a3276512170ea0c877 answers_sha256=6dae49c0838f3326af35c408d2192feb1969e09efba16667d0fc2f852e1c4a86 unknown_commands=0
2026-12-02 12:16:44 UTC  DONE  all conditions hold
2026-12-02 12:18:35 UTC  APPLY  places=21 changed=8 page_sha256=bcaa098cebe41cc2c817328a2b6219058d92880d3d9286a3276512170ea0c877 answers_sha256=e1e233f9c7305a96ed4b3cf97c6355d75d9e90e5be26337f9d225a65ed01db01 unknown_commands=0
2026-12-02 12:18:35 UTC  DONE  all conditions hold
2026-12-02 12:20:08 UTC  DONE  all conditions hold
```
