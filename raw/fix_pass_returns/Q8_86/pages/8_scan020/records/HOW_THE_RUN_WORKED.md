# How the run worked: Q8_86_8_020

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q8_86_8_020

Page: cote 8, scan 20. Written by tools/done.py from out/progress.log, 2026-12-03 08:42:35 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 33 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 41 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

33 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 15 |
| open | 11 |

| decided by | places |
|---|---|
| INK | 9 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 9 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 21 |
| medium | 12 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 24 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:34:09 UTC  PLACES  places=33 pictures=4 his=0 placed_by_map=30
2026-12-03 08:35:15 UTC  CROP  P01 P01_c01.jpg scan_box=209,58,512,304 size=700x568
2026-12-03 08:35:15 UTC  CROP  P02 P02_c01.jpg scan_box=835,66,1054,158 size=700x294
2026-12-03 08:35:16 UTC  CROP  P03 P03_c01.jpg scan_box=714,317,1121,414 size=700x167
2026-12-03 08:35:16 UTC  CROP  P03 P03_c02.jpg scan_box=1072,291,1560,409 size=700x169
2026-12-03 08:35:16 UTC  CROP  P04 P04_c01.jpg scan_box=62,441,303,509 size=700x198
2026-12-03 08:35:16 UTC  CROP  P04 P04_c02.jpg scan_box=427,422,657,489 size=700x204
2026-12-03 08:35:16 UTC  CROP  P05 P05_c01.jpg scan_box=742,448,851,636 size=406x700
2026-12-03 08:35:16 UTC  CROP  P06 P06_c01.jpg scan_box=1064,417,1443,631 size=700x395
2026-12-03 08:35:16 UTC  CROP  P06 P06_c02.jpg scan_box=1133,569,1469,733 size=700x342
2026-12-03 08:35:17 UTC  CROP  P07 P07_c01.jpg scan_box=274,579,514,676 size=700x283
2026-12-03 08:35:17 UTC  CROP  P08 P08_c01.jpg scan_box=76,590,709,709 size=700x132
2026-12-03 08:35:17 UTC  CROP  P09 P09_c01.jpg scan_box=985,769,1393,960 size=700x328
2026-12-03 08:35:17 UTC  CROP  P10 P10_c01.jpg scan_box=242,817,439,960 size=700x508
2026-12-03 08:35:17 UTC  CROP  P11 P11_c01.jpg scan_box=118,946,432,1020 size=700x165
2026-12-03 08:35:17 UTC  CROP  P11 P11_c02.jpg scan_box=437,912,755,988 size=700x167
2026-12-03 08:35:17 UTC  CROP  P12 P12_c01.jpg scan_box=204,1010,750,1146 size=700x174
2026-12-03 08:35:18 UTC  CROP  P13 P13_c01.jpg scan_box=302,1708,652,1841 size=700x266 on=G03
2026-12-03 08:35:18 UTC  CROP  P14 P14_c01.jpg scan_box=596,1218,829,1301 size=700x249
2026-12-03 08:35:18 UTC  CROP  P15 P15_c01.jpg scan_box=778,1185,1119,1449 size=700x542 on=G03
2026-12-03 08:35:18 UTC  CROP  P16 P16_c01.jpg scan_box=1314,1333,1682,1600 size=700x508
2026-12-03 08:35:18 UTC  CROP  P16 P16_c02.jpg scan_box=1314,999,1682,1330 size=700x630
2026-12-03 08:35:49 UTC  CROP  P02 P02_c02.jpg scan_box=705,224,1336,311 size=700x97
2026-12-03 08:35:49 UTC  CROP  P13 P13_c02.jpg scan_box=251,1157,593,1375 size=700x446 on=G03
2026-12-03 08:35:49 UTC  CROP  P16 P16_c03.jpg scan_box=1138,1244,1447,1681 size=495x700
2026-12-03 08:35:50 UTC  CROP  P17 P17_c01.jpg scan_box=464,1432,605,1511 size=700x392
2026-12-03 08:35:50 UTC  CROP  P18 P18_c01.jpg scan_box=276,1495,769,1601 size=700x151
2026-12-03 08:35:50 UTC  CROP  P19 P19_c01.jpg scan_box=315,1585,957,1671 size=700x94
2026-12-03 08:35:50 UTC  CROP  P21 P21_c01.jpg scan_box=806,1637,884,1693 size=700x503
2026-12-03 08:35:50 UTC  CROP  P22 P22_c01.jpg scan_box=893,1627,1012,1689 size=700x365
2026-12-03 08:35:50 UTC  CROP  P23 P23_c01.jpg scan_box=604,1679,1063,1767 size=700x134
2026-12-03 08:35:50 UTC  CROP  P24 P24_c01.jpg scan_box=1038,1648,1451,1752 size=700x176
2026-12-03 08:35:51 UTC  CROP  P25 P25_c01.jpg scan_box=1429,1643,1523,1731 size=700x655
2026-12-03 08:35:51 UTC  CROP  P27 P27_c01.jpg scan_box=268,1774,962,1888 size=700x115
2026-12-03 08:35:51 UTC  CROP  P28 P28_c01.jpg scan_box=916,1766,1243,1846 size=700x171
2026-12-03 08:35:51 UTC  CROP  P29 P29_c01.jpg scan_box=452,1863,1152,1952 size=700x89
2026-12-03 08:35:51 UTC  CROP  P30 P30_c01.jpg scan_box=444,1935,1029,2040 size=700x126
2026-12-03 08:35:51 UTC  CROP  P31 P31_c01.jpg scan_box=335,316,540,420 size=700x355 on=G01
2026-12-03 08:35:52 UTC  CROP  P32 P32_c01.jpg scan_box=769,918,990,1038 size=700x380 on=G02
2026-12-03 08:35:52 UTC  CROP  P33 P33_c01.jpg scan_box=185,1306,323,1449 size=676x700 on=G03
2026-12-03 08:35:52 UTC  CROP  P34 P34_c01.jpg scan_box=790,1008,1278,1151 size=700x205 on=G02
2026-12-03 08:35:52 UTC  CROP  P35 P35_c01.jpg scan_box=1220,1807,1671,1898 size=700x141 on=G04
2026-12-03 08:38:35 UTC  READINGS  places=33 letters=64 seen_sha256=cf34360b9bc7e306d2905a7478c6f36e50754028568d198cc6007cd3ee74470c
2026-12-03 08:40:06 UTC  CROP  P06 P06_c03.jpg scan_box=1024,467,1204,596 size=700x502 on=G01
2026-12-03 08:40:06 UTC  CROP  P31 P31_c02.jpg scan_box=782,918,989,1042 size=700x419 on=G02
2026-12-03 08:40:06 UTC  CROP  P32 P32_c02.jpg scan_box=789,1012,1314,1198 size=700x248 on=G02
2026-12-03 08:42:35 UTC  APPLY  places=33 changed=24 page_sha256=65178f3ea8c37a3121490d74a256df745b4677683f8ee18593f4a3a8ede7043a answers_sha256=a6360c9887d8d5ab80e3875a8bf4ee6bbc9104ffd1c4c4803734dc7a9517fb3c unknown_commands=0
2026-12-03 08:42:35 UTC  DONE  all conditions hold
```
