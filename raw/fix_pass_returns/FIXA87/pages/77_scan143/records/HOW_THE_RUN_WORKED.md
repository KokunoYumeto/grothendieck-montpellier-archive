# How the run worked: FIXA87_77_143

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA87_77_143

Page: cote 77, scan 143. Written by tools/done.py from out/progress.log, 2026-12-01 11:19:25 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 39 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 1 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 9 |
| SENSE | 1 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 13 |
| low | 3 |
| medium | 5 |

Flags (out/flags.tsv): 3.

## The log

```
2026-12-01 11:13:43 UTC  PLACES  places=21 pictures=7 his=0 placed_by_map=0
2026-12-01 11:14:13 UTC  CROP  P01 P01_c01.jpg scan_box=956,367,1089,445 size=700x411
2026-12-01 11:14:13 UTC  CROP  P02 P02_c01.jpg scan_box=1038,459,1254,549 size=700x292
2026-12-01 11:14:13 UTC  CROP  P03 P03_c01.jpg scan_box=1423,475,1533,554 size=700x503
2026-12-01 11:14:13 UTC  CROP  P04 P04_c01.jpg scan_box=1434,538,1656,610 size=700x227
2026-12-01 11:14:13 UTC  CROP  P05 P05_c01.jpg scan_box=588,527,793,601 size=700x253
2026-12-01 11:14:27 UTC  CROP  P06 P06_c01.jpg scan_box=580,684,864,796 size=700x276 on=page.jpg
2026-12-01 11:14:28 UTC  CROP  P06 P06_c02.jpg scan_box=832,604,984,768 size=649x700 on=page.jpg
2026-12-01 11:14:28 UTC  CROP  P06 P06_c03.jpg scan_box=948,672,1336,792 size=700x216 on=page.jpg
2026-12-01 11:14:28 UTC  CROP  P07 P07_c01.jpg scan_box=1153,833,1242,899 size=700x519
2026-12-01 11:14:28 UTC  CROP  P08 P08_c01.jpg scan_box=1397,810,1650,910 size=700x277
2026-12-01 11:14:42 UTC  CROP  P09 P09_c01.jpg scan_box=269,946,374,1052 size=693x700
2026-12-01 11:14:42 UTC  CROP  P10 P10_c01.jpg scan_box=960,956,1122,1043 size=700x376
2026-12-01 11:14:42 UTC  CROP  P11 P11_c01.jpg scan_box=1321,954,1448,1042 size=700x485
2026-12-01 11:14:42 UTC  CROP  P11 P11_c02.jpg scan_box=1497,951,1638,1047 size=700x477
2026-12-01 11:14:42 UTC  CROP  P12 P12_c01.jpg scan_box=868,1330,962,1398 size=700x506
2026-12-01 11:14:53 UTC  CROP  P13 P13_c01.jpg scan_box=818,1434,1045,1511 size=700x237
2026-12-01 11:14:53 UTC  CROP  P14 P14_c01.jpg scan_box=967,1556,1093,1632 size=700x422
2026-12-01 11:14:54 UTC  CROP  P15 P15_c01.jpg scan_box=726,1667,1082,1764 size=700x191 on=G05
2026-12-01 11:14:54 UTC  CROP  P16 P16_c01.jpg scan_box=568,1796,1064,1909 size=700x159 on=page.jpg
2026-12-01 11:14:54 UTC  CROP  P16 P16_c02.jpg scan_box=1012,1796,1588,1921 size=700x152 on=page.jpg
2026-12-01 11:15:02 UTC  CROP  P16 P16_c03.jpg scan_box=884,1888,1288,2009 size=700x210 on=page.jpg
2026-12-01 11:15:02 UTC  CROP  P16 P16_c04.jpg scan_box=1260,1876,1604,2001 size=700x254 on=page.jpg
2026-12-01 11:15:03 UTC  CROP  P17 P17_c01.jpg scan_box=1077,1979,1278,2067 size=700x306 on=G06
2026-12-01 11:15:03 UTC  CROP  P18 P18_c01.jpg scan_box=600,2035,913,2109 size=700x165 on=G06
2026-12-01 11:15:03 UTC  CROP  P19 P19_c01.jpg scan_box=752,2093,904,2169 size=700x350 on=G07
2026-12-01 11:15:22 UTC  CROP  P20 P20_c01.jpg scan_box=624,2190,837,2256 size=700x217 on=G07
2026-12-01 11:15:22 UTC  CROP  P20 P20_c02.jpg scan_box=839,2188,1105,2255 size=700x176 on=G07
2026-12-01 11:15:22 UTC  CROP  P20 P20_c03.jpg scan_box=1101,2170,1230,2254 size=700x456 on=G07
2026-12-01 11:15:23 UTC  CROP  P21 P21_c01.jpg scan_box=304,2220,772,2353 size=700x199 on=page.jpg
2026-12-01 11:15:23 UTC  CROP  P21 P21_c02.jpg scan_box=752,2220,1304,2353 size=700x169 on=page.jpg
2026-12-01 11:15:38 UTC  CROP  P18 P18_c02.jpg scan_box=784,2038,880,2106 size=700x496 on=G06
2026-12-01 11:15:38 UTC  CROP  P03 P03_c02.jpg scan_box=1415,507,1510,545 size=700x280 on=G01
2026-12-01 11:15:38 UTC  CROP  P21 P21_c03.jpg scan_box=828,2252,1088,2345 size=700x250 on=page.jpg
2026-12-01 11:15:39 UTC  CROP  P16 P16_c05.jpg scan_box=944,1792,1224,1917 size=700x312 on=page.jpg
2026-12-01 11:15:39 UTC  CROP  P01 P01_c02.jpg scan_box=980,384,1068,435 size=700x406 on=G01
2026-12-01 11:16:10 UTC  CROP  P02 P02_c02.jpg scan_box=1038,463,1406,560 size=700x185 on=G01
2026-12-01 11:16:10 UTC  CROP  P06 P06_c04.jpg scan_box=957,834,1041,924 size=653x700 on=G03
2026-12-01 11:16:11 UTC  CROP  P14 P14_c02.jpg scan_box=967,1556,1076,1629 size=700x469 on=G04
2026-12-01 11:16:11 UTC  CROP  P17 P17_c02.jpg scan_box=1133,2026,1257,2067 size=700x231 on=G06
2026-12-01 11:16:37 UTC  READINGS  places=21 letters=32 seen_sha256=15cd4988001443e945b759483d4ae693ac13e78db0d54ec4a69a428af26af884
2026-12-01 11:17:38 UTC  CROP  P12 P12_c02.jpg scan_box=867,1336,943,1387 size=700x470 on=G04
2026-12-01 11:17:39 UTC  CROP  P17 P17_c03.jpg scan_box=1095,1991,1261,2061 size=700x295 on=G06
2026-12-01 11:17:39 UTC  CROP  P21 P21_c04.jpg scan_box=828,2236,1092,2353 size=700x310 on=page.jpg
2026-12-01 11:18:51 UTC  APPLY  places=21 changed=9 page_sha256=19b7f50f7fb235db49ac76183caefa972e60bb0aebc6a415e723102c5766febf answers_sha256=ad0c5ca61abc47b8e96dac5e0c42a399342a754071833ed714a73a91e9c6ccd8 unknown_commands=1
2026-12-01 11:19:02 UTC  APPLY  places=21 changed=9 page_sha256=54ebf0f8cd9b17145ed4af57392ba6c5fb1017c9cd6e8b29ba34342b602a744c answers_sha256=c8a4a36b3ecc57e4bb4681463b1c2213eb95a972f05f6cb4fe505edce4e12543 unknown_commands=1
2026-12-01 11:19:20 UTC  DONE  all conditions hold
2026-12-01 11:19:25 UTC  DONE  all conditions hold
```
