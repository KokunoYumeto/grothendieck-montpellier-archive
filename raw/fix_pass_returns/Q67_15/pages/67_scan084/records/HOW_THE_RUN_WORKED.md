# How the run worked: Q67_15_67_084

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q67_15_67_084

Page: cote 67, scan 84. Written by tools/done.py from out/progress.log, 2026-12-02 12:07:32 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 34 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 37 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

34 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 11 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 5 |
| SENSE | 2 |
| SKELETON | 10 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 26 |
| low | 2 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 23 |
| kept, on a close-up | 15 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:32:02 UTC  PLACES  places=34 pictures=8 his=0 placed_by_map=39
2026-12-02 11:33:34 UTC  CROP  P01 P01_c01.jpg scan_box=385,71,609,139 size=700x212
2026-12-02 11:33:34 UTC  CROP  P02 P02_c01.jpg scan_box=632,68,762,143 size=700x404
2026-12-02 11:33:34 UTC  CROP  P04 P04_c01.jpg scan_box=342,259,705,354 size=700x183
2026-12-02 11:33:34 UTC  CROP  P04 P04_c02.jpg scan_box=1574,253,1843,350 size=700x252
2026-12-02 11:33:34 UTC  CROP  P05 P05_c01.jpg scan_box=344,356,701,443 size=700x171
2026-12-02 11:33:35 UTC  CROP  P07 P07_c01.jpg scan_box=333,540,790,630 size=700x138
2026-12-02 11:33:35 UTC  CROP  P08 P08_c01.jpg scan_box=1195,544,1458,626 size=700x218
2026-12-02 11:33:35 UTC  CROP  P11 P11_c01.jpg scan_box=767,754,907,816 size=700x310
2026-12-02 11:33:35 UTC  CROP  P13 P13_c01.jpg scan_box=1270,1103,1577,1177 size=700x169
2026-12-02 11:33:35 UTC  CROP  P14 P14_c01.jpg scan_box=1039,1235,1277,1350 size=700x338
2026-12-02 11:33:36 UTC  CROP  P15 P15_c01.jpg scan_box=1524,1204,1701,1321 size=700x463
2026-12-02 11:33:36 UTC  CROP  P16 P16_c01.jpg scan_box=1433,1342,1763,1439 size=700x206
2026-12-02 11:33:36 UTC  CROP  P17 P17_c01.jpg scan_box=1834,1339,2139,1414 size=700x172
2026-12-02 11:33:36 UTC  CROP  P19 P19_c01.jpg scan_box=323,1590,919,1678 size=700x103
2026-12-02 11:33:36 UTC  CROP  P20 P20_c01.jpg scan_box=1093,1523,1257,1635 size=700x478
2026-12-02 11:33:36 UTC  CROP  P21 P21_c01.jpg scan_box=1583,1550,1728,1641 size=700x439
2026-12-02 11:33:37 UTC  CROP  P23 P23_c01.jpg scan_box=680,1683,967,1969 size=700x698
2026-12-02 11:33:37 UTC  CROP  P23 P23_c02.jpg scan_box=1357,1837,1569,1948 size=700x367
2026-12-02 11:33:37 UTC  CROP  P24 P24_c01.jpg scan_box=457,2042,866,2152 size=700x188
2026-12-02 11:33:37 UTC  CROP  P25 P25_c01.jpg scan_box=1179,2019,1305,2103 size=700x467
2026-12-02 11:34:28 UTC  CROP  P28 P28_c01.jpg scan_box=776,2193,880,2350 size=464x700
2026-12-02 11:34:28 UTC  CROP  P29 P29_c01.jpg scan_box=1168,2231,1285,2325 size=700x562
2026-12-02 11:34:28 UTC  CROP  P30 P30_c01.jpg scan_box=1580,2158,1854,2284 size=700x322
2026-12-02 11:34:28 UTC  CROP  P31 P31_c01.jpg scan_box=714,2322,1043,2419 size=700x206
2026-12-02 11:34:28 UTC  CROP  P32 P32_c01.jpg scan_box=1042,2306,1184,2432 size=700x621
2026-12-02 11:34:28 UTC  CROP  P33 P33_c01.jpg scan_box=1350,2311,1571,2400 size=700x282
2026-12-02 11:34:29 UTC  CROP  P34 P34_c01.jpg scan_box=1229,2404,1464,2498 size=700x280
2026-12-02 11:34:29 UTC  CROP  P35 P35_c01.jpg scan_box=1361,2340,1928,2437 size=700x120
2026-12-02 11:34:29 UTC  CROP  P36 P36_c01.jpg scan_box=1692,2383,2048,2479 size=700x189
2026-12-02 11:34:29 UTC  CROP  P37 P37_c01.jpg scan_box=795,2484,1231,2699 size=700x345
2026-12-02 11:34:29 UTC  CROP  P37 P37_c02.jpg scan_box=1323,2643,1673,2741 size=700x196 on=G07
2026-12-02 11:34:29 UTC  CROP  P38 P38_c01.jpg scan_box=1271,2823,1595,2905 size=700x177 on=G07
2026-12-02 11:34:30 UTC  CROP  P39 P39_c01.jpg scan_box=1885,2785,2200,2882 size=700x216
2026-12-02 11:34:30 UTC  CROP  P40 P40_c01.jpg scan_box=20,1180,473,1518 size=700x522 on=page.jpg
2026-12-02 11:34:30 UTC  CROP  P42 P42_c01.jpg scan_box=15,2152,400,2532 size=700x691 on=page.jpg
2026-12-02 11:35:40 UTC  CROP  P13 P13_c02.jpg scan_box=1390,1013,1979,1106 size=700x111
2026-12-02 11:35:40 UTC  CROP  P37 P37_c03.jpg scan_box=1318,2517,1657,2784 size=700x551 on=G06
2026-12-02 11:36:53 UTC  READINGS  places=34 letters=63 seen_sha256=fe2a5dff08a40665036c0640383ada68e2186f0d215d329e0f89765f16e0ab4b
2026-12-02 11:38:28 UTC  CROP  P41 P41_c01.jpg scan_box=20,1222,322,1503 size=700x651 on=page.jpg
2026-12-02 11:38:28 UTC  CROP  X01 X01_c01.jpg scan_box=1638,1245,2224,1330 size=700x102 on=G03
2026-12-02 11:40:02 UTC  CROP  X02 X02_c01.jpg scan_box=931,2036,1167,2112 size=700x225 on=G05
2026-12-02 11:40:02 UTC  CROP  X03 X03_c01.jpg scan_box=1308,2130,1540,2204 size=700x223 on=G05
2026-12-02 11:43:27 UTC  CROP  X04 X04_c01.jpg scan_box=335,853,476,932 size=700x392 on=G02
2026-12-02 11:43:27 UTC  CROP  X05 X05_c01.jpg scan_box=745,928,894,1004 size=700x357 on=G02
2026-12-02 11:45:45 UTC  APPLY-STOPPED  out/extra.tsv, row 2: that stretch lies inside a place of out/places.tsv; decide it in its row there.
2026-12-02 11:46:37 UTC  APPLY  places=34 changed=23 page_sha256=33a2f9c8a61e5e01346c3b89cfc6b8d5b7e9006980feecf067915a89ba1327d0 answers_sha256=6435fb6bb5d0a16bd603e90e2a47162fa2d98256ad2f4c6db8f3ed3edbe7b03c unknown_commands=0
2026-12-02 11:46:37 UTC  DONE  all conditions hold
2026-12-02 12:07:32 UTC  DONE  all conditions hold
```
