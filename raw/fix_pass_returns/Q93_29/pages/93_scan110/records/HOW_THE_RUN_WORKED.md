# How the run worked: Q93_29_93_110

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_29_93_110

Page: cote 93, scan 110. Written by tools/done.py from out/progress.log, 2026-12-02 09:48:11 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 29 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 32 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

29 places listed.

| by choice | places |
|---|---|
| a letter | 20 |
| mine | 5 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 11 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 23 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 17 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:17:47 UTC  PLACES  places=29 pictures=7 his=0 placed_by_map=44
2026-12-02 09:19:30 UTC  CROP  P01 P01_c01.jpg scan_box=654,3,950,111 size=700x255 on=page.jpg
2026-12-02 09:19:30 UTC  CROP  P01 P01_c02.jpg scan_box=902,16,986,71 size=700x458
2026-12-02 09:19:30 UTC  CROP  P03 P03_c01.jpg scan_box=615,120,765,174 size=700x252
2026-12-02 09:19:30 UTC  CROP  P04 P04_c01.jpg scan_box=494,158,924,224 size=700x107
2026-12-02 09:19:30 UTC  CROP  P06 P06_c01.jpg scan_box=117,255,638,325 size=700x94
2026-12-02 09:19:30 UTC  CROP  P06 P06_c02.jpg scan_box=638,255,1278,306 size=700x56
2026-12-02 09:19:30 UTC  CROP  P07 P07_c01.jpg scan_box=1189,293,1342,342 size=700x224
2026-12-02 09:19:31 UTC  CROP  P08 P08_c01.jpg scan_box=231,481,635,548 size=700x116
2026-12-02 09:19:31 UTC  CROP  P09 P09_c01.jpg scan_box=653,481,922,549 size=700x177
2026-12-02 09:19:31 UTC  CROP  P10 P10_c01.jpg scan_box=990,590,1326,657 size=700x140
2026-12-02 09:19:31 UTC  CROP  P12 P12_c01.jpg scan_box=1246,631,1353,676 size=700x294
2026-12-02 09:19:31 UTC  CROP  P14 P14_c01.jpg scan_box=257,754,482,837 size=700x258
2026-12-02 09:19:31 UTC  CROP  P15 P15_c01.jpg scan_box=505,775,571,828 size=700x562
2026-12-02 09:19:31 UTC  CROP  P16 P16_c01.jpg scan_box=240,843,421,907 size=700x248
2026-12-02 09:19:32 UTC  CROP  P17 P17_c01.jpg scan_box=527,848,1004,919 size=700x104
2026-12-02 09:19:32 UTC  CROP  P20 P20_c01.jpg scan_box=1198,1064,1391,1134 size=700x254
2026-12-02 09:19:32 UTC  CROP  P21 P21_c01.jpg scan_box=235,1179,441,1272 size=700x316
2026-12-02 09:19:32 UTC  CROP  P23 P23_c01.jpg scan_box=237,1290,677,1376 size=700x137
2026-12-02 09:19:32 UTC  CROP  P23 P23_c02.jpg scan_box=705,1286,1132,1367 size=700x133
2026-12-02 09:19:32 UTC  CROP  P24 P24_c01.jpg scan_box=404,1379,542,1436 size=700x289
2026-12-02 09:19:33 UTC  CROP  P25 P25_c01.jpg scan_box=998,1371,1176,1450 size=700x311
2026-12-02 09:19:33 UTC  CROP  P27 P27_c01.jpg scan_box=753,1451,927,1506 size=700x221
2026-12-02 09:19:33 UTC  CROP  P28 P28_c01.jpg scan_box=1242,1448,1360,1502 size=700x320
2026-12-02 09:19:33 UTC  CROP  P32 P32_c01.jpg scan_box=531,1711,802,1792 size=700x209
2026-12-02 09:19:33 UTC  CROP  P33 P33_c01.jpg scan_box=282,1791,696,1867 size=700x129
2026-12-02 09:19:33 UTC  CROP  P34 P34_c01.jpg scan_box=873,1769,1008,1865 size=700x498
2026-12-02 09:19:33 UTC  CROP  P35 P35_c01.jpg scan_box=611,1876,931,1947 size=700x155
2026-12-02 09:19:34 UTC  CROP  P36 P36_c01.jpg scan_box=277,1937,513,2009 size=700x214
2026-12-02 09:19:34 UTC  CROP  P37 P37_c01.jpg scan_box=667,1931,819,1994 size=700x290
2026-12-02 09:19:34 UTC  CROP  P41 P41_c01.jpg scan_box=273,2074,765,2189 size=700x164 on=page.jpg
2026-12-02 09:19:34 UTC  CROP  P42 P42_c01.jpg scan_box=630,2096,705,2154 size=700x541
2026-12-02 09:19:34 UTC  CROP  P43 P43_c01.jpg scan_box=910,2105,1221,2156 size=700x115
2026-12-02 09:22:31 UTC  READINGS  places=29 letters=58 seen_sha256=320ba6b3b31a5c5600fe593b3cc52563df3ce30b920834177d9ca3e5cb1a4810
2026-12-02 09:26:15 UTC  CROP  P21 P21_c02.jpg scan_box=1301,1138,1488,1218 size=700x299 on=G04
2026-12-02 09:28:32 UTC  CROP  X01 X01_c01.jpg scan_box=830,1710,980,1789 size=700x369 on=G06
2026-12-02 09:31:11 UTC  APPLY  places=29 changed=13 page_sha256=07192c0f7008e71e31afde8bd1a7252959c99173b72be442b9e1e06633d0fb2d answers_sha256=93f688c0d802312525c0314de3bdb8dbe060ff89fa2627fa53c1b933b0ce7b24 unknown_commands=0
2026-12-02 09:31:11 UTC  DONE  all conditions hold
2026-12-02 09:48:11 UTC  DONE  all conditions hold
```
