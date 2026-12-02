# How the run worked: Q73_05_73_029

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q73_05_73_029

Page: cote 73, scan 29. Written by tools/done.py from out/progress.log, 2026-12-02 09:27:34 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 32 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 37 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

32 places listed.

| by choice | places |
|---|---|
| a letter | 17 |
| mine | 8 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 1 |
| PLAIN | 2 |
| SENSE | 1 |
| SKELETON | 6 |
| STROKE | 15 |

| confidence | places |
|---|---|
| high | 22 |
| low | 4 |
| medium | 6 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 17 |
| kept, without a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:05:43 UTC  PLACES  places=32 pictures=7 his=0 placed_by_map=35
2026-12-02 09:08:43 UTC  CROP  P01 P01_c01.jpg scan_box=710,24,845,88 size=700x332
2026-12-02 09:08:44 UTC  CROP  P02 P02_c01.jpg scan_box=1207,16,1331,92 size=700x429
2026-12-02 09:08:44 UTC  CROP  P03 P03_c01.jpg scan_box=940,85,1169,180 size=700x290
2026-12-02 09:08:44 UTC  CROP  P05 P05_c01.jpg scan_box=963,206,1217,303 size=700x267
2026-12-02 09:08:44 UTC  CROP  P05 P05_c02.jpg scan_box=1214,211,1594,306 size=700x175
2026-12-02 09:08:44 UTC  CROP  P06 P06_c01.jpg scan_box=564,299,860,381 size=700x194
2026-12-02 09:08:44 UTC  CROP  P08 P08_c01.jpg scan_box=1163,364,1448,449 size=700x209
2026-12-02 09:08:44 UTC  CROP  P09 P09_c01.jpg scan_box=321,560,816,643 size=700x117
2026-12-02 09:08:45 UTC  CROP  P13 P13_c01.jpg scan_box=693,649,1011,765 size=700x255
2026-12-02 09:08:45 UTC  CROP  P15 P15_c01.jpg scan_box=914,866,1409,985 size=700x168
2026-12-02 09:08:45 UTC  CROP  P17 P17_c01.jpg scan_box=557,1110,709,1231 size=700x557
2026-12-02 09:08:45 UTC  CROP  P18 P18_c01.jpg scan_box=1344,1242,1652,1426 size=700x418
2026-12-02 09:08:45 UTC  CROP  P18 P18_c02.jpg scan_box=572,1233,718,1336 size=700x494
2026-12-02 09:08:45 UTC  CROP  P19 P19_c01.jpg scan_box=333,1367,447,1486 size=671x700 on=G04
2026-12-02 09:08:46 UTC  CROP  P21 P21_c01.jpg scan_box=524,1405,903,1500 size=700x175
2026-12-02 09:08:46 UTC  CROP  P23 P23_c01.jpg scan_box=947,1407,1241,1500 size=700x221
2026-12-02 09:10:19 UTC  CROP  P26 P26_c01.jpg scan_box=1222,1501,1420,1639 size=700x488
2026-12-02 09:10:19 UTC  CROP  P27 P27_c01.jpg scan_box=458,1662,604,1738 size=700x364
2026-12-02 09:10:20 UTC  CROP  P28 P28_c01.jpg scan_box=631,1650,890,1739 size=700x241
2026-12-02 09:10:20 UTC  CROP  P30 P30_c01.jpg scan_box=1310,1630,1386,1728 size=543x700
2026-12-02 09:10:20 UTC  CROP  P33 P33_c01.jpg scan_box=667,1860,1212,1967 size=700x137
2026-12-02 09:10:20 UTC  CROP  P34 P34_c01.jpg scan_box=1376,1875,1651,1968 size=700x237
2026-12-02 09:10:20 UTC  CROP  P35 P35_c01.jpg scan_box=764,2017,910,2141 size=700x595
2026-12-02 09:10:21 UTC  CROP  P36 P36_c01.jpg scan_box=978,2080,1539,2172 size=700x115
2026-12-02 09:10:21 UTC  CROP  P36 P36_c02.jpg scan_box=1125,2174,1533,2257 size=700x142
2026-12-02 09:10:21 UTC  CROP  P37 P37_c01.jpg scan_box=492,2154,927,2261 size=700x172
2026-12-02 09:10:21 UTC  CROP  P38 P38_c01.jpg scan_box=639,2209,788,2301 size=700x432
2026-12-02 09:10:21 UTC  CROP  P39 P39_c01.jpg scan_box=1047,2222,1128,2305 size=683x700
2026-12-02 09:10:22 UTC  CROP  P40 P40_c01.jpg scan_box=1108,2225,1242,2301 size=700x397
2026-12-02 09:10:22 UTC  CROP  P41 P41_c01.jpg scan_box=1373,2265,1670,2341 size=700x179
2026-12-02 09:10:22 UTC  CROP  P46 P46_c01.jpg scan_box=18,1780,417,2038 size=700x453 on=G05
2026-12-02 09:10:22 UTC  CROP  P46 P46_c02.jpg scan_box=33,1951,418,2258 size=700x558
2026-12-02 09:10:22 UTC  CROP  P46 P46_c03.jpg scan_box=149,2186,492,2353 size=700x341
2026-12-02 09:11:53 UTC  CROP  P05 P05_c03.jpg scan_box=1424,218,1588,303 size=700x363
2026-12-02 09:11:54 UTC  CROP  P36 P36_c03.jpg scan_box=1058,2094,1286,2171 size=700x236
2026-12-02 09:11:54 UTC  CROP  P36 P36_c04.jpg scan_box=1301,2185,1565,2259 size=700x196
2026-12-02 09:11:54 UTC  CROP  P41 P41_c02.jpg scan_box=1378,2269,1512,2329 size=700x313
2026-12-02 09:13:26 UTC  READINGS  places=32 letters=61 seen_sha256=9449e073a359441ceec1de0e57a86bb80d6aea1394844d30c794eca9546a9104
2026-12-02 09:16:53 UTC  CROP  P46 P46_c04.jpg scan_box=215,2150,577,2353 size=700x393
2026-12-02 09:22:26 UTC  APPLY  places=32 changed=11 page_sha256=b2f604899b67bdfe1dfec8d8b735c5df3f2ea298bf8f284578c5abee6aca51d2 answers_sha256=864716540783fb816b92fccf496dc0bd5760ccef458f13fe132075318511e0e5 unknown_commands=0
2026-12-02 09:22:26 UTC  DONE  all conditions hold
2026-12-02 09:27:34 UTC  DONE  all conditions hold
```
