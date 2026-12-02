# How the run worked: Q161x2_02_161-2_046

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x2_02_161-2_046

Page: cote 161-2, scan 46. Written by tools/done.py from out/progress.log, 2026-12-02 10:29:07 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 51 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 55 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

51 places listed.

| by choice | places |
|---|---|
| a letter | 29 |
| mine | 6 |
| open | 16 |

| decided by | places |
|---|---|
| INK | 11 |
| PAGE | 12 |
| SKELETON | 6 |
| STROKE | 22 |

| confidence | places |
|---|---|
| high | 30 |
| low | 7 |
| medium | 14 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 20 |
| kept, on a close-up | 35 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:05:01 UTC  PLACES  places=51 pictures=6 his=0 placed_by_map=61
2026-12-02 09:13:34 UTC  CROP  P02 P02_c01.jpg scan_box=1156,50,1236,120 size=700x612
2026-12-02 09:13:34 UTC  CROP  P03 P03_c01.jpg scan_box=434,17,1073,79 size=700x68
2026-12-02 09:13:35 UTC  CROP  P05 P05_c01.jpg scan_box=932,103,1190,166 size=700x171
2026-12-02 09:13:35 UTC  CROP  P06 P06_c01.jpg scan_box=460,140,517,195 size=700x675
2026-12-02 09:13:35 UTC  CROP  P07 P07_c01.jpg scan_box=519,139,641,193 size=700x310
2026-12-02 09:13:35 UTC  CROP  P08 P08_c01.jpg scan_box=609,138,667,189 size=700x616
2026-12-02 09:13:35 UTC  CROP  P09 P09_c01.jpg scan_box=761,132,985,216 size=700x262
2026-12-02 09:13:35 UTC  CROP  P10 P10_c01.jpg scan_box=1002,135,1109,174 size=700x255
2026-12-02 09:13:36 UTC  CROP  P11 P11_c01.jpg scan_box=1103,144,1234,206 size=700x331
2026-12-02 09:13:36 UTC  CROP  P12 P12_c01.jpg scan_box=1212,141,1369,192 size=700x227
2026-12-02 09:13:36 UTC  CROP  P13 P13_c01.jpg scan_box=370,182,547,238 size=700x221
2026-12-02 09:13:36 UTC  CROP  P14 P14_c01.jpg scan_box=586,175,1027,247 size=700x114
2026-12-02 09:13:36 UTC  CROP  P15 P15_c01.jpg scan_box=776,256,854,305 size=700x440
2026-12-02 09:13:36 UTC  CROP  P16 P16_c01.jpg scan_box=801,293,1291,356 size=700x90
2026-12-02 09:13:36 UTC  CROP  P18 P18_c01.jpg scan_box=996,414,1272,455 size=700x104
2026-12-02 09:13:37 UTC  CROP  P21 P21_c01.jpg scan_box=675,509,886,578 size=700x229
2026-12-02 09:13:37 UTC  CROP  P22 P22_c01.jpg scan_box=910,514,1072,577 size=700x272
2026-12-02 09:13:37 UTC  CROP  P23 P23_c01.jpg scan_box=1099,489,1262,541 size=700x223
2026-12-02 09:13:37 UTC  CROP  P24 P24_c01.jpg scan_box=1189,523,1273,569 size=700x383
2026-12-02 09:13:37 UTC  CROP  P25 P25_c01.jpg scan_box=1107,582,1263,639 size=700x256
2026-12-02 09:13:38 UTC  CROP  P26 P26_c01.jpg scan_box=502,652,594,714 size=700x472
2026-12-02 09:13:38 UTC  CROP  P27 P27_c01.jpg scan_box=799,644,932,710 size=700x347
2026-12-02 09:13:38 UTC  CROP  P28 P28_c01.jpg scan_box=939,693,1222,756 size=700x156
2026-12-02 09:13:38 UTC  CROP  P30 P30_c01.jpg scan_box=569,745,819,828 size=700x232
2026-12-02 09:13:38 UTC  CROP  P32 P32_c01.jpg scan_box=435,829,556,907 size=700x451
2026-12-02 09:13:39 UTC  CROP  P32 P32_c02.jpg scan_box=405,866,655,978 size=700x314
2026-12-02 09:13:39 UTC  CROP  P32 P32_c03.jpg scan_box=425,975,830,1045 size=700x121
2026-12-02 09:13:39 UTC  CROP  P33 P33_c01.jpg scan_box=988,1057,1180,1143 size=700x314
2026-12-02 09:13:39 UTC  CROP  P34 P34_c01.jpg scan_box=1197,1021,1356,1140 size=700x524
2026-12-02 09:13:40 UTC  CROP  P37 P37_c01.jpg scan_box=1031,1134,1168,1184 size=700x255
2026-12-02 09:13:40 UTC  CROP  P39 P39_c01.jpg scan_box=298,1242,612,1319 size=700x172
2026-12-02 09:13:40 UTC  CROP  P40 P40_c01.jpg scan_box=611,1252,682,1304 size=700x513
2026-12-02 09:13:40 UTC  CROP  P41 P41_c01.jpg scan_box=672,1241,928,1342 size=700x276
2026-12-02 09:13:40 UTC  CROP  P42 P42_c01.jpg scan_box=943,1251,1152,1302 size=700x171
2026-12-02 09:13:40 UTC  CROP  P43 P43_c01.jpg scan_box=280,1332,467,1406 size=700x277
2026-12-02 09:13:40 UTC  CROP  P44 P44_c01.jpg scan_box=680,1326,855,1391 size=700x260
2026-12-02 09:13:41 UTC  CROP  P45 P45_c01.jpg scan_box=995,1312,1256,1391 size=700x212
2026-12-02 09:13:41 UTC  CROP  P46 P46_c01.jpg scan_box=291,1402,421,1452 size=700x269
2026-12-02 09:13:41 UTC  CROP  P47 P47_c01.jpg scan_box=1261,1389,1364,1452 size=700x428
2026-12-02 09:13:41 UTC  CROP  P48 P48_c01.jpg scan_box=275,1437,683,1501 size=700x110
2026-12-02 09:13:41 UTC  CROP  P49 P49_c01.jpg scan_box=1026,1424,1363,1491 size=700x139
2026-12-02 09:13:41 UTC  CROP  P51 P51_c01.jpg scan_box=241,1464,510,1527 size=700x164
2026-12-02 09:13:42 UTC  CROP  P52 P52_c01.jpg scan_box=498,1470,800,1520 size=700x116
2026-12-02 09:13:42 UTC  CROP  P53 P53_c01.jpg scan_box=442,1496,614,1546 size=700x203
2026-12-02 09:13:42 UTC  CROP  P54 P54_c01.jpg scan_box=612,1492,781,1548 size=700x232
2026-12-02 09:13:42 UTC  CROP  P55 P55_c01.jpg scan_box=271,1597,463,1651 size=700x197
2026-12-02 09:13:42 UTC  CROP  P56 P56_c01.jpg scan_box=488,1632,876,1690 size=700x105
2026-12-02 09:13:42 UTC  CROP  P57 P57_c01.jpg scan_box=1008,1631,1138,1678 size=700x253
2026-12-02 09:13:42 UTC  CROP  P58 P58_c01.jpg scan_box=332,1683,486,1743 size=700x273
2026-12-02 09:13:43 UTC  CROP  P59 P59_c01.jpg scan_box=1070,1658,1192,1711 size=700x304
2026-12-02 09:13:43 UTC  CROP  P60 P60_c01.jpg scan_box=1045,1677,1236,1724 size=700x172
2026-12-02 09:13:43 UTC  CROP  P61 P61_c01.jpg scan_box=1261,1695,1353,1745 size=700x380
2026-12-02 09:19:58 UTC  CROP  P62 P62_c01.jpg scan_box=25,0,285,601 size=303x700 on=page.jpg
2026-12-02 09:19:58 UTC  CROP  P62 P62_c02.jpg scan_box=25,557,282,1177 size=290x700 on=page.jpg
2026-12-02 09:19:59 UTC  CROP  P62 P62_c03.jpg scan_box=25,1142,269,1741 size=285x700 on=page.jpg
2026-12-02 09:31:19 UTC  READINGS  places=51 letters=102 seen_sha256=acfd6f0632c6ad2408d3060df579da6350e5eefae5e90112af7d5c202417a3e0
2026-12-02 09:35:13 UTC  CROP  X01 X01_c01.jpg scan_box=1052,185,1355,239 size=700x125 on=G01
2026-12-02 09:35:13 UTC  CROP  X02 X02_c01.jpg scan_box=1100,220,1364,298 size=700x207 on=G02
2026-12-02 09:35:13 UTC  CROP  X03 X03_c01.jpg scan_box=264,749,387,830 size=700x461 on=G03
2026-12-02 09:35:14 UTC  CROP  X04 X04_c01.jpg scan_box=940,1542,1131,1604 size=700x227 on=G05
2026-12-02 09:45:36 UTC  CROP  P50 P50_c01.jpg scan_box=469,1429,1016,1495 size=700x84 on=G05
2026-12-02 09:47:36 UTC  APPLY  places=51 changed=20 page_sha256=9dcf8f69ff87a978dac740b74061da73cfd5948fb595c66ccc4f412909795841 answers_sha256=499899c5dd6301f69a97e50c46397338f0ea1c51ab9acafb723027a2dc16f5b6 unknown_commands=0
2026-12-02 09:47:37 UTC  DONE  all conditions hold
2026-12-02 10:29:07 UTC  DONE  all conditions hold
```
