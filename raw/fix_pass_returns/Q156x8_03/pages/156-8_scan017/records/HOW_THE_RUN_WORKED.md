# How the run worked: Q156x8_03_156-8_017

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x8_03_156-8_017

Page: cote 156-8, scan 17. Written by tools/done.py from out/progress.log, 2026-12-03 09:10:23 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 6 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 5 |
| PLAIN | 1 |
| SKELETON | 7 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 18 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| changed, without a close-up | 1 |
| kept, on a close-up | 11 |

Changed without a close-up: P05 (none (G01 x0.85)).

## The log

```
2026-12-03 09:03:18 UTC  PLACES  places=23 pictures=4 his=0 placed_by_map=27
2026-12-03 09:04:24 UTC  CROP  P01 P01_c01.jpg scan_box=550,77,632,141 size=700x546
2026-12-03 09:04:24 UTC  CROP  P02 P02_c01.jpg scan_box=1486,68,1582,142 size=700x540
2026-12-03 09:04:24 UTC  CROP  P03 P03_c01.jpg scan_box=246,305,562,415 size=700x244
2026-12-03 09:04:24 UTC  CROP  P04 P04_c01.jpg scan_box=879,294,964,371 size=700x634
2026-12-03 09:04:25 UTC  CROP  P06 P06_c01.jpg scan_box=857,405,1461,546 size=700x163
2026-12-03 09:04:25 UTC  CROP  P07 P07_c01.jpg scan_box=297,822,427,905 size=700x447
2026-12-03 09:04:25 UTC  CROP  P08 P08_c01.jpg scan_box=309,916,449,1012 size=700x480
2026-12-03 09:04:25 UTC  CROP  P10 P10_c01.jpg scan_box=324,1082,525,1185 size=700x359
2026-12-03 09:04:25 UTC  CROP  P12 P12_c01.jpg scan_box=1446,1016,1574,1093 size=700x421
2026-12-03 09:04:25 UTC  CROP  P13 P13_c01.jpg scan_box=374,1196,525,1277 size=700x375
2026-12-03 09:04:25 UTC  CROP  P14 P14_c01.jpg scan_box=669,1151,805,1240 size=700x458
2026-12-03 09:04:26 UTC  CROP  P16 P16_c01.jpg scan_box=875,1259,1049,1345 size=700x346
2026-12-03 09:04:26 UTC  CROP  P18 P18_c01.jpg scan_box=485,1461,671,1563 size=700x384
2026-12-03 09:04:26 UTC  CROP  P19 P19_c01.jpg scan_box=304,1543,1028,1640 size=700x94
2026-12-03 09:04:26 UTC  CROP  P20 P20_c01.jpg scan_box=801,1662,1007,1745 size=700x282
2026-12-03 09:04:26 UTC  CROP  P21 P21_c01.jpg scan_box=1341,1642,1522,1720 size=700x302
2026-12-03 09:04:26 UTC  CROP  P22 P22_c01.jpg scan_box=316,1751,589,1863 size=700x287
2026-12-03 09:04:26 UTC  CROP  P23 P23_c01.jpg scan_box=1236,1719,1396,1792 size=700x319
2026-12-03 09:04:27 UTC  CROP  P24 P24_c01.jpg scan_box=642,1831,799,1914 size=700x370
2026-12-03 09:04:27 UTC  CROP  P25 P25_c01.jpg scan_box=501,1912,995,2026 size=700x162
2026-12-03 09:04:27 UTC  CROP  P25 P25_c02.jpg scan_box=1023,1881,1189,2005 size=700x523
2026-12-03 09:04:27 UTC  CROP  P25 P25_c03.jpg scan_box=563,2039,659,2115 size=700x554
2026-12-03 09:04:27 UTC  CROP  P26 P26_c01.jpg scan_box=317,2143,476,2245 size=700x449
2026-12-03 09:04:27 UTC  CROP  P27 P27_c01.jpg scan_box=1392,2128,1556,2248 size=700x512
2026-12-03 09:05:21 UTC  CROP  P25 P25_c04.jpg scan_box=1249,1990,1393,2070 size=700x389
2026-12-03 09:05:21 UTC  CROP  X01 X01_c01.jpg scan_box=1368,1354,1562,1442 size=700x318 on=G03
2026-12-03 09:06:02 UTC  READINGS  places=23 letters=45 seen_sha256=78c38972a3f38c4721387543b21c9bf7e4bcaaf0c867d5d01bc5cd616a74592c
2026-12-03 09:07:38 UTC  CROP  X02 X02_c01.jpg scan_box=317,1794,533,1878 size=700x272 on=G03
2026-12-03 09:10:23 UTC  APPLY  places=23 changed=13 page_sha256=cc2a32b66fc603598cac7e9caeb7ba1f633db60258c45649c2c83f5e9004402f answers_sha256=49ac6c7bfece257909eb2209b017fa68b0d2ff76463f92cf3abb43b3f5fd8734 unknown_commands=0
2026-12-03 09:10:23 UTC  DONE  all conditions hold
```
