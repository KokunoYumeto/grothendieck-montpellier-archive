# How the run worked: Q156x9_02_156-9_007

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x9_02_156-9_007

Page: cote 156-9, scan 7. Written by tools/done.py from out/progress.log, 2026-12-03 10:24:09 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 40 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 40 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

40 places listed.

| by choice | places |
|---|---|
| a letter | 21 |
| mine | 5 |
| open | 14 |

| decided by | places |
|---|---|
| INK | 9 |
| PAGE | 4 |
| SENSE | 1 |
| SKELETON | 9 |
| STROKE | 17 |

| confidence | places |
|---|---|
| high | 26 |
| low | 10 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 27 |

Changed without a close-up: none.

## The log

```
2026-12-03 09:39:54 UTC  PLACES  places=40 pictures=6 his=0 placed_by_map=46
2026-12-03 09:41:37 UTC  CROP  P01 P01_c01.jpg scan_box=761,29,914,90 size=700x279
2026-12-03 09:41:38 UTC  CROP  P02 P02_c01.jpg scan_box=295,77,570,147 size=700x178
2026-12-03 09:41:38 UTC  CROP  P03 P03_c01.jpg scan_box=303,139,454,199 size=700x278
2026-12-03 09:41:38 UTC  CROP  P04 P04_c01.jpg scan_box=268,214,627,290 size=700x148
2026-12-03 09:41:38 UTC  CROP  P05 P05_c01.jpg scan_box=862,346,1036,415 size=700x278
2026-12-03 09:41:38 UTC  CROP  P06 P06_c01.jpg scan_box=964,403,1230,490 size=700x229
2026-12-03 09:41:38 UTC  CROP  P07 P07_c01.jpg scan_box=513,508,778,579 size=700x188
2026-12-03 09:41:38 UTC  CROP  P08 P08_c01.jpg scan_box=323,612,804,682 size=700x102
2026-12-03 09:41:39 UTC  CROP  P09 P09_c01.jpg scan_box=933,568,1179,641 size=700x208
2026-12-03 09:41:39 UTC  CROP  P10 P10_c01.jpg scan_box=1197,537,1409,613 size=700x251
2026-12-03 09:41:39 UTC  CROP  P11 P11_c01.jpg scan_box=863,648,1196,715 size=700x141
2026-12-03 09:41:39 UTC  CROP  P12 P12_c01.jpg scan_box=283,788,535,881 size=700x258
2026-12-03 09:41:39 UTC  CROP  P13 P13_c01.jpg scan_box=862,741,1059,845 size=700x370
2026-12-03 09:41:39 UTC  CROP  P14 P14_c01.jpg scan_box=1532,756,1662,846 size=700x485 on=G03
2026-12-03 09:42:08 UTC  CROP  P15 P15_c01.jpg scan_box=285,906,418,966 size=700x316
2026-12-03 09:42:08 UTC  CROP  P16 P16_c01.jpg scan_box=632,884,729,958 size=700x534
2026-12-03 09:42:08 UTC  CROP  P17 P17_c01.jpg scan_box=1196,836,1286,930 size=670x700
2026-12-03 09:42:08 UTC  CROP  P19 P19_c01.jpg scan_box=241,1102,573,1175 size=700x154
2026-12-03 09:42:08 UTC  CROP  P20 P20_c01.jpg scan_box=344,1136,690,1226 size=700x182
2026-12-03 09:42:08 UTC  CROP  P22 P22_c01.jpg scan_box=1079,1049,1294,1162 size=700x368
2026-12-03 09:42:08 UTC  CROP  P23 P23_c01.jpg scan_box=1350,1106,1541,1202 size=700x352
2026-12-03 09:42:09 UTC  CROP  P24 P24_c01.jpg scan_box=1148,1209,1272,1281 size=700x406
2026-12-03 09:42:09 UTC  CROP  P25 P25_c01.jpg scan_box=1310,1200,1499,1287 size=700x322
2026-12-03 09:42:09 UTC  CROP  P26 P26_c01.jpg scan_box=762,1312,1048,1404 size=700x225
2026-12-03 09:42:09 UTC  CROP  P27 P27_c01.jpg scan_box=557,1425,667,1522 size=700x617
2026-12-03 09:42:09 UTC  CROP  P29 P29_c01.jpg scan_box=1196,1379,1518,1454 size=700x163
2026-12-03 09:42:09 UTC  CROP  P30 P30_c01.jpg scan_box=274,1545,575,1628 size=700x193
2026-12-03 09:42:31 UTC  CROP  P31 P31_c01.jpg scan_box=723,1520,904,1603 size=700x321
2026-12-03 09:42:31 UTC  CROP  P32 P32_c01.jpg scan_box=981,1491,1147,1579 size=700x371
2026-12-03 09:42:32 UTC  CROP  P33 P33_c01.jpg scan_box=413,1617,605,1703 size=700x314
2026-12-03 09:42:32 UTC  CROP  P34 P34_c01.jpg scan_box=275,1678,939,1798 size=700x127
2026-12-03 09:42:32 UTC  CROP  P35 P35_c01.jpg scan_box=1082,1717,1196,1810 size=700x571
2026-12-03 09:42:32 UTC  CROP  P36 P36_c01.jpg scan_box=1189,1674,1456,1767 size=700x244
2026-12-03 09:42:32 UTC  CROP  P38 P38_c01.jpg scan_box=967,1796,1215,1883 size=700x246
2026-12-03 09:42:32 UTC  CROP  P39 P39_c01.jpg scan_box=1295,1779,1605,1852 size=700x165
2026-12-03 09:42:32 UTC  CROP  P41 P41_c01.jpg scan_box=637,2024,1067,2120 size=700x156
2026-12-03 09:42:33 UTC  CROP  P42 P42_c01.jpg scan_box=1421,2015,1555,2079 size=700x334
2026-12-03 09:42:33 UTC  CROP  P44 P44_c01.jpg scan_box=1133,2096,1212,2172 size=700x673
2026-12-03 09:42:33 UTC  CROP  P45 P45_c01.jpg scan_box=1066,2191,1144,2253 size=700x556
2026-12-03 09:42:33 UTC  CROP  P46 P46_c01.jpg scan_box=522,2276,579,2338 size=644x700
2026-12-03 09:43:49 UTC  READINGS  places=40 letters=79 seen_sha256=240acbbe941b9964ff1a53e4ac677a3cd7f45307bdfebe116fd7dfe70931f7ca
2026-12-03 09:45:05 UTC  CROP  P45 P45_c02.jpg scan_box=1052,2164,1158,2251 size=700x575
2026-12-03 09:45:05 UTC  CROP  X01 X01_c01.jpg scan_box=1340,1565,1416,1641 size=700x700 on=G05
2026-12-03 09:45:06 UTC  CROP  X02 X02_c01.jpg scan_box=307,1617,401,1686 size=700x514 on=G04
2026-12-03 09:45:06 UTC  CROP  P36 P36_c02.jpg scan_box=1189,1732,1584,1806 size=700x131
2026-12-03 09:45:06 UTC  CROP  X03 X03_c01.jpg scan_box=1543,2285,1655,2350 size=700x406 on=G06
2026-12-03 09:47:34 UTC  APPLY-STOPPED  out/extra.tsv, row 2: that stretch lies inside a place of out/places.tsv; decide it in its row there.
2026-12-03 09:47:52 UTC  APPLY  places=40 changed=15 page_sha256=833f2976f5187b8063590c8e81edf6022ed19d4ccf44c9cd58871de2b50eab8c answers_sha256=7f4dc095283a369c8df0ae327bfa6e9a29961419e67d7a5b71055ca1c0b9b5df unknown_commands=0
2026-12-03 09:47:52 UTC  DONE  all conditions hold
2026-12-03 10:19:42 UTC  APPLY  places=40 changed=15 page_sha256=f049148d2ba73e9a340168f2aac472ed09be3a1096bd7e88f82317f41a39a396 answers_sha256=8184c1ab5f7f77a4f38b007f90ae79cba1f9a35b399cd73a04e503954c1cccd9 unknown_commands=0
2026-12-03 10:19:42 UTC  DONE  all conditions hold
2026-12-03 10:24:09 UTC  DONE  all conditions hold
```
