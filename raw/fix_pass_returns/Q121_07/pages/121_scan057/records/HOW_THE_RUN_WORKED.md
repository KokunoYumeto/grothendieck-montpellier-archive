# How the run worked: Q121_07_121_057

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q121_07_121_057

Page: cote 121, scan 57. Written by tools/done.py from out/progress.log, 2026-12-02 09:07:27 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 35 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 36 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

35 places listed.

| by choice | places |
|---|---|
| a letter | 16 |
| mine | 13 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 12 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 15 |

| confidence | places |
|---|---|
| high | 23 |
| low | 4 |
| medium | 8 |

Flags (out/flags.tsv): 6.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 18 |
| kept, on a close-up | 18 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:37:47 UTC  PLACES  places=35 pictures=6 his=0 placed_by_map=45
2026-12-02 08:38:56 UTC  CROP  P02 P02_c01.jpg scan_box=625,70,719,137 size=700x499
2026-12-02 08:38:57 UTC  CROP  P04 P04_c01.jpg scan_box=609,151,1175,236 size=700x105
2026-12-02 08:38:57 UTC  CROP  P04 P04_c02.jpg scan_box=205,245,607,323 size=700x136
2026-12-02 08:38:57 UTC  CROP  P05 P05_c01.jpg scan_box=255,304,626,400 size=700x181
2026-12-02 08:38:57 UTC  CROP  P05 P05_c02.jpg scan_box=1026,312,1585,403 size=700x114
2026-12-02 08:38:57 UTC  CROP  P07 P07_c01.jpg scan_box=1225,389,1467,466 size=700x223
2026-12-02 08:38:58 UTC  CROP  P08 P08_c01.jpg scan_box=562,469,951,541 size=700x130
2026-12-02 08:38:58 UTC  CROP  P10 P10_c01.jpg scan_box=980,558,1237,623 size=700x177
2026-12-02 08:38:58 UTC  CROP  P11 P11_c01.jpg scan_box=1211,532,1294,603 size=700x599
2026-12-02 08:38:58 UTC  CROP  P13 P13_c01.jpg scan_box=1143,628,1446,706 size=700x180
2026-12-02 08:38:59 UTC  CROP  P15 P15_c01.jpg scan_box=1235,695,1403,790 size=700x396
2026-12-02 08:38:59 UTC  CROP  P16 P16_c01.jpg scan_box=1409,710,1616,784 size=700x250
2026-12-02 08:38:59 UTC  CROP  P18 P18_c01.jpg scan_box=340,698,414,768 size=700x662 on=G02
2026-12-02 08:38:59 UTC  CROP  P22 P22_c01.jpg scan_box=640,1064,727,1148 size=700x676
2026-12-02 08:38:59 UTC  CROP  P23 P23_c01.jpg scan_box=1194,1053,1493,1134 size=700x190
2026-12-02 08:39:00 UTC  CROP  P24 P24_c01.jpg scan_box=1483,1055,1555,1133 size=646x700
2026-12-02 08:39:00 UTC  CROP  P25 P25_c01.jpg scan_box=361,1241,572,1297 size=700x186
2026-12-02 08:39:00 UTC  CROP  P26 P26_c01.jpg scan_box=276,1306,339,1398 size=479x700
2026-12-02 08:39:00 UTC  CROP  P27 P27_c01.jpg scan_box=432,1301,517,1404 size=578x700
2026-12-02 08:40:03 UTC  CROP  P06 P06_c01.jpg scan_box=307,397,499,455 size=700x211
2026-12-02 08:40:03 UTC  CROP  P19 P19_c01.jpg scan_box=342,983,530,1046 size=700x235
2026-12-02 08:40:03 UTC  CROP  P20 P20_c01.jpg scan_box=909,997,989,1040 size=700x376
2026-12-02 08:40:03 UTC  CROP  P28 P28_c01.jpg scan_box=518,1281,1224,1387 size=700x105
2026-12-02 08:40:03 UTC  CROP  P29 P29_c01.jpg scan_box=1272,1321,1426,1373 size=700x236
2026-12-02 08:40:04 UTC  CROP  P32 P32_c01.jpg scan_box=904,1723,1173,1783 size=700x156
2026-12-02 08:40:04 UTC  CROP  P33 P33_c01.jpg scan_box=1312,1714,1668,1793 size=700x155
2026-12-02 08:40:04 UTC  CROP  P34 P34_c01.jpg scan_box=289,1771,676,1824 size=700x96
2026-12-02 08:40:04 UTC  CROP  P35 P35_c01.jpg scan_box=992,1819,1311,1886 size=700x147
2026-12-02 08:40:04 UTC  CROP  P36 P36_c01.jpg scan_box=1371,1808,1676,1892 size=700x193
2026-12-02 08:40:05 UTC  CROP  P37 P37_c01.jpg scan_box=681,1895,1073,1977 size=700x146
2026-12-02 08:40:05 UTC  CROP  P38 P38_c01.jpg scan_box=303,2016,610,2091 size=700x171
2026-12-02 08:40:05 UTC  CROP  P39 P39_c01.jpg scan_box=793,2017,953,2079 size=700x271
2026-12-02 08:40:05 UTC  CROP  P41 P41_c01.jpg scan_box=375,2183,722,2345 size=700x327
2026-12-02 08:40:05 UTC  CROP  P42 P42_c01.jpg scan_box=782,2172,1093,2251 size=700x178
2026-12-02 08:40:05 UTC  CROP  P44 P44_c01.jpg scan_box=1210,2273,1373,2331 size=700x249
2026-12-02 08:40:06 UTC  CROP  P45 P45_c01.jpg scan_box=1395,2278,1539,2325 size=700x228
2026-12-02 08:41:12 UTC  READINGS  places=35 letters=70 seen_sha256=546470806df6de395ad80c11e9dc6c34b917154174079cc7044dedae5b03fcc7
2026-12-02 08:41:52 UTC  CROP  P30 P30_c01.jpg scan_box=279,1400,796,1510 size=700x149 on=G04
2026-12-02 08:41:52 UTC  CROP  X01 X01_c01.jpg scan_box=1221,941,1680,1061 size=700x183 on=page.jpg
2026-12-02 08:41:52 UTC  CROP  X02 X02_c01.jpg scan_box=1500,742,1676,810 size=700x270 on=page.jpg
2026-12-02 08:42:41 UTC  CROP  P14 P14_c01.jpg scan_box=1480,634,1680,726 size=700x322 on=page.jpg
2026-12-02 08:44:28 UTC  CROP  X03 X03_c01.jpg scan_box=1383,863,1645,938 size=700x200 on=G03
2026-12-02 08:44:52 UTC  CROP  X04 X04_c01.jpg scan_box=578,2109,765,2179 size=700x262 on=G06
2026-12-02 08:48:34 UTC  APPLY  places=35 changed=18 page_sha256=e51acb8a6fba53950e609ca8b41f3ee38be595a6117fd19a92bcea8938e3f5fd answers_sha256=1696bf664ba464338e779bf122961e42353970a95cb8d4e479f29540182f3524 unknown_commands=0
2026-12-02 08:48:34 UTC  DONE  all conditions hold
2026-12-02 09:07:27 UTC  DONE  all conditions hold
```
