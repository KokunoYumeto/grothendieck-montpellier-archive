# How the run worked: Q161x2_11_161-2_093

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x2_11_161-2_093

Page: cote 161-2, scan 93. Written by tools/done.py from out/progress.log, 2026-12-02 08:55:46 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 32 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 31 |
| steps 3 and 4, cut with crop.py | 7 |
| crops refused (the page's crops used up) | 0 |

## Places

32 places listed.

| by choice | places |
|---|---|
| a letter | 20 |
| mine | 5 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 8 |
| STROKE | 13 |

| confidence | places |
|---|---|
| high | 25 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 18 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:20:07 UTC  PLACES  places=32 pictures=8 his=0 placed_by_map=32
2026-12-02 08:21:07 UTC  CROP  P01 P01_c01.jpg scan_box=237,150,337,254 size=673x700
2026-12-02 08:21:07 UTC  CROP  P03 P03_c01.jpg scan_box=1159,99,1657,208 size=700x153
2026-12-02 08:21:07 UTC  CROP  P04 P04_c01.jpg scan_box=1310,189,1388,244 size=700x494
2026-12-02 08:21:07 UTC  CROP  P05 P05_c01.jpg scan_box=1003,311,1316,382 size=700x159
2026-12-02 08:21:07 UTC  CROP  P06 P06_c01.jpg scan_box=498,408,594,454 size=700x335
2026-12-02 08:21:07 UTC  CROP  P09 P09_c01.jpg scan_box=231,509,1253,608 size=700x68
2026-12-02 08:21:08 UTC  CROP  P10 P10_c01.jpg scan_box=324,597,574,664 size=700x188
2026-12-02 08:21:08 UTC  CROP  P11 P11_c01.jpg scan_box=635,591,1113,737 size=700x214
2026-12-02 08:21:08 UTC  CROP  P11 P11_c02.jpg scan_box=1117,740,1673,847 size=700x135
2026-12-02 08:21:08 UTC  CROP  P12 P12_c01.jpg scan_box=1253,856,1544,940 size=700x202
2026-12-02 08:21:08 UTC  CROP  P13 P13_c01.jpg scan_box=557,928,803,1028 size=700x285
2026-12-02 08:21:09 UTC  CROP  P14 P14_c01.jpg scan_box=814,951,953,1012 size=700x307
2026-12-02 08:21:09 UTC  CROP  P15 P15_c01.jpg scan_box=1250,957,1392,1015 size=700x286
2026-12-02 08:21:09 UTC  CROP  P16 P16_c01.jpg scan_box=308,1023,701,1076 size=700x94
2026-12-02 08:21:43 UTC  CROP  P17 P17_c01.jpg scan_box=317,1163,448,1227 size=700x342
2026-12-02 08:21:43 UTC  CROP  P18 P18_c01.jpg scan_box=1113,1146,1429,1228 size=700x182
2026-12-02 08:21:44 UTC  CROP  P18 P18_c02.jpg scan_box=320,1232,779,1302 size=700x107
2026-12-02 08:21:44 UTC  CROP  P19 P19_c01.jpg scan_box=853,1228,1076,1304 size=700x239
2026-12-02 08:21:44 UTC  CROP  P20 P20_c01.jpg scan_box=1067,1303,1307,1367 size=700x187
2026-12-02 08:21:44 UTC  CROP  P21 P21_c01.jpg scan_box=1218,1272,1528,1354 size=700x185
2026-12-02 08:21:44 UTC  CROP  P22 P22_c01.jpg scan_box=613,1384,722,1426 size=700x270
2026-12-02 08:21:44 UTC  CROP  P23 P23_c01.jpg scan_box=740,1357,827,1418 size=700x491
2026-12-02 08:21:45 UTC  CROP  P24 P24_c01.jpg scan_box=647,1501,889,1587 size=700x249
2026-12-02 08:21:45 UTC  CROP  P25 P25_c01.jpg scan_box=843,1845,916,1903 size=700x556
2026-12-02 08:21:45 UTC  CROP  P26 P26_c01.jpg scan_box=242,1904,383,1970 size=700x328
2026-12-02 08:21:45 UTC  CROP  P27 P27_c01.jpg scan_box=1010,1905,1086,1973 size=700x626
2026-12-02 08:21:45 UTC  CROP  P28 P28_c01.jpg scan_box=1216,1918,1353,1969 size=700x261
2026-12-02 08:21:45 UTC  CROP  P29 P29_c01.jpg scan_box=1289,2067,1407,2119 size=700x308
2026-12-02 08:21:46 UTC  CROP  P30 P30_c01.jpg scan_box=311,2120,776,2188 size=700x102
2026-12-02 08:21:46 UTC  CROP  P31 P31_c01.jpg scan_box=1008,2115,1195,2196 size=700x303
2026-12-02 08:21:46 UTC  CROP  P32 P32_c01.jpg scan_box=1174,2096,1443,2188 size=700x239
2026-12-02 08:23:09 UTC  READINGS  places=32 letters=63 seen_sha256=31109cfbf19c9f3e770e274df0fe01c58a041080e2a79c660389a79bf5935641
2026-12-02 08:24:46 UTC  CROP  P09 P09_c02.jpg scan_box=98,450,227,537 size=700x472
2026-12-02 08:24:47 UTC  CROP  P10 P10_c02.jpg scan_box=814,512,1006,569 size=700x208
2026-12-02 08:24:47 UTC  CROP  P11 P11_c03.jpg scan_box=1020,603,1283,661 size=700x154
2026-12-02 08:24:47 UTC  CROP  P18 P18_c03.jpg scan_box=957,1154,1130,1218 size=700x259
2026-12-02 08:25:18 UTC  CROP  P11 P11_c04.jpg scan_box=549,620,655,667 size=700x310
2026-12-02 08:26:00 UTC  CROP  X01 X01_c01.jpg scan_box=1248,393,1646,481 size=700x155 on=G01
2026-12-02 08:26:00 UTC  CROP  X02 X02_c01.jpg scan_box=242,464,645,536 size=700x125 on=G02
2026-12-02 08:27:34 UTC  APPLY  places=32 changed=13 page_sha256=fe674aa4deff3d7a747bf80d19263bad702cb3fedc7c7c6015352eda3f48c66a answers_sha256=b0a80db3bf670e0aaabeff498eea6c55fcf8cbadb8c52d78dfc809d90a398511 unknown_commands=0
2026-12-02 08:27:34 UTC  DONE  all conditions hold
2026-12-02 08:54:17 UTC  DONE  all conditions hold
2026-12-02 08:55:46 UTC  DONE  all conditions hold
```
