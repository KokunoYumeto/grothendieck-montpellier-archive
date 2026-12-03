# How the run worked: Q29_01_29_028

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q29_01_29_028

Page: cote 29, scan 28. Written by tools/done.py from out/progress.log, 2026-12-03 15:33:46 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 31 place pictures, 9 `_his` pictures |
| step 2, cut with crop.py | 34 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

31 places listed.

| by choice | places |
|---|---|
| a letter | 22 |
| mine | 6 |
| open | 3 |

| decided by | places |
|---|---|
| HIS | 1 |
| INK | 7 |
| PAGE | 1 |
| SENSE | 5 |
| SKELETON | 4 |
| STROKE | 13 |

| confidence | places |
|---|---|
| high | 31 |

Flags (out/flags.tsv): 6.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 23 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:24:02 UTC  PLACES  places=31 pictures=7 his=9 placed_by_map=39
2026-12-03 15:25:54 UTC  CROP  P01 P01_c01.jpg scan_box=507,189,732,251 size=700x193
2026-12-03 15:25:54 UTC  CROP  P02 P02_c01.jpg scan_box=1005,159,1576,254 size=700x116
2026-12-03 15:25:55 UTC  CROP  P04 P04_c01.jpg scan_box=1421,401,1677,460 size=700x161
2026-12-03 15:25:55 UTC  CROP  P05 P05_c01.jpg scan_box=526,470,700,533 size=700x253
2026-12-03 15:25:55 UTC  CROP  P06 P06_c01.jpg scan_box=215,542,448,602 size=700x180
2026-12-03 15:25:56 UTC  CROP  P07 P07_c01.jpg scan_box=923,535,1070,599 size=700x305
2026-12-03 15:25:56 UTC  CROP  P08 P08_c01.jpg scan_box=1411,515,1634,603 size=700x276
2026-12-03 15:25:57 UTC  CROP  P08 P08_c02.jpg scan_box=216,587,428,667 size=700x264
2026-12-03 15:25:57 UTC  CROP  P09 P09_c01.jpg scan_box=1023,684,1239,748 size=700x207
2026-12-03 15:25:57 UTC  CROP  P11 P11_c01.jpg scan_box=341,740,949,828 size=700x101
2026-12-03 15:25:57 UTC  CROP  P12 P12_c01.jpg scan_box=1033,748,1213,821 size=700x284
2026-12-03 15:25:58 UTC  CROP  P14 P14_c01.jpg scan_box=922,828,1568,894 size=700x72
2026-12-03 15:25:58 UTC  CROP  P15 P15_c01.jpg scan_box=467,874,612,915 size=700x198
2026-12-03 15:25:58 UTC  CROP  P16 P16_c01.jpg scan_box=533,901,609,959 size=700x534
2026-12-03 15:25:58 UTC  CROP  P17 P17_c01.jpg scan_box=684,968,842,1025 size=700x253
2026-12-03 15:25:59 UTC  CROP  P18 P18_c01.jpg scan_box=928,1007,1185,1112 size=700x286
2026-12-03 15:25:59 UTC  CROP  P18 P18_c02.jpg scan_box=1280,1007,1556,1114 size=700x271
2026-12-03 15:26:00 UTC  CROP  P19 P19_c01.jpg scan_box=384,1151,594,1196 size=700x150
2026-12-03 15:26:00 UTC  CROP  P20 P20_c01.jpg scan_box=777,1184,907,1239 size=700x296
2026-12-03 15:26:01 UTC  CROP  P21 P21_c01.jpg scan_box=1403,1185,1526,1241 size=700x319
2026-12-03 15:26:01 UTC  CROP  P22 P22_c01.jpg scan_box=494,1244,594,1313 size=700x483
2026-12-03 15:26:01 UTC  CROP  P23 P23_c01.jpg scan_box=589,1251,711,1316 size=700x373
2026-12-03 15:26:02 UTC  CROP  P24 P24_c01.jpg scan_box=799,1248,886,1316 size=700x547
2026-12-03 15:26:02 UTC  CROP  P25 P25_c01.jpg scan_box=875,1249,964,1315 size=700x519
2026-12-03 15:26:02 UTC  CROP  P26 P26_c01.jpg scan_box=955,1242,1030,1322 size=656x700
2026-12-03 15:26:03 UTC  CROP  P27 P27_c01.jpg scan_box=1013,1246,1217,1316 size=700x240
2026-12-03 15:26:03 UTC  CROP  P28 P28_c01.jpg scan_box=658,1457,794,1520 size=700x324
2026-12-03 15:26:03 UTC  CROP  P31 P31_c01.jpg scan_box=638,1525,828,1597 size=700x265
2026-12-03 15:26:03 UTC  CROP  P32 P32_c01.jpg scan_box=930,1663,1205,1736 size=700x186
2026-12-03 15:26:04 UTC  CROP  P34 P34_c01.jpg scan_box=1422,1814,1673,1878 size=700x178
2026-12-03 15:26:04 UTC  CROP  P35 P35_c01.jpg scan_box=1378,1872,1555,1959 size=700x344
2026-12-03 15:26:04 UTC  CROP  P36 P36_c01.jpg scan_box=1510,1958,1673,2014 size=700x240
2026-12-03 15:26:05 UTC  CROP  P37 P37_c01.jpg scan_box=201,2009,341,2076 size=700x335
2026-12-03 15:26:05 UTC  CROP  P38 P38_c01.jpg scan_box=403,2010,674,2084 size=700x191
2026-12-03 15:28:17 UTC  READINGS  places=31 letters=58 seen_sha256=edc8fddd51ddfd64ddd87841b7920ee58aa53fb01ba61f9f3f6e4fa010671b1b
2026-12-03 15:31:23 UTC  CROP  X01 X01_c01.jpg scan_box=636,200,728,244 size=700x335 on=G01
2026-12-03 15:31:23 UTC  CROP  P31 P31_c02.jpg scan_box=392,1532,644,1594 size=700x172 on=G05
2026-12-03 15:31:23 UTC  CROP  P10 P10_c01.jpg scan_box=1428,751,1655,813 size=700x191 on=G02
2026-12-03 15:33:46 UTC  APPLY  places=31 changed=8 page_sha256=b5fad862916a03fb2221da393d1a3bd3c5b84ba819557316fb089789c3245f45 answers_sha256=eda331ac48b34ce57ad95f80b9637e4a30e69e87a96c77b50e6447ad5a005db1 unknown_commands=0
2026-12-03 15:33:46 UTC  DONE  all conditions hold
```
