# How the run worked: Q161x2_13_161-2_103

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x2_13_161-2_103

Page: cote 161-2, scan 103. Written by tools/done.py from out/progress.log, 2026-12-02 09:04:24 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 34 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 35 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

34 places listed.

| by choice | places |
|---|---|
| a letter | 20 |
| mine | 8 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 5 |
| SENSE | 2 |
| SKELETON | 8 |
| STROKE | 14 |

| confidence | places |
|---|---|
| high | 27 |
| low | 5 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 19 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:10:37 UTC  PLACES  places=34 pictures=6 his=0 placed_by_map=45
2026-12-02 08:12:32 UTC  CROP  P03 P03_c01.jpg scan_box=1339,180,1411,254 size=681x700
2026-12-02 08:12:33 UTC  CROP  P05 P05_c01.jpg scan_box=292,318,424,401 size=700x440
2026-12-02 08:12:33 UTC  CROP  P10 P10_c01.jpg scan_box=1342,396,1571,461 size=700x199
2026-12-02 08:12:33 UTC  CROP  P12 P12_c01.jpg scan_box=1174,724,1532,822 size=700x192
2026-12-02 08:12:33 UTC  CROP  P16 P16_c01.jpg scan_box=1519,868,1616,944 size=700x548
2026-12-02 08:12:33 UTC  CROP  P17 P17_c01.jpg scan_box=740,944,808,1024 size=595x700
2026-12-02 08:12:33 UTC  CROP  P18 P18_c01.jpg scan_box=1098,945,1365,1024 size=700x207
2026-12-02 08:12:33 UTC  CROP  P19 P19_c01.jpg scan_box=482,1011,644,1093 size=700x354
2026-12-02 08:12:33 UTC  CROP  P21 P21_c01.jpg scan_box=1511,1005,1566,1087 size=470x700
2026-12-02 08:12:34 UTC  CROP  P22 P22_c01.jpg scan_box=670,1091,834,1171 size=700x341
2026-12-02 08:12:34 UTC  CROP  P23 P23_c01.jpg scan_box=1183,1245,1341,1305 size=700x266
2026-12-02 08:12:34 UTC  CROP  P24 P24_c01.jpg scan_box=859,1366,994,1433 size=700x347
2026-12-02 08:12:34 UTC  CROP  P25 P25_c01.jpg scan_box=861,1492,1021,1571 size=700x346
2026-12-02 08:12:34 UTC  CROP  P27 P27_c01.jpg scan_box=410,1569,860,1645 size=700x118
2026-12-02 08:12:34 UTC  CROP  P47 P47_c01.jpg scan_box=19,819,352,1505 size=340x700 on=page.jpg
2026-12-02 08:12:34 UTC  CROP  P48 P48_c01.jpg scan_box=1334,1351,1674,1505 size=700x317 on=G04
2026-12-02 08:13:00 UTC  CROP  P29 P29_c01.jpg scan_box=542,1710,817,1839 size=700x328
2026-12-02 08:13:00 UTC  CROP  P29 P29_c02.jpg scan_box=1368,1691,1669,1837 size=700x340
2026-12-02 08:13:00 UTC  CROP  P30 P30_c01.jpg scan_box=364,1851,481,1928 size=700x461
2026-12-02 08:13:01 UTC  CROP  P31 P31_c01.jpg scan_box=817,1849,887,1918 size=700x690
2026-12-02 08:13:01 UTC  CROP  P36 P36_c01.jpg scan_box=1215,1910,1286,1967 size=700x562
2026-12-02 08:13:01 UTC  CROP  P37 P37_c01.jpg scan_box=1141,1931,1238,1979 size=700x346
2026-12-02 08:13:01 UTC  CROP  P38 P38_c01.jpg scan_box=1077,1961,1248,2059 size=700x401
2026-12-02 08:13:01 UTC  CROP  P41 P41_c01.jpg scan_box=863,2102,940,2153 size=700x464
2026-12-02 08:13:01 UTC  CROP  P42 P42_c01.jpg scan_box=1222,2096,1315,2149 size=700x399
2026-12-02 08:13:01 UTC  CROP  P43 P43_c01.jpg scan_box=1314,2097,1442,2151 size=700x295
2026-12-02 08:13:02 UTC  CROP  P44 P44_c01.jpg scan_box=1202,2143,1261,2200 size=700x676
2026-12-02 08:13:02 UTC  CROP  P45 P45_c01.jpg scan_box=728,2141,891,2204 size=700x271
2026-12-02 08:13:02 UTC  CROP  P45 P45_c02.jpg scan_box=905,2134,1111,2200 size=700x224
2026-12-02 08:13:35 UTC  CROP  P17 P17_c02.jpg scan_box=636,942,738,1035 size=700x638
2026-12-02 08:13:35 UTC  CROP  P44 P44_c02.jpg scan_box=1372,2103,1452,2205 size=549x700
2026-12-02 08:13:35 UTC  CROP  P45 P45_c03.jpg scan_box=1077,2128,1124,2197 size=477x700
2026-12-02 08:13:35 UTC  CROP  P04 P04_c01.jpg scan_box=729,255,932,331 size=700x262
2026-12-02 08:13:35 UTC  CROP  P07 P07_c01.jpg scan_box=1159,329,1548,394 size=700x117
2026-12-02 08:13:35 UTC  CROP  P29 P29_c03.jpg scan_box=928,1725,1343,1835 size=700x186
2026-12-02 08:15:07 UTC  READINGS  places=34 letters=68 seen_sha256=3adf651dce539490030fab415063a2b620b9251081a9b57aa2096f46c46c87aa
2026-12-02 08:16:25 UTC  CROP  P45 P45_c04.jpg scan_box=521,2141,606,2197 size=700x461
2026-12-02 08:16:25 UTC  CROP  P44 P44_c03.jpg scan_box=1211,2095,1438,2188 size=700x287
2026-12-02 08:16:25 UTC  CROP  P47 P47_c02.jpg scan_box=30,843,329,1242 size=525x700 on=page.jpg
2026-12-02 08:16:25 UTC  CROP  X01 X01_c01.jpg scan_box=411,1925,701,2035 size=700x266 on=G06
2026-12-02 08:16:26 UTC  CROP  P33 P33_c01.jpg scan_box=538,1911,633,1964 size=700x391
2026-12-02 08:16:26 UTC  CROP  P09 P09_c01.jpg scan_box=927,402,1099,465 size=700x256
2026-12-02 08:25:34 UTC  APPLY  places=34 changed=13 page_sha256=155ac2bdb7012bd7137f586a5df61bd98b21d8e96d3a8b5e14e18ca9909b9872 answers_sha256=bfafc2da6b8e8126417f962f2468bf6de85492582a08183a19625fddc7834090 unknown_commands=0
2026-12-02 08:25:35 UTC  DONE  all conditions hold
2026-12-02 08:53:08 UTC  APPLY  places=34 changed=13 page_sha256=ba2438b0467fac575a241144bbf28892304591075bb4bba7c596d87fdd4c68e1 answers_sha256=d5027b2f0b519b00fc0f3be8bfc7445dff4c124d30c8e701f6ca887bb96a7d67 unknown_commands=0
2026-12-02 08:53:08 UTC  DONE  all conditions hold
2026-12-02 09:04:24 UTC  DONE  all conditions hold
```
