# How the run worked: Q161x2_05_161-2_050

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x2_05_161-2_050

Page: cote 161-2, scan 50. Written by tools/done.py from out/progress.log, 2026-12-02 08:49:37 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 35 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 43 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

35 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 5 |
| open | 15 |

| decided by | places |
|---|---|
| INK | 13 |
| PAGE | 3 |
| SKELETON | 4 |
| STROKE | 15 |

| confidence | places |
|---|---|
| high | 18 |
| low | 7 |
| medium | 10 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 23 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:16:03 UTC  PLACES  places=35 pictures=7 his=0 placed_by_map=41
2026-12-02 08:16:40 UTC  CROP  P01 P01_c01.jpg scan_box=360,25,653,117 size=700x220
2026-12-02 08:16:40 UTC  CROP  P03 P03_c01.jpg scan_box=1018,93,1074,169 size=516x700
2026-12-02 08:16:40 UTC  CROP  P04 P04_c01.jpg scan_box=1200,89,1343,155 size=700x323
2026-12-02 08:16:40 UTC  CROP  P05 P05_c01.jpg scan_box=802,140,1012,219 size=700x263
2026-12-02 08:16:40 UTC  CROP  P06 P06_c01.jpg scan_box=722,193,844,232 size=700x224
2026-12-02 08:16:40 UTC  CROP  P07 P07_c01.jpg scan_box=715,185,944,224 size=700x119
2026-12-02 08:16:41 UTC  CROP  P08 P08_c01.jpg scan_box=836,172,897,213 size=700x470
2026-12-02 08:16:41 UTC  CROP  P09 P09_c01.jpg scan_box=691,246,1006,299 size=700x118
2026-12-02 08:16:41 UTC  CROP  P10 P10_c01.jpg scan_box=212,365,459,424 size=700x167 on=G02
2026-12-02 08:16:41 UTC  CROP  P11 P11_c01.jpg scan_box=722,367,951,420 size=700x162
2026-12-02 08:16:41 UTC  CROP  P12 P12_c01.jpg scan_box=511,396,1366,457 size=700x50
2026-12-02 08:16:42 UTC  CROP  P13 P13_c01.jpg scan_box=380,499,456,559 size=700x553
2026-12-02 08:16:42 UTC  CROP  P16 P16_c01.jpg scan_box=1093,641,1183,695 size=700x420
2026-12-02 08:16:42 UTC  CROP  P17 P17_c01.jpg scan_box=478,719,579,777 size=700x402
2026-12-02 08:16:42 UTC  CROP  P18 P18_c01.jpg scan_box=961,721,1280,831 size=700x241
2026-12-02 08:16:42 UTC  CROP  P19 P19_c01.jpg scan_box=901,763,1106,825 size=700x212
2026-12-02 08:16:42 UTC  CROP  P21 P21_c01.jpg scan_box=380,1001,464,1052 size=700x425
2026-12-02 08:16:42 UTC  CROP  P22 P22_c01.jpg scan_box=299,1060,772,1123 size=700x93
2026-12-02 08:16:43 UTC  CROP  P23 P23_c01.jpg scan_box=903,1060,1011,1127 size=700x434
2026-12-02 08:16:43 UTC  CROP  P24 P24_c01.jpg scan_box=1019,1065,1109,1118 size=700x412
2026-12-02 08:16:43 UTC  CROP  P25 P25_c01.jpg scan_box=934,1104,982,1166 size=542x700
2026-12-02 08:16:43 UTC  CROP  P26 P26_c01.jpg scan_box=210,1215,337,1287 size=700x397
2026-12-02 08:16:43 UTC  CROP  P29 P29_c01.jpg scan_box=696,1330,939,1372 size=700x121
2026-12-02 08:16:43 UTC  CROP  P31 P31_c01.jpg scan_box=362,1402,606,1478 size=700x218
2026-12-02 08:16:43 UTC  CROP  P32 P32_c01.jpg scan_box=1029,1393,1195,1447 size=700x228
2026-12-02 08:16:44 UTC  CROP  P33 P33_c01.jpg scan_box=155,1494,325,1569 size=700x309
2026-12-02 08:16:44 UTC  CROP  P34 P34_c01.jpg scan_box=192,1630,509,1753 size=700x272
2026-12-02 08:16:44 UTC  CROP  P35 P35_c01.jpg scan_box=500,1497,643,1717 size=455x700
2026-12-02 08:16:44 UTC  CROP  P36 P36_c01.jpg scan_box=691,1472,1052,1582 size=700x213
2026-12-02 08:16:44 UTC  CROP  P36 P36_c02.jpg scan_box=1055,1450,1358,1643 size=700x446
2026-12-02 08:16:44 UTC  CROP  P37 P37_c01.jpg scan_box=788,1584,854,1642 size=700x615
2026-12-02 08:16:45 UTC  CROP  P38 P38_c01.jpg scan_box=900,1640,1069,1703 size=700x261
2026-12-02 08:16:45 UTC  CROP  P39 P39_c01.jpg scan_box=800,1686,1248,1729 size=700x67
2026-12-02 08:16:45 UTC  CROP  P40 P40_c01.jpg scan_box=924,1713,1010,1755 size=700x342
2026-12-02 08:16:45 UTC  CROP  P41 P41_c01.jpg scan_box=1187,1699,1291,1752 size=700x357
2026-12-02 08:16:45 UTC  CROP  P42 P42_c01.jpg scan_box=1279,1697,1337,1751 size=700x652
2026-12-02 08:17:15 UTC  CROP  P12 P12_c02.jpg scan_box=652,403,1033,459 size=700x103 on=G02
2026-12-02 08:17:15 UTC  CROP  P39 P39_c02.jpg scan_box=1061,1689,1224,1727 size=700x163 on=G07
2026-12-02 08:17:15 UTC  CROP  P40 P40_c02.jpg scan_box=1014,1715,1085,1754 size=700x385 on=G07
2026-12-02 08:17:53 UTC  CROP  P06 P06_c02.jpg scan_box=1154,137,1332,194 size=700x224
2026-12-02 08:17:53 UTC  CROP  P07 P07_c02.jpg scan_box=1265,134,1343,189 size=700x494
2026-12-02 08:17:53 UTC  CROP  P39 P39_c03.jpg scan_box=1056,1688,1110,1726 size=700x493
2026-12-02 08:17:53 UTC  CROP  P05 P05_c02.jpg scan_box=794,135,874,199 size=700x560
2026-12-02 08:18:44 UTC  READINGS  places=35 letters=70 seen_sha256=1771604ba0f59322b2fff67b8d4b5d1a3a5e3984ebda45a4817b24a31beff6c4
2026-12-02 08:21:46 UTC  APPLY  places=35 changed=12 page_sha256=846d664f8f3af72070f83333e4d75e111564b5d870fc295b8f42ce3f2dbff58a answers_sha256=9e462b482da3ad5e810c396db9bfe34d3f8d0debcca16b14fcf6f7381d4d3828 unknown_commands=0
2026-12-02 08:21:46 UTC  DONE  all conditions hold
2026-12-02 08:49:37 UTC  DONE  all conditions hold
```
