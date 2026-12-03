# How the run worked: Q156x2_01_156-2_004

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x2_01_156-2_004

Page: cote 156-2, scan 4. Written by tools/done.py from out/progress.log, 2026-12-03 12:05:56 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 34 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 31 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

34 places listed.

| by choice | places |
|---|---|
| a letter | 24 |
| mine | 7 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 6 |
| SENSE | 1 |
| SKELETON | 7 |
| STROKE | 16 |

| confidence | places |
|---|---|
| high | 28 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 20 |
| kept, without a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 11:57:57 UTC  PLACES  places=34 pictures=5 his=0 placed_by_map=31
2026-12-03 11:59:14 UTC  CROP  P02 P02_c01.jpg scan_box=197,160,363,237 size=700x325
2026-12-03 11:59:14 UTC  CROP  P03 P03_c01.jpg scan_box=792,99,1397,264 size=700x191
2026-12-03 11:59:14 UTC  CROP  P03 P03_c02.jpg scan_box=1366,59,1644,253 size=700x488
2026-12-03 11:59:15 UTC  CROP  P04 P04_c01.jpg scan_box=570,262,746,345 size=700x330
2026-12-03 11:59:15 UTC  CROP  P05 P05_c01.jpg scan_box=846,262,958,336 size=700x462
2026-12-03 11:59:15 UTC  CROP  P08 P08_c01.jpg scan_box=377,326,554,432 size=700x419
2026-12-03 11:59:15 UTC  CROP  P10 P10_c01.jpg scan_box=206,628,1018,705 size=700x66
2026-12-03 11:59:15 UTC  CROP  P12 P12_c01.jpg scan_box=769,683,902,756 size=700x384
2026-12-03 11:59:15 UTC  CROP  P13 P13_c01.jpg scan_box=201,754,443,834 size=700x231
2026-12-03 11:59:15 UTC  CROP  P14 P14_c01.jpg scan_box=341,767,603,873 size=700x283
2026-12-03 11:59:16 UTC  CROP  P15 P15_c01.jpg scan_box=1155,748,1337,877 size=700x496
2026-12-03 11:59:16 UTC  CROP  P16 P16_c01.jpg scan_box=1382,775,1667,878 size=700x253
2026-12-03 11:59:16 UTC  CROP  P17 P17_c01.jpg scan_box=96,832,270,970 size=700x555
2026-12-03 11:59:16 UTC  CROP  P18 P18_c01.jpg scan_box=469,1104,714,1203 size=700x283
2026-12-03 11:59:16 UTC  CROP  P19 P19_c01.jpg scan_box=1177,1140,1573,1251 size=700x196
2026-12-03 11:59:16 UTC  CROP  P20 P20_c01.jpg scan_box=960,1379,1456,1455 size=700x107
2026-12-03 11:59:17 UTC  CROP  P21 P21_c01.jpg scan_box=796,1427,1401,1600 size=700x200
2026-12-03 11:59:17 UTC  CROP  P23 P23_c01.jpg scan_box=822,1740,1010,1834 size=700x350
2026-12-03 11:59:17 UTC  CROP  P24 P24_c01.jpg scan_box=968,1674,1382,1816 size=700x240
2026-12-03 11:59:17 UTC  CROP  P24 P24_c02.jpg scan_box=1357,1626,1668,1778 size=700x342
2026-12-03 11:59:17 UTC  CROP  P25 P25_c01.jpg scan_box=48,1890,399,2027 size=700x273
2026-12-03 11:59:17 UTC  CROP  P26 P26_c01.jpg scan_box=940,1970,1227,2063 size=700x227 on=G04
2026-12-03 11:59:18 UTC  CROP  P27 P27_c01.jpg scan_box=1281,1922,1527,2029 size=700x304
2026-12-03 11:59:18 UTC  CROP  P30 P30_c01.jpg scan_box=698,2167,1255,2277 size=700x138
2026-12-03 11:59:18 UTC  CROP  P32 P32_c01.jpg scan_box=31,1091,503,1769 size=487x700 on=page.jpg
2026-12-03 11:59:18 UTC  CROP  P33 P33_c01.jpg scan_box=438,1127,857,1578 size=650x700 on=page.jpg
2026-12-03 11:59:18 UTC  CROP  P35 P35_c01.jpg scan_box=18,1239,465,1628 size=700x609 on=G03
2026-12-03 11:59:18 UTC  CROP  P36 P36_c01.jpg scan_box=302,1197,668,1585 size=660x700 on=G03
2026-12-03 11:59:18 UTC  CROP  P38 P38_c01.jpg scan_box=357,1173,827,1561 size=700x578 on=G03
2026-12-03 11:59:19 UTC  CROP  P39 P39_c01.jpg scan_box=769,2243,1648,2326 size=700x66 on=G04
2026-12-03 12:00:36 UTC  CROP  P19 P19_c02.jpg scan_box=1295,1152,1392,1234 size=700x592
2026-12-03 12:01:31 UTC  READINGS  places=34 letters=68 seen_sha256=bb94bdfdd3656a056df9b23f6f073109f3a4fe63decedeb66967f8d6ec88382b
2026-12-03 12:03:20 UTC  CROP  P09 P09_c01.jpg scan_box=167,444,356,548 size=700x385
2026-12-03 12:03:20 UTC  CROP  P33 P33_c02.jpg scan_box=939,1656,1480,1810 size=700x199 on=G04
2026-12-03 12:03:21 UTC  CROP  P36 P36_c02.jpg scan_box=1503,1737,1679,2164 size=289x700 on=page.jpg
2026-12-03 12:03:21 UTC  CROP  P38 P38_c02.jpg scan_box=32,1871,409,2046 size=700x325 on=G03
2026-12-03 12:03:21 UTC  CROP  X01 X01_c01.jpg scan_box=456,1105,751,1208 size=700x244 on=G02
2026-12-03 12:03:21 UTC  CROP  X02 X02_c01.jpg scan_box=1186,1722,1341,1826 size=700x470 on=G04
2026-12-03 12:05:43 UTC  APPLY-STOPPED  out/extra.tsv, row 2: that stretch lies inside a place of out/places.tsv; decide it in its row there.
2026-12-03 12:05:56 UTC  APPLY  places=34 changed=11 page_sha256=356b1f408f58a3252f6e82aa87cabe44da7a7ef786db519f3c63ef26dc9edafb answers_sha256=6e18333b6814b770f815eef3371ed5eba95c2f8470b3c4ab148abe6f068eef64 unknown_commands=0
2026-12-03 12:05:56 UTC  DONE  all conditions hold
```
