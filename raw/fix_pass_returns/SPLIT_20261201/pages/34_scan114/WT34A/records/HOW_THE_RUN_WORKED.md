# How the run worked: WT34A_34_114

Model and effort: GPT-6.2 Sol at reasoning effort max (ChatGPT Work), run WT34A_34_114

Page: cote 34, scan 114. Written by tools/done.py from out/progress.log, 2026-12-01 14:38:42 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 7 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 8 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| PLAIN | 3 |
| SKELETON | 4 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 9 |
| medium | 8 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 14:14:11 UTC  PLACES  places=17 pictures=4 his=0 placed_by_map=17
2026-12-01 14:14:44 UTC  CROP  P01 P01_c01.jpg scan_box=663,61,870,135 size=700x250
2026-12-01 14:14:44 UTC  CROP  P07 P07_c01.jpg scan_box=1199,599,1314,682 size=700x505
2026-12-01 14:14:45 UTC  CROP  P08 P08_c01.jpg scan_box=972,697,1063,753 size=700x431
2026-12-01 14:14:45 UTC  CROP  P11 P11_c01.jpg scan_box=287,761,409,834 size=700x419
2026-12-01 14:14:45 UTC  CROP  P11 P11_c02.jpg scan_box=434,763,698,832 size=700x183
2026-12-01 14:14:45 UTC  CROP  P12 P12_c01.jpg scan_box=294,857,364,933 size=645x700
2026-12-01 14:14:45 UTC  CROP  P13 P13_c01.jpg scan_box=554,829,813,949 size=700x324
2026-12-01 14:14:45 UTC  CROP  P15 P15_c01.jpg scan_box=533,958,632,1026 size=700x481
2026-12-01 14:14:46 UTC  CROP  P16 P16_c01.jpg scan_box=640,948,719,1030 size=674x700
2026-12-01 14:14:46 UTC  CROP  P17 P17_c01.jpg scan_box=1059,921,1355,1005 size=700x199
2026-12-01 14:14:46 UTC  CROP  P18 P18_c01.jpg scan_box=1400,938,1506,989 size=700x337
2026-12-01 14:14:46 UTC  CROP  P20 P20_c01.jpg scan_box=1534,1007,1678,1076 size=700x335
2026-12-01 14:14:46 UTC  CROP  P24 P24_c01.jpg scan_box=303,1247,576,1310 size=700x162
2026-12-01 14:14:46 UTC  CROP  P27 P27_c01.jpg scan_box=305,1395,435,1458 size=700x339
2026-12-01 14:14:47 UTC  CROP  P28 P28_c01.jpg scan_box=633,1376,810,1463 size=700x344
2026-12-01 14:14:47 UTC  CROP  P28 P28_c02.jpg scan_box=845,1391,994,1455 size=700x301
2026-12-01 14:14:47 UTC  CROP  P29 P29_c01.jpg scan_box=690,1563,1022,1626 size=700x133
2026-12-01 14:14:47 UTC  CROP  P30 P30_c01.jpg scan_box=866,1632,1016,1697 size=700x303
2026-12-01 14:14:47 UTC  CROP  P33 P33_c01.jpg scan_box=1305,1788,1537,1875 size=700x262
2026-12-01 14:15:17 UTC  CROP  P11 P11_c03.jpg scan_box=287,794,413,872 size=700x433 on=G02
2026-12-01 14:15:17 UTC  CROP  P11 P11_c04.jpg scan_box=426,787,692,869 size=700x216 on=G02
2026-12-01 14:15:17 UTC  CROP  P12 P12_c02.jpg scan_box=293,880,379,963 size=700x676 on=G02
2026-12-01 14:15:17 UTC  CROP  P17 P17_c02.jpg scan_box=1154,924,1362,1006 size=700x276 on=G02
2026-12-01 14:15:18 UTC  CROP  P29 P29_c02.jpg scan_box=829,1559,1005,1621 size=700x247 on=G03
2026-12-01 14:15:18 UTC  CROP  P30 P30_c02.jpg scan_box=899,1284,984,1365 size=700x667 on=G03
2026-12-01 14:15:18 UTC  CROP  P33 P33_c02.jpg scan_box=691,1827,754,1886 size=700x656 on=G04
2026-12-01 14:15:59 UTC  READINGS  places=17 letters=23 seen_sha256=49354f3f0a0618eb90930ecc049a4d8382170f5d1b787ceaf0564e8db85298cd
2026-12-01 14:16:35 UTC  CROP  P01 P01_c02.jpg scan_box=734,54,979,136 size=700x234 on=G01
2026-12-01 14:16:35 UTC  CROP  P11 P11_c05.jpg scan_box=1319,224,1398,278 size=700x478 on=G01
2026-12-01 14:16:35 UTC  CROP  P29 P29_c03.jpg scan_box=695,1566,782,1630 size=700x515 on=G03
2026-12-01 14:16:35 UTC  CROP  P29 P29_c04.jpg scan_box=764,1753,849,1814 size=700x502 on=G04
2026-12-01 14:16:36 UTC  CROP  P18 P18_c02.jpg scan_box=1053,1304,1233,1344 size=700x156 on=G03
2026-12-01 14:16:36 UTC  CROP  P18 P18_c03.jpg scan_box=1322,615,1431,669 size=700x347 on=G02
2026-12-01 14:17:11 UTC  CROP  P11 P11_c06.jpg scan_box=582,789,673,861 size=700x554 on=G02
2026-12-01 14:17:46 UTC  APPLY  places=17 changed=10 page_sha256=2bffa27ac7d88ba7b35e47edbfd3f1b1012a134e07672bba931f495333df9091 answers_sha256=2457ae4fb2eb7a8b1c69a1e751ea9f1532c65ef7569e6c61571654c8724a7454 unknown_commands=0
2026-12-01 14:17:46 UTC  DONE  all conditions hold
2026-12-01 14:36:27 UTC  DONE  all conditions hold
2026-12-01 14:38:39 UTC  READINGS  places=17 letters=23 seen_sha256=3ceae41b01af2854d6a9bb4fa9e1055ba1afccbbb7838debccd58ebc57c00fef
2026-12-01 14:38:39 UTC  APPLY  places=17 changed=10 page_sha256=2bffa27ac7d88ba7b35e47edbfd3f1b1012a134e07672bba931f495333df9091 answers_sha256=2457ae4fb2eb7a8b1c69a1e751ea9f1532c65ef7569e6c61571654c8724a7454 unknown_commands=0
2026-12-01 14:38:39 UTC  DONE  all conditions hold
2026-12-01 14:38:42 UTC  DONE  all conditions hold
```
