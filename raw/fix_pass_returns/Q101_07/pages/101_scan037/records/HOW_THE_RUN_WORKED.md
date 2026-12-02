# How the run worked: Q101_07_101_037

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q101_07_101_037

Page: cote 101, scan 37. Written by tools/done.py from out/progress.log, 2026-12-02 09:54:50 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 26 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 28 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

26 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 5 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 3 |
| PLAIN | 2 |
| SKELETON | 5 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 13 |
| low | 6 |
| medium | 7 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 18 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:09:50 UTC  PLACES  places=26 pictures=7 his=0 placed_by_map=44
2026-12-02 09:11:53 UTC  CROP  P01 P01_c01.jpg scan_box=425,16,786,115 size=700x192
2026-12-02 09:11:54 UTC  CROP  P03 P03_c01.jpg scan_box=1156,225,1339,271 size=700x176
2026-12-02 09:11:54 UTC  CROP  P04 P04_c01.jpg scan_box=1486,236,1693,300 size=700x216
2026-12-02 09:11:54 UTC  CROP  P05 P05_c01.jpg scan_box=411,250,866,324 size=700x114
2026-12-02 09:11:54 UTC  CROP  P07 P07_c01.jpg scan_box=1304,391,1390,435 size=700x358
2026-12-02 09:11:54 UTC  CROP  P09 P09_c01.jpg scan_box=203,590,683,722 size=700x192
2026-12-02 09:11:55 UTC  CROP  P10 P10_c01.jpg scan_box=881,679,959,735 size=700x503
2026-12-02 09:11:55 UTC  CROP  P13 P13_c01.jpg scan_box=1235,776,1535,837 size=700x142
2026-12-02 09:11:55 UTC  CROP  P16 P16_c01.jpg scan_box=1201,822,1522,881 size=700x129
2026-12-02 09:11:55 UTC  CROP  P17 P17_c01.jpg scan_box=501,850,808,917 size=700x153
2026-12-02 09:11:56 UTC  CROP  P21 P21_c01.jpg scan_box=513,940,652,1010 size=700x353
2026-12-02 09:11:56 UTC  CROP  P22 P22_c01.jpg scan_box=700,938,837,1004 size=700x337
2026-12-02 09:11:56 UTC  CROP  P24 P24_c01.jpg scan_box=326,1042,697,1131 size=700x168
2026-12-02 09:11:56 UTC  CROP  P27 P27_c01.jpg scan_box=604,1270,908,1315 size=700x104
2026-12-02 09:11:57 UTC  CROP  P28 P28_c01.jpg scan_box=1058,1209,1542,1270 size=700x88
2026-12-02 09:11:57 UTC  CROP  P30 P30_c01.jpg scan_box=1300,1455,1646,1528 size=700x148
2026-12-02 09:11:57 UTC  CROP  P34 P34_c01.jpg scan_box=222,1942,622,2005 size=700x110
2026-12-02 09:11:57 UTC  CROP  P36 P36_c01.jpg scan_box=526,2004,661,2078 size=700x384
2026-12-02 09:11:57 UTC  CROP  P38 P38_c01.jpg scan_box=1484,2018,1713,2115 size=700x297
2026-12-02 09:11:58 UTC  CROP  P40 P40_c01.jpg scan_box=554,2122,694,2186 size=700x320
2026-12-02 09:11:58 UTC  CROP  P41 P41_c01.jpg scan_box=657,2144,908,2198 size=700x151
2026-12-02 09:11:58 UTC  CROP  P42 P42_c01.jpg scan_box=909,2140,1272,2202 size=700x120
2026-12-02 09:11:58 UTC  CROP  P43 P43_c01.jpg scan_box=1458,2126,1717,2215 size=700x241
2026-12-02 09:11:58 UTC  CROP  P45 P45_c01.jpg scan_box=1611,731,1719,867 size=556x700 on=G02
2026-12-02 09:12:44 UTC  CROP  P03 P03_c02.jpg scan_box=1162,246,1344,291 size=700x173
2026-12-02 09:12:44 UTC  CROP  P08 P08_c01.jpg scan_box=1201,468,1303,523 size=700x377
2026-12-02 09:12:44 UTC  CROP  P09 P09_c02.jpg scan_box=456,662,629,725 size=700x255
2026-12-02 09:12:45 UTC  CROP  P32 P32_c01.jpg scan_box=856,1796,1085,1840 size=700x134
2026-12-02 09:13:52 UTC  READINGS  places=26 letters=52 seen_sha256=02ec3e364d3355262002a04e4746061f35b41dfe0f7cce17609aeb6023dbad6c
2026-12-02 09:15:06 UTC  CROP  P28 P28_c02.jpg scan_box=1214,1266,1521,1312 size=700x105
2026-12-02 09:15:07 UTC  CROP  P24 P24_c02.jpg scan_box=445,1092,674,1138 size=700x141
2026-12-02 09:15:22 UTC  CROP  P28 P28_c03.jpg scan_box=1468,1225,1551,1268 size=700x363
2026-12-02 09:17:52 UTC  APPLY  places=26 changed=8 page_sha256=95e1929be5be2171a9e29d650c325bb62f9076acdbe18d8bd98ea7dd89e77b69 answers_sha256=1d5fb58159e08fa1e8b34bf41d0933694e2f4b7487422ec590adb0527f9071d0 unknown_commands=0
2026-12-02 09:17:52 UTC  DONE  all conditions hold
2026-12-02 09:54:50 UTC  DONE  all conditions hold
```
