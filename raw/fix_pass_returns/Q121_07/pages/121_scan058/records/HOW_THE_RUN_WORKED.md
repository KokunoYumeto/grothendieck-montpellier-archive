# How the run worked: Q121_07_121_058

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q121_07_121_058

Page: cote 121, scan 58. Written by tools/done.py from out/progress.log, 2026-12-02 09:07:27 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 37 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 45 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

37 places listed.

| by choice | places |
|---|---|
| a letter | 19 |
| mine | 10 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 4 |
| SENSE | 1 |
| SKELETON | 6 |
| STROKE | 19 |

| confidence | places |
|---|---|
| high | 28 |
| low | 4 |
| medium | 5 |

Flags (out/flags.tsv): 6.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 20 |
| kept, on a close-up | 16 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:48:36 UTC  PLACES  places=37 pictures=5 his=0 placed_by_map=40
2026-12-02 08:56:38 UTC  CROP  P02 P02_c01.jpg scan_box=536,39,778,130 size=700x263
2026-12-02 08:56:38 UTC  CROP  P03 P03_c01.jpg scan_box=876,72,988,138 size=700x412
2026-12-02 08:56:38 UTC  CROP  P04 P04_c01.jpg scan_box=1249,82,1332,138 size=700x472
2026-12-02 08:56:38 UTC  CROP  P05 P05_c01.jpg scan_box=218,139,433,216 size=700x251
2026-12-02 08:56:38 UTC  CROP  P06 P06_c01.jpg scan_box=925,142,1268,231 size=700x182
2026-12-02 08:56:38 UTC  CROP  P06 P06_c02.jpg scan_box=1306,113,1569,242 size=700x343
2026-12-02 08:56:39 UTC  CROP  P07 P07_c01.jpg scan_box=1102,248,1405,350 size=700x236
2026-12-02 08:56:39 UTC  CROP  P09 P09_c01.jpg scan_box=486,345,903,435 size=700x151
2026-12-02 08:56:39 UTC  CROP  P09 P09_c02.jpg scan_box=1298,355,1681,448 size=700x170
2026-12-02 08:56:39 UTC  CROP  P10 P10_c01.jpg scan_box=1398,449,1679,510 size=700x152
2026-12-02 08:56:39 UTC  CROP  P12 P12_c01.jpg scan_box=1347,523,1621,590 size=700x171
2026-12-02 08:56:39 UTC  CROP  P14 P14_c01.jpg scan_box=973,602,1122,658 size=700x263
2026-12-02 08:56:40 UTC  CROP  P15 P15_c01.jpg scan_box=243,725,681,820 size=700x152
2026-12-02 08:56:40 UTC  CROP  P15 P15_c02.jpg scan_box=1211,594,1546,702 size=700x226
2026-12-02 08:56:40 UTC  CROP  P16 P16_c01.jpg scan_box=757,725,1264,797 size=700x99
2026-12-02 08:56:40 UTC  CROP  P16 P16_c02.jpg scan_box=1297,726,1659,821 size=700x184
2026-12-02 08:56:40 UTC  CROP  P17 P17_c01.jpg scan_box=1425,823,1654,922 size=700x303
2026-12-02 08:56:40 UTC  CROP  P18 P18_c01.jpg scan_box=271,1146,812,1235 size=700x115
2026-12-02 08:56:41 UTC  CROP  P20 P20_c01.jpg scan_box=484,1249,910,1349 size=700x164
2026-12-02 08:56:41 UTC  CROP  P22 P22_c01.jpg scan_box=889,1340,1299,1438 size=700x167
2026-12-02 08:56:41 UTC  CROP  P22 P22_c02.jpg scan_box=1207,1298,1414,1405 size=700x362
2026-12-02 08:56:41 UTC  CROP  P23 P23_c01.jpg scan_box=920,1441,1345,1512 size=700x117
2026-12-02 08:56:41 UTC  CROP  P24 P24_c01.jpg scan_box=943,1511,1223,1574 size=700x158
2026-12-02 08:56:41 UTC  CROP  P24 P24_c02.jpg scan_box=1381,1517,1676,1583 size=700x157
2026-12-02 08:57:45 UTC  CROP  P22 P22_c03.jpg scan_box=1393,1364,1659,1438 size=700x195
2026-12-02 08:57:46 UTC  CROP  P24 P24_c03.jpg scan_box=946,1521,1370,1591 size=700x116 on=G04
2026-12-02 08:57:46 UTC  CROP  P25 P25_c01.jpg scan_box=96,1474,664,1640 size=700x205
2026-12-02 08:57:46 UTC  CROP  P26 P26_c01.jpg scan_box=413,1808,689,1943 size=700x342
2026-12-02 08:57:46 UTC  CROP  P26 P26_c02.jpg scan_box=1419,1734,1661,1825 size=700x263
2026-12-02 08:57:46 UTC  CROP  P27 P27_c01.jpg scan_box=1097,1950,1171,2016 size=700x624
2026-12-02 08:57:46 UTC  CROP  P28 P28_c01.jpg scan_box=1570,1946,1661,2020 size=700x569
2026-12-02 08:57:47 UTC  CROP  P29 P29_c01.jpg scan_box=462,2025,790,2115 size=700x192
2026-12-02 08:57:47 UTC  CROP  P30 P30_c01.jpg scan_box=380,2127,415,2187 size=408x700
2026-12-02 08:57:47 UTC  CROP  P31 P31_c01.jpg scan_box=409,2136,521,2192 size=700x350
2026-12-02 08:57:47 UTC  CROP  P32 P32_c01.jpg scan_box=1518,2113,1646,2161 size=700x262
2026-12-02 08:57:47 UTC  CROP  P33 P33_c01.jpg scan_box=381,2188,435,2244 size=675x700
2026-12-02 08:57:47 UTC  CROP  P34 P34_c01.jpg scan_box=428,2185,548,2244 size=700x344
2026-12-02 08:57:47 UTC  CROP  P35 P35_c01.jpg scan_box=862,2184,977,2240 size=700x341
2026-12-02 08:57:48 UTC  CROP  P36 P36_c01.jpg scan_box=383,2243,454,2282 size=700x385
2026-12-02 08:57:48 UTC  CROP  P38 P38_c01.jpg scan_box=1217,2206,1348,2263 size=700x305
2026-12-02 08:57:48 UTC  CROP  P39 P39_c01.jpg scan_box=384,2284,456,2346 size=700x603
2026-12-02 08:57:48 UTC  CROP  P40 P40_c01.jpg scan_box=650,2278,1090,2340 size=700x99
2026-12-02 08:57:48 UTC  CROP  P41 P41_c01.jpg scan_box=84,1673,288,1906 size=613x700 on=page.jpg
2026-12-02 08:58:29 UTC  CROP  P41 P41_c02.jpg scan_box=115,1841,305,1936 size=700x350 on=G04
2026-12-02 08:58:30 UTC  CROP  P02 P02_c02.jpg scan_box=639,58,782,139 size=700x397
2026-12-02 08:59:37 UTC  READINGS  places=37 letters=74 seen_sha256=44f0155d90c4f3d8065a243a397241526b08af476059e1cb04fa515c7fc90e2a
2026-12-02 09:00:52 UTC  CROP  X01 X01_c01.jpg scan_box=1379,47,1519,130 size=700x415 on=G01
2026-12-02 09:00:52 UTC  CROP  X02 X02_c01.jpg scan_box=1495,1739,1665,1828 size=700x366 on=G04
2026-12-02 09:05:13 UTC  APPLY  places=37 changed=20 page_sha256=610b91dc8534d5241f5e111961d0a4a34e3d9ffdc047dda5e7fdf6597f83ce65 answers_sha256=9d539e6dc04993015fe2d87a25d65189a1b54e827b3cdc0291e13023aca74557 unknown_commands=0
2026-12-02 09:05:13 UTC  DONE  all conditions hold
2026-12-02 09:07:27 UTC  DONE  all conditions hold
```
