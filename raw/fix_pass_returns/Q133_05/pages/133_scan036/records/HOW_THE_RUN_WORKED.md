# How the run worked: Q133_05_133_036

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q133_05_133_036

Page: cote 133, scan 36. Written by tools/done.py from out/progress.log, 2026-12-02 20:04:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 50 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 55 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

50 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 18 |
| open | 20 |

| decided by | places |
|---|---|
| INK | 10 |
| PAGE | 5 |
| SENSE | 2 |
| SKELETON | 11 |
| STROKE | 22 |

| confidence | places |
|---|---|
| high | 27 |
| low | 10 |
| medium | 13 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 41 |
| kept, on a close-up | 13 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:46:37 UTC  PLACES  places=50 pictures=2 his=0 placed_by_map=51
2026-12-02 19:48:43 UTC  CROP  P01 P01_c01.jpg scan_box=995,130,1254,193 size=700x170
2026-12-02 19:48:44 UTC  CROP  P02 P02_c01.jpg scan_box=1141,190,1412,249 size=700x152
2026-12-02 19:48:44 UTC  CROP  P03 P03_c01.jpg scan_box=1018,239,1395,296 size=700x106
2026-12-02 19:48:45 UTC  CROP  P04 P04_c01.jpg scan_box=1246,235,1414,293 size=700x242
2026-12-02 19:48:45 UTC  CROP  P05 P05_c01.jpg scan_box=386,266,602,326 size=700x194
2026-12-02 19:48:45 UTC  CROP  P06 P06_c01.jpg scan_box=681,294,902,360 size=700x209
2026-12-02 19:48:46 UTC  CROP  P07 P07_c01.jpg scan_box=1006,299,1183,363 size=700x253
2026-12-02 19:48:46 UTC  CROP  P08 P08_c01.jpg scan_box=1261,312,1360,365 size=700x375
2026-12-02 19:48:47 UTC  CROP  P09 P09_c01.jpg scan_box=376,440,580,510 size=700x240
2026-12-02 19:48:47 UTC  CROP  P10 P10_c01.jpg scan_box=768,419,1374,512 size=700x107
2026-12-02 19:48:48 UTC  CROP  P11 P11_c01.jpg scan_box=837,611,1254,712 size=700x170
2026-12-02 19:48:48 UTC  CROP  P12 P12_c01.jpg scan_box=300,702,1081,762 size=700x54
2026-12-02 19:48:49 UTC  CROP  P13 P13_c01.jpg scan_box=243,721,636,805 size=700x150
2026-12-02 19:48:49 UTC  CROP  P14 P14_c01.jpg scan_box=743,736,1100,817 size=700x159
2026-12-02 19:48:50 UTC  CROP  P15 P15_c01.jpg scan_box=1092,735,1446,815 size=700x158
2026-12-02 19:48:50 UTC  CROP  P16 P16_c01.jpg scan_box=194,835,573,916 size=700x150
2026-12-02 19:48:51 UTC  CROP  P17 P17_c01.jpg scan_box=852,834,1096,920 size=700x247
2026-12-02 19:48:51 UTC  CROP  P18 P18_c01.jpg scan_box=618,893,852,979 size=700x257
2026-12-02 19:50:21 UTC  CROP  P19 P19_c01.jpg scan_box=580,953,734,1021 size=700x309
2026-12-02 19:50:21 UTC  CROP  P20 P20_c01.jpg scan_box=751,950,892,1022 size=700x357
2026-12-02 19:50:22 UTC  CROP  P21 P21_c01.jpg scan_box=1133,940,1476,1074 size=700x273
2026-12-02 19:50:22 UTC  CROP  P22 P22_c01.jpg scan_box=310,1009,558,1089 size=700x226
2026-12-02 19:50:22 UTC  CROP  P23 P23_c01.jpg scan_box=614,995,843,1087 size=700x281
2026-12-02 19:50:23 UTC  CROP  P24 P24_c01.jpg scan_box=926,992,1164,1085 size=700x274
2026-12-02 19:50:23 UTC  CROP  P25 P25_c01.jpg scan_box=1135,986,1469,1085 size=700x207
2026-12-02 19:50:24 UTC  CROP  P26 P26_c01.jpg scan_box=300,1060,961,1140 size=700x85
2026-12-02 19:50:24 UTC  CROP  P27 P27_c01.jpg scan_box=340,1110,662,1188 size=700x170
2026-12-02 19:50:24 UTC  CROP  P28 P28_c01.jpg scan_box=681,1110,1003,1177 size=700x146
2026-12-02 19:50:25 UTC  CROP  P29 P29_c01.jpg scan_box=1103,1108,1450,1180 size=700x145
2026-12-02 19:50:25 UTC  CROP  P30 P30_c01.jpg scan_box=709,1161,982,1226 size=700x167
2026-12-02 19:50:26 UTC  CROP  P31 P31_c01.jpg scan_box=253,1207,531,1276 size=700x174
2026-12-02 19:50:26 UTC  CROP  P32 P32_c01.jpg scan_box=521,1207,723,1276 size=700x239
2026-12-02 19:50:27 UTC  CROP  P33 P33_c01.jpg scan_box=721,1208,1239,1279 size=700x96
2026-12-02 19:51:01 UTC  CROP  P34 P34_c01.jpg scan_box=420,1309,765,1487 size=700x361
2026-12-02 19:51:02 UTC  CROP  P34 P34_c02.jpg scan_box=705,1309,1058,1494 size=700x367
2026-12-02 19:51:02 UTC  CROP  P35 P35_c01.jpg scan_box=95,1418,316,1554 size=700x431
2026-12-02 19:51:03 UTC  CROP  P36 P36_c01.jpg scan_box=977,1256,1415,1582 size=700x521
2026-12-02 19:51:04 UTC  CROP  P37 P37_c01.jpg scan_box=205,1570,784,1658 size=700x106
2026-12-02 19:51:04 UTC  CROP  P38 P38_c01.jpg scan_box=574,1629,1100,1725 size=700x128
2026-12-02 19:51:05 UTC  CROP  P39 P39_c01.jpg scan_box=606,1722,1155,1820 size=700x125
2026-12-02 19:51:05 UTC  CROP  P43 P43_c01.jpg scan_box=867,1920,1254,1997 size=700x139
2026-12-02 19:51:06 UTC  CROP  P44 P44_c01.jpg scan_box=201,1974,554,2054 size=700x159
2026-12-02 19:51:07 UTC  CROP  P45 P45_c01.jpg scan_box=570,1966,934,2060 size=700x181
2026-12-02 19:51:07 UTC  CROP  P48 P48_c01.jpg scan_box=694,2073,1035,2163 size=700x185
2026-12-02 19:51:07 UTC  CROP  P49 P49_c01.jpg scan_box=119,2137,544,2227 size=700x148
2026-12-02 19:51:08 UTC  CROP  P50 P50_c01.jpg scan_box=551,2134,801,2233 size=700x277
2026-12-02 19:51:09 UTC  CROP  P51 P51_c01.jpg scan_box=749,2143,1157,2231 size=700x151
2026-12-02 19:51:10 UTC  CROP  P52 P52_c01.jpg scan_box=11,303,285,722 size=458x700 on=G02
2026-12-02 19:51:10 UTC  CROP  P53 P53_c01.jpg scan_box=66,88,188,184 size=700x551 on=page.jpg
2026-12-02 19:51:11 UTC  CROP  P54 P54_c01.jpg scan_box=1170,1637,1474,1875 size=700x548 on=G02
2026-12-02 19:51:12 UTC  CROP  P55 P55_c01.jpg scan_box=1154,2017,1482,2233 size=700x461 on=G02
2026-12-02 19:51:12 UTC  CROP  P32 P32_c02.jpg scan_box=684,1203,831,1285 size=700x390
2026-12-02 19:51:13 UTC  CROP  P12 P12_c02.jpg scan_box=313,714,772,760 size=700x70
2026-12-02 19:52:17 UTC  CROP  P34 P34_c03.jpg scan_box=724,1435,932,1567 size=700x444
2026-12-02 19:52:17 UTC  CROP  P36 P36_c02.jpg scan_box=974,1456,1436,1601 size=700x220
2026-12-02 19:54:18 UTC  READINGS  places=50 letters=95 seen_sha256=ecd2feb2698cf2e75b4c56dfd03c730e598b795ff2181a4b68e25207e0d11dda
2026-12-02 19:58:24 UTC  CROP  X01 X01_c01.jpg scan_box=877,1804,1113,1883 size=700x234 on=G02
2026-12-02 19:58:25 UTC  CROP  X02 X02_c01.jpg scan_box=879,1869,1111,1936 size=700x202 on=G02
2026-12-02 19:58:25 UTC  CROP  X03 X03_c01.jpg scan_box=441,1924,550,1991 size=700x430 on=G02
2026-12-02 19:58:26 UTC  CROP  X04 X04_c01.jpg scan_box=1084,1972,1231,2060 size=700x419 on=G02
2026-12-02 20:03:52 UTC  APPLY-STOPPED  rows P49 and P54 cover the same stretch of the page; decide them as one: give both the same reading of the whole stretch.
2026-12-02 20:04:13 UTC  APPLY  places=50 changed=41 page_sha256=3ec5177435069ef1430bd708d38a589ed393f7ce87765a5501aac03acd6324f8 answers_sha256=b42f7b7dd3d6dbc5cc218f9d3cb5531815eaded092b1ee344c27a7d5584d74dc unknown_commands=0
2026-12-02 20:04:13 UTC  DONE  all conditions hold
```
