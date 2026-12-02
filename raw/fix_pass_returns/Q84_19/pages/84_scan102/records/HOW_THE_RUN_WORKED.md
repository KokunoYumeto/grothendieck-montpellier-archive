# How the run worked: Q84_19_84_102

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q84_19_84_102

Page: cote 84, scan 102. Written by tools/done.py from out/progress.log, 2026-12-02 12:17:45 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 9 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 5 |
| SENSE | 2 |
| SKELETON | 6 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 14 |
| low | 4 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:32:53 UTC  PLACES  places=21 pictures=5 his=0 placed_by_map=30
2026-12-02 11:34:27 UTC  CROP  P01 P01_c01.jpg scan_box=414,30,532,159 size=640x700
2026-12-02 11:34:28 UTC  CROP  P01 P01_c02.jpg scan_box=681,25,780,149 size=559x700
2026-12-02 11:34:28 UTC  CROP  P02 P02_c01.jpg scan_box=295,188,525,269 size=700x247
2026-12-02 11:34:28 UTC  CROP  P03 P03_c01.jpg scan_box=942,151,1062,261 size=700x642
2026-12-02 11:34:28 UTC  CROP  P04 P04_c01.jpg scan_box=647,225,921,354 size=700x330
2026-12-02 11:34:28 UTC  CROP  P04 P04_c02.jpg scan_box=1312,210,1635,339 size=700x280
2026-12-02 11:34:28 UTC  CROP  P06 P06_c01.jpg scan_box=1097,355,1356,471 size=700x314
2026-12-02 11:34:28 UTC  CROP  P10 P10_c01.jpg scan_box=903,733,1134,834 size=700x306
2026-12-02 11:34:29 UTC  CROP  P11 P11_c01.jpg scan_box=483,947,761,1028 size=700x204
2026-12-02 11:34:29 UTC  CROP  P12 P12_c01.jpg scan_box=1066,925,1239,991 size=700x267
2026-12-02 11:34:29 UTC  CROP  P13 P13_c01.jpg scan_box=494,1022,739,1125 size=700x294
2026-12-02 11:34:29 UTC  CROP  P16 P16_c01.jpg scan_box=257,1287,600,1373 size=700x176
2026-12-02 11:34:29 UTC  CROP  P17 P17_c01.jpg scan_box=573,1350,755,1460 size=700x423
2026-12-02 11:34:29 UTC  CROP  P17 P17_c02.jpg scan_box=959,1333,1130,1444 size=700x454
2026-12-02 11:34:30 UTC  CROP  P19 P19_c01.jpg scan_box=757,1577,973,1655 size=700x253
2026-12-02 11:34:30 UTC  CROP  P20 P20_c01.jpg scan_box=390,1673,475,1747 size=700x609
2026-12-02 11:34:30 UTC  CROP  P21 P21_c01.jpg scan_box=751,1650,1018,1721 size=700x186
2026-12-02 11:34:30 UTC  CROP  P22 P22_c01.jpg scan_box=232,1791,327,1856 size=700x479
2026-12-02 11:34:30 UTC  CROP  P23 P23_c01.jpg scan_box=1456,1671,1663,1780 size=700x369
2026-12-02 11:34:30 UTC  CROP  P24 P24_c01.jpg scan_box=237,1856,789,1974 size=700x150
2026-12-02 11:34:31 UTC  CROP  P25 P25_c01.jpg scan_box=1432,1801,1659,1890 size=700x274
2026-12-02 11:34:31 UTC  CROP  P26 P26_c01.jpg scan_box=500,1893,1077,2037 size=700x175
2026-12-02 11:34:31 UTC  CROP  P29 P29_c01.jpg scan_box=1321,2017,1667,2121 size=700x210
2026-12-02 11:34:31 UTC  CROP  P30 P30_c01.jpg scan_box=1374,2222,1503,2297 size=700x407
2026-12-02 11:36:26 UTC  READINGS  places=21 letters=39 seen_sha256=263044ba770971977ba03a19fb61200cb307813b7d54df6e40294fe985a60598
2026-12-02 11:38:47 UTC  CROP  P16 P16_c02.jpg scan_box=1154,1132,1345,1209 size=700x282
2026-12-02 11:40:46 UTC  APPLY  places=21 changed=13 page_sha256=aece4b2354aab91f9b786f28f13610ea40649deb57c88b4baa46b61854aaf077 answers_sha256=e103b5e6cf03d4f3f9cbca737c1ff978f3f7aa02a1e509e613b62bc6ea90cbba unknown_commands=0
2026-12-02 11:40:46 UTC  DONE  all conditions hold
2026-12-02 12:17:45 UTC  DONE  all conditions hold
```
