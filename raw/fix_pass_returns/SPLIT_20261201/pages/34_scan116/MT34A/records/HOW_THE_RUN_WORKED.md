# How the run worked: MT34A_34_116

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run MT34A_34_116

Page: cote 34, scan 116. Written by tools/done.py from out/progress.log, 2026-12-01 14:48:07 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 7 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 4 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 8 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 14:21:56 UTC  PLACES  places=14 pictures=6 his=0 placed_by_map=14
2026-12-01 14:22:22 UTC  CROP  P02 P02_c01.jpg scan_box=427,47,508,129 size=691x700
2026-12-01 14:22:22 UTC  CROP  P04 P04_c01.jpg scan_box=1360,40,1569,137 size=700x325
2026-12-01 14:22:23 UTC  CROP  P05 P05_c01.jpg scan_box=1441,98,1622,157 size=700x228
2026-12-01 14:22:23 UTC  CROP  P08 P08_c01.jpg scan_box=252,362,368,448 size=700x519
2026-12-01 14:22:24 UTC  CROP  P08 P08_c02.jpg scan_box=819,364,1062,444 size=700x230
2026-12-01 14:22:24 UTC  CROP  P14 P14_c01.jpg scan_box=1432,526,1679,595 size=700x196
2026-12-01 14:22:25 UTC  CROP  P15 P15_c01.jpg scan_box=507,610,746,692 size=700x240
2026-12-01 14:22:25 UTC  CROP  P15 P15_c02.jpg scan_box=753,613,1116,687 size=700x143
2026-12-01 14:22:25 UTC  CROP  P16 P16_c01.jpg scan_box=599,695,844,759 size=700x183
2026-12-01 14:22:26 UTC  CROP  P22 P22_c01.jpg scan_box=1157,938,1287,1024 size=700x463
2026-12-01 14:22:27 UTC  CROP  P23 P23_c01.jpg scan_box=541,1081,1139,1189 size=700x126
2026-12-01 14:22:27 UTC  CROP  P23 P23_c02.jpg scan_box=1181,1066,1636,1178 size=700x172
2026-12-01 14:22:28 UTC  CROP  P24 P24_c01.jpg scan_box=724,1246,943,1336 size=700x288
2026-12-01 14:22:55 UTC  CROP  P05 P05_c02.jpg scan_box=1046,1271,1274,1337 size=700x203 on=G04
2026-12-01 14:22:55 UTC  CROP  P26 P26_c01.jpg scan_box=1159,1432,1617,1495 size=700x96
2026-12-01 14:22:56 UTC  CROP  P27 P27_c01.jpg scan_box=291,1540,925,1639 size=700x109
2026-12-01 14:22:56 UTC  CROP  P27 P27_c02.jpg scan_box=1028,1527,1479,1624 size=700x151
2026-12-01 14:22:56 UTC  CROP  P27 P27_c03.jpg scan_box=1470,1528,1611,1589 size=700x303
2026-12-01 14:22:57 UTC  CROP  P30 P30_c01.jpg scan_box=510,1798,994,1893 size=700x137
2026-12-01 14:22:58 UTC  CROP  P30 P30_c02.jpg scan_box=1033,1786,1379,1866 size=700x162
2026-12-01 14:22:58 UTC  CROP  P31 P31_c01.jpg scan_box=310,1882,409,1939 size=700x403
2026-12-01 14:23:23 UTC  READINGS  places=14 letters=24 seen_sha256=d5f25b14b40ee3d16a1bb0cb09c3ac26abbfec12fc6804d360d2c47154eed5be
2026-12-01 14:23:49 UTC  CROP  P08 P08_c03.jpg scan_box=959,375,1036,444 size=700x627
2026-12-01 14:23:51 UTC  CROP  P16 P16_c02.jpg scan_box=699,709,858,750 size=700x181
2026-12-01 14:23:52 UTC  CROP  P22 P22_c02.jpg scan_box=1174,948,1270,1016 size=700x496
2026-12-01 14:23:54 UTC  CROP  P22 P22_c03.jpg scan_box=1148,360,1238,426 size=700x513 on=G02
2026-12-01 14:23:57 UTC  CROP  P26 P26_c02.jpg scan_box=1343,1431,1430,1491 size=700x483
2026-12-01 14:23:58 UTC  CROP  P27 P27_c04.jpg scan_box=1491,1553,1609,1593 size=700x237
2026-12-01 14:23:58 UTC  CROP  P30 P30_c03.jpg scan_box=305,1845,517,1907 size=700x205
2026-12-01 14:25:06 UTC  APPLY  places=14 changed=10 page_sha256=8ff1356dfc8e249278ee2f706285235b0de2a6435c91e2635a91e35f0fc50307 answers_sha256=16ca6ce178b44b360ebedb0a8db13e9915be9feaf210589a64b64ce5d482ce02 unknown_commands=0
2026-12-01 14:25:07 UTC  DONE  all conditions hold
2026-12-01 14:47:52 UTC  APPLY  places=14 changed=10 page_sha256=69bbc0940f1ea52f61dd10580106c9efa6879be1468476e0c49a1144f96b4938 answers_sha256=e6c2f577ff1c956595ec50c9c79c2ae085545daefc740f4ba9778dd4757f8a14 unknown_commands=0
2026-12-01 14:47:52 UTC  DONE  all conditions hold
2026-12-01 14:48:07 UTC  DONE  all conditions hold
```
