# How the run worked: Q156x8_23_156-8_118

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x8_23_156-8_118

Page: cote 156-8, scan 118. Written by tools/done.py from out/progress.log, 2026-12-03 14:49:36 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 34 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 40 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

34 places listed.

| by choice | places |
|---|---|
| a letter | 18 |
| mine | 9 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 4 |
| SKELETON | 8 |
| STROKE | 14 |

| confidence | places |
|---|---|
| high | 27 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 20 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:27:13 UTC  PLACES  places=34 pictures=6 his=0 placed_by_map=32
2026-12-03 14:29:40 UTC  CROP  P01 P01_c01.jpg scan_box=1292,47,1520,188 size=700x433
2026-12-03 14:29:40 UTC  CROP  P02 P02_c01.jpg scan_box=398,277,628,387 size=700x335
2026-12-03 14:29:40 UTC  CROP  P03 P03_c01.jpg scan_box=890,231,1365,346 size=700x169
2026-12-03 14:29:41 UTC  CROP  P04 P04_c01.jpg scan_box=679,355,1166,466 size=700x160
2026-12-03 14:29:41 UTC  CROP  P04 P04_c02.jpg scan_box=1167,355,1493,466 size=700x238
2026-12-03 14:29:41 UTC  CROP  P05 P05_c01.jpg scan_box=597,480,892,595 size=700x273
2026-12-03 14:29:41 UTC  CROP  P06 P06_c01.jpg scan_box=1332,457,1638,520 size=700x144
2026-12-03 14:29:41 UTC  CROP  P07 P07_c01.jpg scan_box=324,596,418,723 size=518x700
2026-12-03 14:29:41 UTC  CROP  P08 P08_c01.jpg scan_box=1308,560,1391,616 size=700x472
2026-12-03 14:29:42 UTC  CROP  P09 P09_c01.jpg scan_box=304,746,380,843 size=548x700 on=G02
2026-12-03 14:29:42 UTC  CROP  P10 P10_c01.jpg scan_box=44,496,238,649 size=700x552 on=M01
2026-12-03 14:29:42 UTC  CROP  P12 P12_c01.jpg scan_box=24,598,237,810 size=700x697 on=M01
2026-12-03 14:29:42 UTC  CROP  P13 P13_c01.jpg scan_box=993,851,1296,964 size=700x261
2026-12-03 14:29:42 UTC  CROP  P15 P15_c01.jpg scan_box=1397,1105,1660,1212 size=700x285 on=G03
2026-12-03 14:29:42 UTC  CROP  P17 P17_c01.jpg scan_box=293,1421,688,1534 size=700x200
2026-12-03 14:29:42 UTC  CROP  P18 P18_c01.jpg scan_box=980,1410,1146,1488 size=700x329
2026-12-03 14:29:43 UTC  CROP  P20 P20_c01.jpg scan_box=1062,1568,1156,1653 size=700x633
2026-12-03 14:29:43 UTC  CROP  P21 P21_c01.jpg scan_box=1323,1558,1465,1633 size=700x370
2026-12-03 14:30:40 UTC  CROP  P22 P22_c01.jpg scan_box=1275,1647,1354,1713 size=700x585
2026-12-03 14:30:40 UTC  CROP  P23 P23_c01.jpg scan_box=1537,1583,1644,1743 size=468x700
2026-12-03 14:30:40 UTC  CROP  P24 P24_c01.jpg scan_box=299,1757,819,1879 size=700x164
2026-12-03 14:30:40 UTC  CROP  P25 P25_c01.jpg scan_box=961,1782,1627,1925 size=700x150
2026-12-03 14:30:40 UTC  CROP  P25 P25_c02.jpg scan_box=302,1945,503,2049 size=700x362
2026-12-03 14:30:40 UTC  CROP  P26 P26_c01.jpg scan_box=594,1915,896,2026 size=700x257 on=G05
2026-12-03 14:30:40 UTC  CROP  P26 P26_c02.jpg scan_box=1330,1887,1525,2001 size=700x409 on=G05
2026-12-03 14:30:41 UTC  CROP  P27 P27_c01.jpg scan_box=932,2007,1149,2075 size=700x219 on=G05
2026-12-03 14:30:41 UTC  CROP  P28 P28_c01.jpg scan_box=1316,1966,1440,2060 size=700x531
2026-12-03 14:30:41 UTC  CROP  P29 P29_c01.jpg scan_box=422,2102,828,2174 size=700x124
2026-12-03 14:30:41 UTC  CROP  P30 P30_c01.jpg scan_box=921,2039,1226,2144 size=700x241
2026-12-03 14:30:41 UTC  CROP  P31 P31_c01.jpg scan_box=1256,2058,1550,2125 size=700x160
2026-12-03 14:30:41 UTC  CROP  P31 P31_c02.jpg scan_box=307,2157,658,2250 size=700x185
2026-12-03 14:30:41 UTC  CROP  P32 P32_c01.jpg scan_box=548,2143,1014,2208 size=700x98
2026-12-03 14:30:42 UTC  CROP  P32 P32_c02.jpg scan_box=962,2112,1444,2207 size=700x138
2026-12-03 14:30:42 UTC  CROP  P33 P33_c01.jpg scan_box=394,2236,501,2303 size=700x438
2026-12-03 14:30:42 UTC  CROP  P34 P34_c01.jpg scan_box=697,2245,789,2328 size=700x632
2026-12-03 14:30:42 UTC  CROP  P35 P35_c01.jpg scan_box=1363,2207,1584,2283 size=700x241
2026-12-03 14:30:42 UTC  CROP  P36 P36_c01.jpg scan_box=10,1596,346,1887 size=700x606 on=G04
2026-12-03 14:30:42 UTC  CROP  P37 P37_c01.jpg scan_box=23,133,312,416 size=700x685
2026-12-03 14:30:42 UTC  CROP  P37 P37_c02.jpg scan_box=7,324,258,579 size=689x700
2026-12-03 14:30:43 UTC  CROP  P38 P38_c01.jpg scan_box=2,491,247,861 size=464x700
2026-12-03 14:33:56 UTC  READINGS  places=34 letters=65 seen_sha256=1f1af614c8c0e977e14c05bfc09c12b337688d95fe8871b357a0d01f602e9aa0
2026-12-03 14:37:21 UTC  CROP  X01 X01_c01.jpg scan_box=1534,1608,1620,1701 size=647x700 on=G04
2026-12-03 14:40:37 UTC  APPLY  places=34 changed=15 page_sha256=03e2817d0d4d35e14a0d5ad40b3395f585900be8530c432118ac483807d5843a answers_sha256=5bb983ecb7ffad30aa67dabe84dda2eaf35f47994b0ba67acfde4c7ac8954e7a unknown_commands=0
2026-12-03 14:40:37 UTC  DONE  all conditions hold
2026-12-03 14:49:36 UTC  DONE  all conditions hold
```
