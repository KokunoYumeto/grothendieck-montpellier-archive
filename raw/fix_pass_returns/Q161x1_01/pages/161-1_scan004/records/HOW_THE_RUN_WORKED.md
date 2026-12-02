# How the run worked: Q161x1_01_161-1_004

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x1_01_161-1_004

Page: cote 161-1, scan 4. Written by tools/done.py from out/progress.log, 2026-12-02 09:01:11 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 40 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 44 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

40 places listed.

| by choice | places |
|---|---|
| a letter | 24 |
| mine | 4 |
| open | 12 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 4 |
| SENSE | 2 |
| SKELETON | 6 |
| STROKE | 20 |

| confidence | places |
|---|---|
| high | 27 |
| low | 6 |
| medium | 7 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 33 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:17:00 UTC  PLACES  places=40 pictures=7 his=0 placed_by_map=60
2026-12-02 08:19:10 UTC  CROP  P01 P01_c01.jpg scan_box=950,141,1171,219 size=700x247
2026-12-02 08:19:10 UTC  CROP  P03 P03_c01.jpg scan_box=700,296,780,340 size=700x385
2026-12-02 08:19:10 UTC  CROP  P04 P04_c01.jpg scan_box=960,278,1175,316 size=700x124
2026-12-02 08:19:10 UTC  CROP  P06 P06_c01.jpg scan_box=495,378,712,517 size=700x448
2026-12-02 08:19:10 UTC  CROP  P07 P07_c01.jpg scan_box=869,502,968,543 size=700x290
2026-12-02 08:19:11 UTC  CROP  P08 P08_c01.jpg scan_box=302,544,401,592 size=700x339
2026-12-02 08:19:11 UTC  CROP  P09 P09_c01.jpg scan_box=482,540,816,609 size=700x145
2026-12-02 08:19:11 UTC  CROP  P11 P11_c01.jpg scan_box=1122,539,1602,605 size=700x96
2026-12-02 08:19:11 UTC  CROP  P13 P13_c01.jpg scan_box=406,613,587,661 size=700x186
2026-12-02 08:19:11 UTC  CROP  P14 P14_c01.jpg scan_box=727,610,801,656 size=700x435
2026-12-02 08:19:11 UTC  CROP  P15 P15_c01.jpg scan_box=1094,592,1287,647 size=700x199
2026-12-02 08:19:12 UTC  CROP  P16 P16_c01.jpg scan_box=1490,584,1572,639 size=700x470
2026-12-02 08:19:12 UTC  CROP  P17 P17_c01.jpg scan_box=1130,646,1238,708 size=700x402
2026-12-02 08:19:12 UTC  CROP  P18 P18_c01.jpg scan_box=1274,651,1417,706 size=700x269
2026-12-02 08:19:12 UTC  CROP  P19 P19_c01.jpg scan_box=1558,637,1724,708 size=700x299 on=page.jpg
2026-12-02 08:19:12 UTC  CROP  P20 P20_c01.jpg scan_box=212,722,550,785 size=700x130
2026-12-02 08:19:12 UTC  CROP  P21 P21_c01.jpg scan_box=1378,750,1521,819 size=700x338 on=G03
2026-12-02 08:19:12 UTC  CROP  P24 P24_c01.jpg scan_box=618,1028,871,1099 size=700x196
2026-12-02 08:19:13 UTC  CROP  P25 P25_c01.jpg scan_box=309,1226,459,1314 size=700x411
2026-12-02 08:19:13 UTC  CROP  P27 P27_c01.jpg scan_box=636,1205,811,1289 size=700x336
2026-12-02 08:19:13 UTC  CROP  P29 P29_c01.jpg scan_box=1349,1185,1559,1256 size=700x237
2026-12-02 08:19:13 UTC  CROP  P30 P30_c01.jpg scan_box=1242,1387,1621,1461 size=700x137
2026-12-02 08:19:13 UTC  CROP  P31 P31_c01.jpg scan_box=242,1497,705,1569 size=700x109 on=G06
2026-12-02 08:19:13 UTC  CROP  P32 P32_c01.jpg scan_box=1115,1524,1650,1582 size=700x76
2026-12-02 08:19:14 UTC  CROP  P34 P34_c01.jpg scan_box=695,1585,1086,1689 size=700x186
2026-12-02 08:19:14 UTC  CROP  P37 P37_c01.jpg scan_box=266,1722,370,1775 size=700x357
2026-12-02 08:19:14 UTC  CROP  P38 P38_c01.jpg scan_box=1274,1730,1448,1855 size=700x503
2026-12-02 08:19:14 UTC  CROP  P41 P41_c01.jpg scan_box=506,1829,1110,1916 size=700x101
2026-12-02 08:19:14 UTC  CROP  P42 P42_c01.jpg scan_box=354,2007,418,2056 size=700x536
2026-12-02 08:19:15 UTC  CROP  P44 P44_c01.jpg scan_box=608,1985,666,2044 size=688x700
2026-12-02 08:19:15 UTC  CROP  P46 P46_c01.jpg scan_box=852,1975,919,2038 size=700x658
2026-12-02 08:19:15 UTC  CROP  P49 P49_c01.jpg scan_box=1375,1949,1705,2009 size=700x127
2026-12-02 08:19:15 UTC  CROP  P50 P50_c01.jpg scan_box=359,2060,413,2115 size=687x700
2026-12-02 08:19:15 UTC  CROP  P54 P54_c01.jpg scan_box=835,2015,1114,2090 size=700x188
2026-12-02 08:19:15 UTC  CROP  P55 P55_c01.jpg scan_box=995,2076,1033,2115 size=682x700
2026-12-02 08:19:15 UTC  CROP  P56 P56_c01.jpg scan_box=1025,2082,1081,2116 size=700x425
2026-12-02 08:19:16 UTC  CROP  P57 P57_c01.jpg scan_box=1035,2130,1084,2169 size=700x557
2026-12-02 08:19:16 UTC  CROP  P58 P58_c01.jpg scan_box=1076,2131,1128,2170 size=700x525
2026-12-02 08:19:16 UTC  CROP  P61 P61_c01.jpg scan_box=1240,2060,1312,2127 size=700x651
2026-12-02 08:19:16 UTC  CROP  P62 P62_c01.jpg scan_box=1563,2070,1713,2170 size=700x467
2026-12-02 08:25:31 UTC  CROP  P55 P55_c02.jpg scan_box=833,2076,879,2122 size=700x700
2026-12-02 08:25:32 UTC  CROP  P56 P56_c02.jpg scan_box=868,2076,939,2122 size=700x454
2026-12-02 08:25:32 UTC  CROP  P57 P57_c02.jpg scan_box=833,2125,883,2176 size=686x700
2026-12-02 08:25:32 UTC  CROP  P58 P58_c02.jpg scan_box=874,2124,954,2176 size=700x455
2026-12-02 08:27:12 UTC  READINGS  places=40 letters=80 seen_sha256=86ce5f88bdc9f99b66ea8aac2b3e10e93434bc5ba047e1b16d252639f16a63b9
2026-12-02 08:29:12 UTC  CROP  P24 P24_c02.jpg scan_box=943,1027,1108,1093 size=700x280
2026-12-02 08:29:12 UTC  CROP  P62 P62_c02.jpg scan_box=1449,2064,1528,2113 size=700x434
2026-12-02 08:31:40 UTC  APPLY  places=40 changed=7 page_sha256=2b7b61db96bd462ee3b855189640f0af8883666a2ed322e05f68d1cc8cb5efb2 answers_sha256=c3227cbf90e1a95878f386ff6dcffe8467fe8fe844bb61efbf7bb22154bca1e3 unknown_commands=0
2026-12-02 08:31:40 UTC  DONE  all conditions hold
2026-12-02 09:01:11 UTC  DONE  all conditions hold
```
