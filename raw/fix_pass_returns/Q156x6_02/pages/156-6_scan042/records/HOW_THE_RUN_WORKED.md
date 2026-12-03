# How the run worked: Q156x6_02_156-6_042

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x6_02_156-6_042

Page: cote 156-6, scan 42. Written by tools/done.py from out/progress.log, 2026-12-03 12:15:53 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 28 place pictures, 3 `_his` pictures |
| step 2, cut with crop.py | 32 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

28 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 12 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 7 |
| PLAIN | 1 |
| SENSE | 3 |
| SKELETON | 4 |
| STROKE | 13 |

| confidence | places |
|---|---|
| high | 16 |
| low | 5 |
| medium | 7 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 18 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:08:34 UTC  PLACES  places=28 pictures=6 his=3 placed_by_map=30
2026-12-03 12:10:09 UTC  CROP  P01 P01_c01.jpg scan_box=694,31,866,107 size=700x309
2026-12-03 12:10:09 UTC  CROP  P02 P02_c01.jpg scan_box=291,211,712,279 size=700x113
2026-12-03 12:10:09 UTC  CROP  P03 P03_c01.jpg scan_box=1185,246,1282,348 size=666x700
2026-12-03 12:10:10 UTC  CROP  P04 P04_c01.jpg scan_box=290,371,451,436 size=700x283
2026-12-03 12:10:10 UTC  CROP  P06 P06_c01.jpg scan_box=1225,430,1412,497 size=700x251
2026-12-03 12:10:10 UTC  CROP  P07 P07_c01.jpg scan_box=513,478,850,585 size=700x222
2026-12-03 12:10:10 UTC  CROP  P08 P08_c01.jpg scan_box=303,605,709,724 size=700x205
2026-12-03 12:10:10 UTC  CROP  P09 P09_c01.jpg scan_box=559,719,940,827 size=700x198
2026-12-03 12:10:10 UTC  CROP  P09 P09_c02.jpg scan_box=692,839,979,951 size=700x273
2026-12-03 12:10:11 UTC  CROP  P10 P10_c01.jpg scan_box=1030,928,1594,1019 size=700x113
2026-12-03 12:10:11 UTC  CROP  P11 P11_c01.jpg scan_box=543,1054,823,1133 size=700x198
2026-12-03 12:10:11 UTC  CROP  P12 P12_c01.jpg scan_box=1448,984,1577,1085 size=700x548
2026-12-03 12:10:11 UTC  CROP  P13 P13_c01.jpg scan_box=757,1115,1086,1241 size=700x268
2026-12-03 12:10:11 UTC  CROP  P15 P15_c01.jpg scan_box=397,1261,482,1341 size=700x659
2026-12-03 12:10:11 UTC  CROP  P16 P16_c01.jpg scan_box=567,1264,731,1330 size=700x282
2026-12-03 12:10:11 UTC  CROP  P17 P17_c01.jpg scan_box=1240,1227,1601,1325 size=700x190
2026-12-03 12:10:12 UTC  CROP  P18 P18_c01.jpg scan_box=466,1542,958,1649 size=700x152
2026-12-03 12:10:12 UTC  CROP  P19 P19_c01.jpg scan_box=1357,1473,1628,1598 size=700x323
2026-12-03 12:10:12 UTC  CROP  P21 P21_c01.jpg scan_box=286,1822,447,1928 size=700x461
2026-12-03 12:10:12 UTC  CROP  P22 P22_c01.jpg scan_box=703,1811,827,1901 size=700x508
2026-12-03 12:10:12 UTC  CROP  P23 P23_c01.jpg scan_box=1100,1872,1594,1940 size=700x96
2026-12-03 12:10:12 UTC  CROP  P24 P24_c01.jpg scan_box=284,1971,514,2077 size=700x323
2026-12-03 12:10:13 UTC  CROP  P25 P25_c01.jpg scan_box=302,2073,454,2156 size=700x382
2026-12-03 12:10:13 UTC  CROP  P26 P26_c01.jpg scan_box=1242,2034,1387,2103 size=700x333
2026-12-03 12:10:13 UTC  CROP  P27 P27_c01.jpg scan_box=357,2107,765,2187 size=700x137
2026-12-03 12:10:13 UTC  CROP  P28 P28_c01.jpg scan_box=834,2140,900,2204 size=700x679
2026-12-03 12:10:13 UTC  CROP  P29 P29_c01.jpg scan_box=1054,2112,1206,2187 size=700x345
2026-12-03 12:10:13 UTC  CROP  P30 P30_c01.jpg scan_box=1240,2105,1386,2189 size=700x403
2026-12-03 12:10:13 UTC  CROP  P31 P31_c01.jpg scan_box=32,782,393,1027 size=700x475
2026-12-03 12:10:14 UTC  CROP  P31 P31_c02.jpg scan_box=197,812,521,1079 size=700x577
2026-12-03 12:11:32 UTC  CROP  P26 P26_c02.jpg scan_box=662,2050,838,2116 size=700x262
2026-12-03 12:11:32 UTC  CROP  P31 P31_c03.jpg scan_box=407,777,570,916 size=700x597 on=G02
2026-12-03 12:12:25 UTC  READINGS  places=28 letters=51 seen_sha256=d340d4df3740c8447f112c49cf8eb18545cfa4f69931c8cf67aa3d715d246fef
2026-12-03 12:15:53 UTC  APPLY  places=28 changed=18 page_sha256=d937857dc85628b30933be27692f2dcf078cc798be8888bb172a745082e6ceef answers_sha256=a363266887acd63f4f346a842ae7bbc0c47b7962297a9b279b44d8421c47de8b unknown_commands=0
2026-12-03 12:15:53 UTC  DONE  all conditions hold
```
