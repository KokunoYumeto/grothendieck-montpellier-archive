# How the run worked: Q156x7_02_156-7_019

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x7_02_156-7_019

Page: cote 156-7, scan 19. Written by tools/done.py from out/progress.log, 2026-12-03 09:31:42 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 32 place pictures, 1 `_his` pictures |
| step 2, cut with crop.py | 35 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

32 places listed.

| by choice | places |
|---|---|
| a letter | 16 |
| mine | 9 |
| open | 7 |

| decided by | places |
|---|---|
| HIS | 1 |
| INK | 4 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 7 |
| STROKE | 18 |

| confidence | places |
|---|---|
| high | 21 |
| low | 1 |
| medium | 10 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 21 |
| kept, on a close-up | 13 |

Changed without a close-up: none.

## The log

```
2026-12-03 09:13:31 UTC  PLACES  places=32 pictures=5 his=1 placed_by_map=37
2026-12-03 09:15:09 UTC  CROP  P01 P01_c01.jpg scan_box=668,122,885,197 size=700x242
2026-12-03 09:15:09 UTC  CROP  P04 P04_c01.jpg scan_box=1375,215,1492,277 size=700x371
2026-12-03 09:15:09 UTC  CROP  P05 P05_c01.jpg scan_box=871,332,997,403 size=700x394
2026-12-03 09:15:09 UTC  CROP  P06 P06_c01.jpg scan_box=1282,319,1526,393 size=700x212
2026-12-03 09:15:09 UTC  CROP  P07 P07_c01.jpg scan_box=774,430,920,501 size=700x340
2026-12-03 09:15:10 UTC  CROP  P08 P08_c01.jpg scan_box=941,395,1361,510 size=700x192
2026-12-03 09:15:10 UTC  CROP  P09 P09_c01.jpg scan_box=1231,468,1388,562 size=700x419
2026-12-03 09:15:10 UTC  CROP  P10 P10_c01.jpg scan_box=1411,462,1584,563 size=700x409
2026-12-03 09:15:10 UTC  CROP  P12 P12_c01.jpg scan_box=1065,566,1245,644 size=700x303
2026-12-03 09:15:10 UTC  CROP  P13 P13_c01.jpg scan_box=331,685,726,780 size=700x168
2026-12-03 09:15:10 UTC  CROP  P14 P14_c01.jpg scan_box=654,781,806,890 size=700x502
2026-12-03 09:15:10 UTC  CROP  P15 P15_c01.jpg scan_box=322,872,612,978 size=700x256
2026-12-03 09:15:10 UTC  CROP  P17 P17_c01.jpg scan_box=882,961,1068,1059 size=700x369
2026-12-03 09:15:11 UTC  CROP  P18 P18_c01.jpg scan_box=1092,930,1259,1048 size=700x495
2026-12-03 09:15:11 UTC  CROP  P21 P21_c01.jpg scan_box=506,1196,1008,1308 size=700x156
2026-12-03 09:15:11 UTC  CROP  P22 P22_c01.jpg scan_box=1004,1145,1242,1241 size=700x282
2026-12-03 09:15:11 UTC  CROP  P23 P23_c01.jpg scan_box=327,1244,707,1365 size=700x223
2026-12-03 09:15:11 UTC  CROP  P24 P24_c01.jpg scan_box=929,1237,1421,1342 size=700x149
2026-12-03 09:15:11 UTC  CROP  P25 P25_c01.jpg scan_box=1150,1318,1315,1401 size=700x352
2026-12-03 09:15:11 UTC  CROP  P26 P26_c01.jpg scan_box=538,1480,758,1577 size=700x309
2026-12-03 09:15:12 UTC  CROP  P27 P27_c01.jpg scan_box=826,1470,946,1566 size=700x560
2026-12-03 09:15:12 UTC  CROP  P28 P28_c01.jpg scan_box=1346,1460,1552,1571 size=700x377
2026-12-03 09:15:12 UTC  CROP  P29 P29_c01.jpg scan_box=557,1576,720,1696 size=700x515
2026-12-03 09:15:12 UTC  CROP  P29 P29_c02.jpg scan_box=852,1604,1177,1709 size=700x226
2026-12-03 09:15:12 UTC  CROP  P30 P30_c01.jpg scan_box=839,1725,1041,1824 size=700x343
2026-12-03 09:15:12 UTC  CROP  P31 P31_c01.jpg scan_box=598,1881,998,1958 size=700x135
2026-12-03 09:15:12 UTC  CROP  P32 P32_c01.jpg scan_box=505,1971,1000,2103 size=700x187
2026-12-03 09:15:13 UTC  CROP  P33 P33_c01.jpg scan_box=658,2087,805,2161 size=700x352
2026-12-03 09:15:13 UTC  CROP  P34 P34_c01.jpg scan_box=926,2087,1050,2146 size=700x333
2026-12-03 09:15:13 UTC  CROP  P35 P35_c01.jpg scan_box=1077,2065,1273,2134 size=700x246
2026-12-03 09:15:13 UTC  CROP  P36 P36_c01.jpg scan_box=479,2169,674,2242 size=700x262
2026-12-03 09:15:13 UTC  CROP  P37 P37_c01.jpg scan_box=340,2239,490,2320 size=700x378
2026-12-03 09:15:13 UTC  CROP  P38 P38_c01.jpg scan_box=0,579,515,1058 size=700x651 on=page.jpg
2026-12-03 09:15:13 UTC  CROP  P38 P38_c02.jpg scan_box=0,646,658,1174 size=700x562 on=page.jpg
2026-12-03 09:15:14 UTC  CROP  P38 P38_c03.jpg scan_box=0,938,471,1509 size=577x700 on=page.jpg
2026-12-03 09:24:43 UTC  READINGS  places=32 letters=62 seen_sha256=ae78d4222bac2d67371f6cb7373a7be10095a21bbbc1b5f29a1b62ad4440ede9
2026-12-03 09:26:28 UTC  CROP  X01 X01_c01.jpg scan_box=1378,388,1470,466 size=700x593 on=G01
2026-12-03 09:26:28 UTC  CROP  X02 X02_c01.jpg scan_box=550,1110,655,1177 size=700x447 on=G03
2026-12-03 09:31:09 UTC  APPLY  places=32 changed=21 page_sha256=9a9159e680dbc8cc749c32900051276680f187bacd54a0966240f23a38b69932 answers_sha256=0679acf9c9d1f516875f4784ec00f4bcc779b5faa6e4bda56a05a7b611e41e60 unknown_commands=0
2026-12-03 09:31:09 UTC  DONE  all conditions hold
2026-12-03 09:31:42 UTC  DONE  all conditions hold
```
