# How the run worked: P79_15_79_197

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_15_79_197

Page: cote 79, scan 197. Written by tools/done.py from out/progress.log, 2026-12-02 08:39:28 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 24 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 28 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

24 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 7 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 5 |
| SKELETON | 3 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 11 |
| low | 4 |
| medium | 9 |

Flags (out/flags.tsv): 6.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 8 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:27:45 UTC  PLACES  places=24 pictures=3 his=0 placed_by_map=33
2026-12-02 08:29:27 UTC  CROP  P02 P02_c01.jpg scan_box=1604,51,1672,131 size=595x700
2026-12-02 08:29:27 UTC  CROP  P03 P03_c01.jpg scan_box=537,160,775,233 size=700x215
2026-12-02 08:29:28 UTC  CROP  P06 P06_c01.jpg scan_box=282,443,442,564 size=700x529
2026-12-02 08:29:28 UTC  CROP  P08 P08_c01.jpg scan_box=839,496,1165,659 size=700x350
2026-12-02 08:29:28 UTC  CROP  P08 P08_c02.jpg scan_box=1168,548,1361,657 size=700x395
2026-12-02 08:29:28 UTC  CROP  P09 P09_c01.jpg scan_box=284,682,496,797 size=700x380
2026-12-02 08:29:28 UTC  CROP  P11 P11_c01.jpg scan_box=290,885,673,986 size=700x185 on=G01
2026-12-02 08:29:28 UTC  CROP  P12 P12_c01.jpg scan_box=305,931,677,1089 size=700x297
2026-12-02 08:29:28 UTC  CROP  P14 P14_c01.jpg scan_box=998,988,1602,1110 size=700x141
2026-12-02 08:29:29 UTC  CROP  P15 P15_c01.jpg scan_box=298,1158,730,1285 size=700x206
2026-12-02 08:29:29 UTC  CROP  P17 P17_c01.jpg scan_box=1370,1082,1668,1190 size=700x254
2026-12-02 08:29:29 UTC  CROP  P18 P18_c01.jpg scan_box=900,1184,1320,1319 size=700x225
2026-12-02 08:29:29 UTC  CROP  P19 P19_c01.jpg scan_box=786,1318,1389,1480 size=700x188
2026-12-02 08:29:29 UTC  CROP  P21 P21_c01.jpg scan_box=1416,1403,1599,1490 size=700x333
2026-12-02 08:29:29 UTC  CROP  P22 P22_c01.jpg scan_box=644,1553,790,1644 size=700x436
2026-12-02 08:29:30 UTC  CROP  P22 P22_c02.jpg scan_box=803,1540,1207,1649 size=700x189
2026-12-02 08:29:30 UTC  CROP  P23 P23_c01.jpg scan_box=615,1655,961,1761 size=700x214
2026-12-02 08:29:30 UTC  CROP  P24 P24_c01.jpg scan_box=1161,1613,1390,1732 size=700x364
2026-12-02 08:29:30 UTC  CROP  P24 P24_c02.jpg scan_box=1391,1602,1665,1723 size=700x309
2026-12-02 08:29:30 UTC  CROP  P28 P28_c01.jpg scan_box=1154,1821,1261,1933 size=669x700
2026-12-02 08:29:31 UTC  CROP  P30 P30_c01.jpg scan_box=593,1962,1398,2088 size=700x110
2026-12-02 08:29:31 UTC  CROP  P31 P31_c01.jpg scan_box=1030,2004,1414,2130 size=700x230
2026-12-02 08:29:31 UTC  CROP  P32 P32_c01.jpg scan_box=1393,1997,1651,2098 size=700x274
2026-12-02 08:29:31 UTC  CROP  P33 P33_c01.jpg scan_box=325,2177,866,2301 size=700x160
2026-12-02 08:29:31 UTC  CROP  P34 P34_c01.jpg scan_box=27,295,419,679 size=700x686
2026-12-02 08:29:31 UTC  CROP  P34 P34_c02.jpg scan_box=0,658,467,1010 size=700x528
2026-12-02 08:29:31 UTC  CROP  P34 P34_c03.jpg scan_box=0,989,463,1457 size=693x700
2026-12-02 08:29:32 UTC  CROP  P34 P34_c04.jpg scan_box=0,1436,343,1880 size=541x700
2026-12-02 08:31:38 UTC  READINGS  places=24 letters=45 seen_sha256=c9fb4f00ae98838075bebd4731fc679e6848eaef9d01f5c64019893666fd114f
2026-12-02 08:32:46 UTC  CROP  P15 P15_c02.jpg scan_box=752,1122,938,1236 size=700x429
2026-12-02 08:32:46 UTC  CROP  P31 P31_c02.jpg scan_box=1323,2004,1434,2123 size=653x700
2026-12-02 08:35:20 UTC  READINGS  places=24 letters=45 seen_sha256=e766d1fff990464a9160d3722522706d7fc6663c3d5829dc82e8901478cee60b
2026-12-02 08:37:28 UTC  APPLY  places=24 changed=14 page_sha256=60ccca08f5bee8ab881d358632857dd08b9586624e76c670a93bf15745080056 answers_sha256=da7c0aa8d085bdeb0c4ff639edb51b6232424dcef36f333dde298b79361722e4 unknown_commands=0
2026-12-02 08:37:28 UTC  DONE  all conditions hold
2026-12-02 08:39:28 UTC  DONE  all conditions hold
```
