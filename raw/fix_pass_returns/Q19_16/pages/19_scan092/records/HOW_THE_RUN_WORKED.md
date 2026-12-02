# How the run worked: Q19_16_19_092

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q19_16_19_092

Page: cote 19, scan 92. Written by tools/done.py from out/progress.log, 2026-12-02 11:58:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 37 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 37 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

37 places listed.

| by choice | places |
|---|---|
| a letter | 19 |
| mine | 14 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| PLAIN | 1 |
| SENSE | 4 |
| SKELETON | 8 |
| STROKE | 19 |

| confidence | places |
|---|---|
| high | 29 |
| low | 1 |
| medium | 7 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 18 |
| kept, on a close-up | 19 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:43:26 UTC  PLACES  places=37 pictures=3 his=0 placed_by_map=41
2026-12-02 11:45:22 UTC  CROP  P01 P01_c01.jpg scan_box=246,84,478,150 size=700x199
2026-12-02 11:45:23 UTC  CROP  P02 P02_c01.jpg scan_box=1180,72,1388,210 size=700x464
2026-12-02 11:45:23 UTC  CROP  P03 P03_c01.jpg scan_box=1316,123,1424,203 size=700x519
2026-12-02 11:45:24 UTC  CROP  P04 P04_c01.jpg scan_box=1517,122,1652,209 size=700x451
2026-12-02 11:45:24 UTC  CROP  P06 P06_c01.jpg scan_box=552,335,647,393 size=700x427
2026-12-02 11:45:25 UTC  CROP  P07 P07_c01.jpg scan_box=961,326,1085,390 size=700x361
2026-12-02 11:45:25 UTC  CROP  P08 P08_c01.jpg scan_box=422,415,604,511 size=700x369
2026-12-02 11:45:26 UTC  CROP  P09 P09_c01.jpg scan_box=244,533,357,615 size=700x508
2026-12-02 11:45:27 UTC  CROP  P10 P10_c01.jpg scan_box=807,487,1042,577 size=700x268
2026-12-02 11:45:27 UTC  CROP  P11 P11_c01.jpg scan_box=1441,465,1548,528 size=700x412
2026-12-02 11:45:28 UTC  CROP  P12 P12_c01.jpg scan_box=243,617,485,705 size=700x255
2026-12-02 11:45:29 UTC  CROP  P13 P13_c01.jpg scan_box=1477,522,1578,628 size=667x700
2026-12-02 11:45:29 UTC  CROP  P14 P14_c01.jpg scan_box=716,713,867,798 size=700x394
2026-12-02 11:45:30 UTC  CROP  P15 P15_c01.jpg scan_box=1003,685,1287,771 size=700x212
2026-12-02 11:45:30 UTC  CROP  P16 P16_c01.jpg scan_box=1193,590,1660,699 size=700x163
2026-12-02 11:45:31 UTC  CROP  P17 P17_c01.jpg scan_box=314,843,409,914 size=700x523
2026-12-02 11:45:32 UTC  CROP  P18 P18_c01.jpg scan_box=543,808,632,920 size=556x700
2026-12-02 11:46:51 UTC  CROP  P20 P20_c01.jpg scan_box=1214,732,1399,854 size=700x462
2026-12-02 11:46:52 UTC  CROP  P21 P21_c01.jpg scan_box=224,945,415,1014 size=700x253
2026-12-02 11:46:52 UTC  CROP  P22 P22_c01.jpg scan_box=253,976,656,1052 size=700x132
2026-12-02 11:46:53 UTC  CROP  P22 P22_c02.jpg scan_box=620,911,986,1016 size=700x201
2026-12-02 11:46:53 UTC  CROP  P23 P23_c01.jpg scan_box=1090,985,1187,1058 size=700x527
2026-12-02 11:46:54 UTC  CROP  P24 P24_c01.jpg scan_box=1381,941,1481,1009 size=700x476
2026-12-02 11:46:54 UTC  CROP  P26 P26_c01.jpg scan_box=378,1062,553,1194 size=700x528
2026-12-02 11:46:55 UTC  CROP  P27 P27_c01.jpg scan_box=1171,1041,1648,1135 size=700x138
2026-12-02 11:46:55 UTC  CROP  P28 P28_c01.jpg scan_box=657,1116,1292,1209 size=700x103
2026-12-02 11:46:56 UTC  CROP  P29 P29_c01.jpg scan_box=975,1152,1130,1259 size=700x483
2026-12-02 11:46:56 UTC  CROP  P31 P31_c01.jpg scan_box=743,1358,982,1467 size=700x319
2026-12-02 11:46:57 UTC  CROP  P32 P32_c01.jpg scan_box=963,1287,1601,1407 size=700x132
2026-12-02 11:46:57 UTC  CROP  P33 P33_c01.jpg scan_box=177,1541,289,1629 size=700x550
2026-12-02 11:46:58 UTC  CROP  P34 P34_c01.jpg scan_box=469,1503,569,1597 size=700x658
2026-12-02 11:46:58 UTC  CROP  P35 P35_c01.jpg scan_box=478,1620,739,1730 size=700x295
2026-12-02 11:46:58 UTC  CROP  P36 P36_c01.jpg scan_box=1315,1529,1445,1606 size=700x415
2026-12-02 11:46:59 UTC  CROP  P37 P37_c01.jpg scan_box=945,1626,1145,1739 size=700x396
2026-12-02 11:46:59 UTC  CROP  P38 P38_c01.jpg scan_box=162,1944,515,2061 size=700x232
2026-12-02 11:47:00 UTC  CROP  P40 P40_c01.jpg scan_box=527,1930,1118,2023 size=700x110
2026-12-02 11:47:00 UTC  CROP  P41 P41_c01.jpg scan_box=1250,1980,1483,2069 size=700x267
2026-12-02 11:49:21 UTC  READINGS  places=37 letters=74 seen_sha256=c021a235a7f0f8eea03852e41de02a0f033010a70bc868910266fbf6da4ad8ea
2026-12-02 11:51:52 UTC  CROP  P14 P14_c02.jpg scan_box=716,694,1011,796 size=700x242
2026-12-02 11:51:53 UTC  CROP  X01 X01_c01.jpg scan_box=814,1164,938,1241 size=700x435 on=G02
2026-12-02 11:56:31 UTC  APPLY  places=37 changed=18 page_sha256=4115efd0cbcf329ab051c3b9bec5cdf36ce081bd70c7f85ebf1e435c7520c889 answers_sha256=f59ca8fff9c97f4ba7a81bc435e0f0993d2ba802af9726e0027c1c3c2ccbaad5 unknown_commands=0
2026-12-02 11:56:31 UTC  DONE  all conditions hold
2026-12-02 11:58:40 UTC  DONE  all conditions hold
```
