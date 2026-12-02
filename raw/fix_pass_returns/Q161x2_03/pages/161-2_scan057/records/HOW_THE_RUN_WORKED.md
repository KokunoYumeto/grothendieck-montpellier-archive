# How the run worked: Q161x2_03_161-2_057

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x2_03_161-2_057

Page: cote 161-2, scan 57. Written by tools/done.py from out/progress.log, 2026-12-02 08:50:15 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 38 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 42 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

38 places listed.

| by choice | places |
|---|---|
| a letter | 19 |
| mine | 7 |
| open | 12 |

| decided by | places |
|---|---|
| INK | 10 |
| PAGE | 6 |
| SENSE | 2 |
| SKELETON | 6 |
| STROKE | 14 |

| confidence | places |
|---|---|
| high | 21 |
| low | 7 |
| medium | 10 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 26 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:19:13 UTC  PLACES  places=38 pictures=8 his=0 placed_by_map=48
2026-12-02 08:20:38 UTC  CROP  P01 P01_c01.jpg scan_box=178,196,397,417 size=694x700
2026-12-02 08:20:38 UTC  CROP  P02 P02_c01.jpg scan_box=1034,196,1395,276 size=700x155
2026-12-02 08:20:38 UTC  CROP  P03 P03_c01.jpg scan_box=551,267,1040,417 size=700x215
2026-12-02 08:20:39 UTC  CROP  P04 P04_c01.jpg scan_box=316,382,514,480 size=700x346
2026-12-02 08:20:39 UTC  CROP  P06 P06_c01.jpg scan_box=783,482,876,586 size=626x700
2026-12-02 08:20:39 UTC  CROP  P07 P07_c01.jpg scan_box=981,610,1161,703 size=700x362
2026-12-02 08:20:40 UTC  CROP  P08 P08_c01.jpg scan_box=228,772,800,882 size=700x135
2026-12-02 08:20:40 UTC  CROP  P08 P08_c02.jpg scan_box=227,870,900,959 size=700x93
2026-12-02 08:20:40 UTC  CROP  P12 P12_c01.jpg scan_box=1396,930,1665,1014 size=700x219
2026-12-02 08:20:40 UTC  CROP  P13 P13_c01.jpg scan_box=1429,974,1515,1018 size=700x358
2026-12-02 08:20:41 UTC  CROP  P14 P14_c01.jpg scan_box=1509,971,1681,1038 size=700x273
2026-12-02 08:20:41 UTC  CROP  P15 P15_c01.jpg scan_box=234,1073,312,1153 size=682x700
2026-12-02 08:20:41 UTC  CROP  P16 P16_c01.jpg scan_box=322,1080,401,1148 size=700x603
2026-12-02 08:20:41 UTC  CROP  P17 P17_c01.jpg scan_box=441,1077,611,1144 size=700x276
2026-12-02 08:20:41 UTC  CROP  P19 P19_c01.jpg scan_box=1273,1059,1564,1123 size=700x154
2026-12-02 08:20:42 UTC  CROP  P20 P20_c01.jpg scan_box=639,1147,838,1206 size=700x208
2026-12-02 08:20:42 UTC  CROP  P22 P22_c01.jpg scan_box=1222,1104,1600,1184 size=700x148
2026-12-02 08:20:42 UTC  CROP  P23 P23_c01.jpg scan_box=1025,1257,1107,1341 size=683x700
2026-12-02 08:20:43 UTC  CROP  P24 P24_c01.jpg scan_box=347,1335,770,1422 size=700x144
2026-12-02 08:20:43 UTC  CROP  P25 P25_c01.jpg scan_box=716,1421,928,1475 size=700x178
2026-12-02 08:20:43 UTC  CROP  P26 P26_c01.jpg scan_box=1033,1408,1122,1475 size=700x527
2026-12-02 08:20:43 UTC  CROP  P28 P28_c01.jpg scan_box=356,1546,662,1599 size=700x121
2026-12-02 08:20:44 UTC  CROP  P29 P29_c01.jpg scan_box=377,1586,459,1629 size=700x367
2026-12-02 08:20:44 UTC  CROP  P30 P30_c01.jpg scan_box=593,1517,732,1595 size=700x393
2026-12-02 08:20:44 UTC  CROP  P32 P32_c01.jpg scan_box=528,1881,1137,1959 size=700x90
2026-12-02 08:20:44 UTC  CROP  P33 P33_c01.jpg scan_box=532,2062,897,2136 size=700x142
2026-12-02 08:20:44 UTC  CROP  P34 P34_c01.jpg scan_box=362,2168,496,2227 size=700x308
2026-12-02 08:20:44 UTC  CROP  P35 P35_c01.jpg scan_box=703,2170,800,2223 size=700x382
2026-12-02 08:20:45 UTC  CROP  P37 P37_c01.jpg scan_box=1333,2154,1588,2211 size=700x156
2026-12-02 08:20:45 UTC  CROP  P40 P40_c01.jpg scan_box=679,2275,850,2332 size=700x233
2026-12-02 08:20:45 UTC  CROP  P41 P41_c01.jpg scan_box=407,2356,519,2410 size=700x338
2026-12-02 08:20:45 UTC  CROP  P42 P42_c01.jpg scan_box=549,2359,622,2421 size=700x595
2026-12-02 08:20:45 UTC  CROP  P43 P43_c01.jpg scan_box=1235,2338,1392,2398 size=700x268
2026-12-02 08:20:46 UTC  CROP  P44 P44_c01.jpg scan_box=366,2477,1009,2597 size=700x131
2026-12-02 08:20:46 UTC  CROP  P45 P45_c01.jpg scan_box=328,2605,472,2675 size=700x340
2026-12-02 08:20:46 UTC  CROP  P46 P46_c01.jpg scan_box=880,2679,1106,2742 size=700x195
2026-12-02 08:20:46 UTC  CROP  P48 P48_c01.jpg scan_box=332,2735,833,2805 size=700x98
2026-12-02 08:20:47 UTC  CROP  P50 P50_c01.jpg scan_box=61,2730,124,2801 size=621x700 on=G08
2026-12-02 08:21:30 UTC  CROP  P19 P19_c02.jpg scan_box=1054,1067,1326,1132 size=700x167
2026-12-02 08:21:31 UTC  CROP  P22 P22_c02.jpg scan_box=557,1193,651,1272 size=700x588
2026-12-02 08:21:31 UTC  CROP  P06 P06_c02.jpg scan_box=164,474,456,563 size=700x213
2026-12-02 08:21:31 UTC  CROP  P34 P34_c02.jpg scan_box=292,2162,360,2243 size=588x700
2026-12-02 08:22:30 UTC  READINGS  places=38 letters=75 seen_sha256=3294dd88109b80e92e6a737c013b9d2610c402c8259c056d35affd4d058f8e74
2026-12-02 08:24:15 UTC  CROP  P50 P50_c02.jpg scan_box=932,772,1552,944 size=700x194 on=G03
2026-12-02 08:24:15 UTC  CROP  X01 X01_c01.jpg scan_box=631,1190,980,1259 size=700x138 on=G04
2026-12-02 08:27:03 UTC  APPLY  places=38 changed=11 page_sha256=fdbe746e986862cd323ea8b009cede37bf660235aa55dfc8763f4a065cf86f1d answers_sha256=db681caf6d708dd35433ce8d1c5efcfbb3b41c375443d1c330793d9b4bd369c4 unknown_commands=0
2026-12-02 08:27:03 UTC  DONE  all conditions hold
2026-12-02 08:50:15 UTC  DONE  all conditions hold
```
