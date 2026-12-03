# How the run worked: Q29_10_29_062

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q29_10_29_062

Page: cote 29, scan 62. Written by tools/done.py from out/progress.log, 2026-12-03 12:28:55 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 47 place pictures, 6 `_his` pictures |
| step 2, cut with crop.py | 50 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

47 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 7 |
| open | 25 |

| decided by | places |
|---|---|
| INK | 14 |
| PAGE | 3 |
| SENSE | 2 |
| SKELETON | 8 |
| STROKE | 20 |

| confidence | places |
|---|---|
| high | 19 |
| low | 7 |
| medium | 21 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 25 |
| kept, on a close-up | 20 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:07:01 UTC  PLACES  places=47 pictures=5 his=6 placed_by_map=43
2026-12-03 12:10:03 UTC  CROP  P01 P01_c01.jpg scan_box=529,107,1038,204 size=700x133
2026-12-03 12:10:03 UTC  CROP  P02 P02_c01.jpg scan_box=1452,129,1703,228 size=700x276
2026-12-03 12:10:03 UTC  CROP  P03 P03_c01.jpg scan_box=268,189,599,249 size=700x127
2026-12-03 12:10:03 UTC  CROP  P04 P04_c01.jpg scan_box=290,214,527,303 size=700x263
2026-12-03 12:10:04 UTC  CROP  P05 P05_c01.jpg scan_box=524,230,665,311 size=700x402
2026-12-03 12:10:04 UTC  CROP  P06 P06_c01.jpg scan_box=1382,242,1624,320 size=700x226
2026-12-03 12:10:04 UTC  CROP  P08 P08_c01.jpg scan_box=903,317,1057,406 size=700x405
2026-12-03 12:10:04 UTC  CROP  P09 P09_c01.jpg scan_box=1068,311,1192,404 size=700x525
2026-12-03 12:10:04 UTC  CROP  P11 P11_c01.jpg scan_box=1051,407,1198,488 size=700x386
2026-12-03 12:10:04 UTC  CROP  P12 P12_c01.jpg scan_box=1153,373,1538,440 size=700x122
2026-12-03 12:10:05 UTC  CROP  P13 P13_c01.jpg scan_box=784,436,1006,540 size=700x328
2026-12-03 12:10:05 UTC  CROP  P14 P14_c01.jpg scan_box=994,449,1309,524 size=700x167
2026-12-03 12:10:05 UTC  CROP  P15 P15_c01.jpg scan_box=582,531,778,634 size=700x368
2026-12-03 12:10:05 UTC  CROP  P16 P16_c01.jpg scan_box=711,532,1082,636 size=700x196
2026-12-03 12:10:05 UTC  CROP  P17 P17_c01.jpg scan_box=666,661,784,748 size=700x516
2026-12-03 12:10:05 UTC  CROP  P18 P18_c01.jpg scan_box=768,610,1332,749 size=700x173
2026-12-03 12:10:05 UTC  CROP  P19 P19_c01.jpg scan_box=1432,559,1715,753 size=700x480
2026-12-03 12:10:06 UTC  CROP  P20 P20_c01.jpg scan_box=673,778,839,877 size=700x417
2026-12-03 12:11:06 UTC  CROP  P19 P19_c02.jpg scan_box=1413,678,1718,812 size=700x308
2026-12-03 12:11:06 UTC  CROP  P21 P21_c01.jpg scan_box=678,831,1262,965 size=700x161 on=G03
2026-12-03 12:11:06 UTC  CROP  P21 P21_c02.jpg scan_box=1271,819,1670,960 size=700x247 on=G03
2026-12-03 12:11:07 UTC  CROP  P22 P22_c01.jpg scan_box=885,920,1586,1018 size=700x98
2026-12-03 12:11:07 UTC  CROP  P22 P22_c02.jpg scan_box=467,1003,1038,1084 size=700x99
2026-12-03 12:11:07 UTC  CROP  P23 P23_c01.jpg scan_box=1399,994,1660,1073 size=700x212
2026-12-03 12:11:07 UTC  CROP  P24 P24_c01.jpg scan_box=1141,1038,1697,1109 size=700x89
2026-12-03 12:11:07 UTC  CROP  P25 P25_c01.jpg scan_box=163,1079,844,1157 size=700x80
2026-12-03 12:11:07 UTC  CROP  P26 P26_c01.jpg scan_box=990,1125,1216,1204 size=700x245
2026-12-03 12:11:07 UTC  CROP  P27 P27_c01.jpg scan_box=1217,1122,1338,1195 size=700x422
2026-12-03 12:11:08 UTC  CROP  P28 P28_c01.jpg scan_box=171,1175,351,1299 size=700x482
2026-12-03 12:11:08 UTC  CROP  P29 P29_c01.jpg scan_box=296,1222,612,1312 size=700x199
2026-12-03 12:11:08 UTC  CROP  P30 P30_c01.jpg scan_box=586,1306,799,1386 size=700x263
2026-12-03 12:11:08 UTC  CROP  P31 P31_c01.jpg scan_box=1381,1256,1633,1347 size=700x253
2026-12-03 12:11:08 UTC  CROP  P32 P32_c01.jpg scan_box=475,1339,1153,1430 size=700x94 on=G04
2026-12-03 12:11:08 UTC  CROP  P33 P33_c01.jpg scan_box=1451,1321,1715,1449 size=700x339
2026-12-03 12:11:08 UTC  CROP  P34 P34_c01.jpg scan_box=742,1595,1142,1697 size=700x178
2026-12-03 12:11:09 UTC  CROP  P35 P35_c01.jpg scan_box=931,1676,1379,1763 size=700x136
2026-12-03 12:11:09 UTC  CROP  P36 P36_c01.jpg scan_box=1381,1665,1492,1743 size=700x492
2026-12-03 12:12:14 UTC  CROP  P38 P38_c01.jpg scan_box=1533,1733,1714,1818 size=700x329
2026-12-03 12:12:14 UTC  CROP  P38 P38_c02.jpg scan_box=618,1835,1136,1927 size=700x124
2026-12-03 12:12:15 UTC  CROP  P39 P39_c01.jpg scan_box=1117,1813,1504,1907 size=700x170
2026-12-03 12:12:15 UTC  CROP  P41 P41_c01.jpg scan_box=799,2064,1139,2140 size=700x156
2026-12-03 12:12:15 UTC  CROP  P42 P42_c01.jpg scan_box=674,2129,1362,2222 size=700x95
2026-12-03 12:12:15 UTC  CROP  P43 P43_c01.jpg scan_box=1368,2128,1681,2208 size=700x179
2026-12-03 12:12:15 UTC  CROP  P44 P44_c01.jpg scan_box=95,344,298,492 size=700x510 on=G01
2026-12-03 12:12:15 UTC  CROP  P45 P45_c01.jpg scan_box=17,623,465,953 size=700x516 on=G02
2026-12-03 12:12:15 UTC  CROP  P46 P46_c01.jpg scan_box=17,1155,150,1355 size=466x700 on=G04
2026-12-03 12:12:16 UTC  CROP  P47 P47_c01.jpg scan_box=0,1324,258,1665 size=530x700 on=page.jpg
2026-12-03 12:12:16 UTC  CROP  P49 P49_c01.jpg scan_box=126,1833,557,2038 size=700x333 on=G05
2026-12-03 12:12:16 UTC  CROP  X01 X01_c01.jpg scan_box=170,1615,460,1838 size=700x538 on=G04
2026-12-03 12:12:46 UTC  CROP  P46 P46_c02.jpg scan_box=15,1118,234,1384 size=576x700 on=page.jpg
2026-12-03 12:14:19 UTC  READINGS  places=47 letters=88 seen_sha256=cc35bd6ef6d256a4babd630e4241b4a89776f72aee03d4c7a93f4a663434e202
2026-12-03 12:26:06 UTC  APPLY  places=47 changed=25 page_sha256=aa86017dec9c9ce0ff38e20b7bf6694d320061238d4ec42849ab19a66f11a9e5 answers_sha256=7efda62e4476c5d981c67f4bbd83660286c6fa57a8531cb83a28873bed5abc28 unknown_commands=0
2026-12-03 12:26:06 UTC  DONE  all conditions hold
2026-12-03 12:28:55 UTC  DONE  all conditions hold
```
