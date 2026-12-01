# How the run worked: FIXA41_79_120

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA41_79_120

Page: cote 79, scan 120. Written by tools/done.py from out/progress.log, 2026-12-01 15:43:50 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 24 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 42 |
| steps 3 and 4, cut with crop.py | 7 |
| crops refused (the page's crops used up) | 0 |

## Places

24 places listed.

| by choice | places |
|---|---|
| a letter | 19 |
| mine | 2 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 20 |

| confidence | places |
|---|---|
| high | 20 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 15:31:51 UTC  PLACES  places=24 pictures=6 his=0 placed_by_map=24
2026-12-01 15:32:16 UTC  CROP  P01 P01_c01.jpg scan_box=329,53,429,136 size=700x581 on=G01
2026-12-01 15:32:16 UTC  CROP  P05 P05_c01.jpg scan_box=1228,240,1355,324 size=700x463 on=G02
2026-12-01 15:32:16 UTC  CROP  P06 P06_c01.jpg scan_box=1252,335,1373,444 size=700x631 on=G02
2026-12-01 15:32:16 UTC  CROP  P07 P07_c01.jpg scan_box=892,457,983,541 size=700x646 on=G02
2026-12-01 15:32:16 UTC  CROP  P08 P08_c01.jpg scan_box=983,455,1090,549 size=700x615 on=G02
2026-12-01 15:32:16 UTC  CROP  P09 P09_c01.jpg scan_box=1308,460,1566,524 size=700x174 on=G02
2026-12-01 15:32:16 UTC  CROP  P10 P10_c01.jpg scan_box=924,526,1032,611 size=700x551 on=G02
2026-12-01 15:32:16 UTC  CROP  P11 P11_c01.jpg scan_box=309,611,746,700 size=700x143 on=G02
2026-12-01 15:32:16 UTC  CROP  P11 P11_c02.jpg scan_box=755,544,1165,672 size=700x219 on=G02
2026-12-01 15:32:16 UTC  CROP  P12 P12_c01.jpg scan_box=525,660,773,757 size=700x274 on=G02
2026-12-01 15:32:16 UTC  CROP  P13 P13_c01.jpg scan_box=951,647,1221,710 size=700x163 on=G02
2026-12-01 15:32:17 UTC  CROP  P14 P14_c01.jpg scan_box=1555,618,1657,726 size=661x700 on=G02
2026-12-01 15:32:17 UTC  CROP  P15 P15_c01.jpg scan_box=564,686,962,765 size=700x139 on=G03
2026-12-01 15:32:17 UTC  CROP  P15 P15_c02.jpg scan_box=1031,671,1405,752 size=700x152 on=G03
2026-12-01 15:32:40 UTC  CROP  P17 P17_c01.jpg scan_box=611,867,951,966 size=700x204 on=G03
2026-12-01 15:32:40 UTC  CROP  P17 P17_c02.jpg scan_box=887,807,1450,949 size=700x177 on=G03
2026-12-01 15:32:40 UTC  CROP  P18 P18_c01.jpg scan_box=292,1006,540,1112 size=700x299 on=G03
2026-12-01 15:32:40 UTC  CROP  P20 P20_c01.jpg scan_box=1075,973,1245,1062 size=700x366 on=G03
2026-12-01 15:32:40 UTC  CROP  P22 P22_c01.jpg scan_box=1485,946,1647,1046 size=700x432 on=G03
2026-12-01 15:32:40 UTC  CROP  P26 P26_c01.jpg scan_box=464,1330,574,1440 size=700x700 on=G04
2026-12-01 15:32:40 UTC  CROP  P28 P28_c01.jpg scan_box=1523,1242,1639,1363 size=671x700 on=G04
2026-12-01 15:32:40 UTC  CROP  P29 P29_c01.jpg scan_box=993,1382,1246,1490 size=700x299 on=G04
2026-12-01 15:32:40 UTC  CROP  P29 P29_c02.jpg scan_box=1053,1333,1301,1434 size=700x285 on=G04
2026-12-01 15:32:40 UTC  CROP  P30 P30_c01.jpg scan_box=300,1522,743,1633 size=700x175 on=G04
2026-12-01 15:32:40 UTC  CROP  P30 P30_c02.jpg scan_box=1524,1385,1628,1451 size=700x444 on=G04
2026-12-01 15:32:40 UTC  CROP  P31 P31_c01.jpg scan_box=1126,1624,1241,1727 size=700x627 on=G04
2026-12-01 15:32:41 UTC  CROP  P33 P33_c01.jpg scan_box=1040,1712,1350,1822 size=700x248 on=G04
2026-12-01 15:32:41 UTC  CROP  P34 P34_c01.jpg scan_box=298,2038,434,2133 size=700x489 on=G05
2026-12-01 15:32:41 UTC  CROP  P34 P34_c02.jpg scan_box=670,1989,1000,2100 size=700x235 on=G05
2026-12-01 15:32:41 UTC  CROP  P34 P34_c03.jpg scan_box=1108,1969,1452,2084 size=700x234 on=G05
2026-12-01 15:32:41 UTC  CROP  P35 P35_c01.jpg scan_box=300,2230,440,2311 size=700x405 on=G06
2026-12-01 15:32:41 UTC  CROP  P35 P35_c02.jpg scan_box=682,2195,1142,2299 size=700x158 on=G06
2026-12-01 15:32:41 UTC  CROP  P35 P35_c03.jpg scan_box=1494,2189,1565,2274 size=585x700 on=G06
2026-12-01 15:33:03 UTC  CROP  P12 P12_c02.jpg scan_box=309,629,715,768 size=700x240 on=G02
2026-12-01 15:33:03 UTC  CROP  P13 P13_c02.jpg scan_box=801,640,1231,726 size=700x140 on=G02
2026-12-01 15:33:03 UTC  CROP  P14 P14_c02.jpg scan_box=1599,638,1654,717 size=487x700 on=G02
2026-12-01 15:33:03 UTC  CROP  P15 P15_c03.jpg scan_box=285,812,413,877 size=700x355 on=G03
2026-12-01 15:33:03 UTC  CROP  P17 P17_c03.jpg scan_box=611,848,943,966 size=700x249 on=G03
2026-12-01 15:33:03 UTC  CROP  P29 P29_c03.jpg scan_box=1017,1312,1304,1466 size=700x376 on=G04
2026-12-01 15:33:03 UTC  CROP  P30 P30_c03.jpg scan_box=310,1533,522,1623 size=700x297 on=G04
2026-12-01 15:33:03 UTC  CROP  P34 P34_c04.jpg scan_box=1330,1966,1448,2094 size=645x700 on=G05
2026-12-01 15:33:03 UTC  CROP  P34 P34_c05.jpg scan_box=891,2006,985,2075 size=700x514 on=G05
2026-12-01 15:33:30 UTC  READINGS  places=24 letters=35 seen_sha256=7e4e0985a9bf3566c1bcbc6e7eb7262dd0cbcd78677f725bbbbca613fec74de1
2026-12-01 15:34:00 UTC  CROP  P09 P09_c02.jpg scan_box=1329,456,1552,519 size=700x198 on=G02
2026-12-01 15:34:00 UTC  CROP  P11 P11_c03.jpg scan_box=768,574,907,669 size=700x478 on=G02
2026-12-01 15:34:00 UTC  CROP  P15 P15_c04.jpg scan_box=1115,664,1227,745 size=700x506 on=G03
2026-12-01 15:34:00 UTC  CROP  P17 P17_c04.jpg scan_box=1149,801,1226,874 size=700x664 on=G03
2026-12-01 15:34:00 UTC  CROP  P29 P29_c04.jpg scan_box=1109,1336,1235,1412 size=700x422 on=G04
2026-12-01 15:34:01 UTC  CROP  P30 P30_c04.jpg scan_box=295,1535,628,1669 size=700x282 on=G04
2026-12-01 15:34:01 UTC  CROP  P34 P34_c06.jpg scan_box=1371,2036,1426,2083 size=700x598 on=G05
2026-12-01 15:35:48 UTC  APPLY  places=24 changed=3 page_sha256=202d5c665263e3cc50896d40bd765f40b358d3faa13330253f7392cecc0cf842 answers_sha256=23e83b090d97afdcc16baad2986e0bc4bb59a1eb04f6617087132ef1e75cae02 unknown_commands=0
2026-12-01 15:36:04 UTC  DONE  all conditions hold
2026-12-01 15:43:50 UTC  DONE  all conditions hold
```
