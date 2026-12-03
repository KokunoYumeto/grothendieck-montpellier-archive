# How the run worked: Q153_01_153_002

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q153_01_153_002

Page: cote 153, scan 2. Written by tools/done.py from out/progress.log, 2026-12-03 11:52:54 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 31 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 38 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

31 places listed.

| by choice | places |
|---|---|
| a letter | 19 |
| mine | 7 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 3 |
| PLAIN | 1 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 15 |

| confidence | places |
|---|---|
| high | 24 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 19 |

Changed without a close-up: none.

## The log

```
2026-12-03 11:44:20 UTC  PLACES  places=31 pictures=6 his=0 placed_by_map=37
2026-12-03 11:45:32 UTC  CROP  P03 P03_c01.jpg scan_box=59,221,161,296 size=700x515
2026-12-03 11:45:32 UTC  CROP  P06 P06_c01.jpg scan_box=937,215,1061,289 size=700x418
2026-12-03 11:45:32 UTC  CROP  P07 P07_c01.jpg scan_box=346,294,435,374 size=700x629
2026-12-03 11:45:33 UTC  CROP  P08 P08_c01.jpg scan_box=169,397,398,480 size=700x254
2026-12-03 11:45:33 UTC  CROP  P09 P09_c01.jpg scan_box=781,336,1057,414 size=700x198
2026-12-03 11:45:33 UTC  CROP  P09 P09_c02.jpg scan_box=1160,353,1540,465 size=700x206
2026-12-03 11:45:33 UTC  CROP  P10 P10_c01.jpg scan_box=636,725,785,929 size=511x700 on=G03
2026-12-03 11:45:33 UTC  CROP  P10 P10_c02.jpg scan_box=691,468,1426,547 size=700x75
2026-12-03 11:45:34 UTC  CROP  P11 P11_c01.jpg scan_box=578,927,910,1015 size=700x186 on=G03
2026-12-03 11:45:34 UTC  CROP  P12 P12_c01.jpg scan_box=1617,858,1941,1001 size=700x309
2026-12-03 11:45:34 UTC  CROP  P14 P14_c01.jpg scan_box=533,1039,869,1172 size=700x277 on=G04
2026-12-03 11:45:34 UTC  CROP  P15 P15_c01.jpg scan_box=1170,1030,1260,1124 size=670x700
2026-12-03 11:45:34 UTC  CROP  P16 P16_c01.jpg scan_box=1249,1061,1821,1166 size=700x128
2026-12-03 11:45:35 UTC  CROP  P19 P19_c01.jpg scan_box=1602,1155,1706,1229 size=700x498
2026-12-03 11:45:35 UTC  CROP  P20 P20_c01.jpg scan_box=1917,1151,1997,1231 size=700x700
2026-12-03 11:45:35 UTC  CROP  P21 P21_c01.jpg scan_box=797,1173,902,1260 size=700x580
2026-12-03 11:45:35 UTC  CROP  P22 P22_c01.jpg scan_box=291,1192,442,1354 size=652x700
2026-12-03 11:45:35 UTC  CROP  P23 P23_c01.jpg scan_box=345,1543,490,1667 size=700x599
2026-12-03 11:45:36 UTC  CROP  P24 P24_c01.jpg scan_box=1451,1720,1544,1819 size=658x700
2026-12-03 11:45:36 UTC  CROP  P26 P26_c01.jpg scan_box=1438,1848,1593,1946 size=700x443
2026-12-03 11:45:36 UTC  CROP  P27 P27_c01.jpg scan_box=1919,1774,2033,1871 size=700x596
2026-12-03 11:45:36 UTC  CROP  P28 P28_c01.jpg scan_box=1148,2181,1350,2304 size=700x426
2026-12-03 11:45:36 UTC  CROP  P29 P29_c01.jpg scan_box=1503,2189,1868,2304 size=700x221
2026-12-03 11:45:37 UTC  CROP  P30 P30_c01.jpg scan_box=952,2278,1204,2403 size=700x347
2026-12-03 11:45:37 UTC  CROP  P31 P31_c01.jpg scan_box=53,2082,443,2201 size=700x214
2026-12-03 11:45:37 UTC  CROP  P32 P32_c01.jpg scan_box=264,2250,420,2353 size=700x462
2026-12-03 11:45:37 UTC  CROP  P33 P33_c01.jpg scan_box=117,2416,299,2521 size=700x404
2026-12-03 11:45:37 UTC  CROP  P34 P34_c01.jpg scan_box=86,2544,285,2647 size=700x362
2026-12-03 11:45:38 UTC  CROP  P35 P35_c01.jpg scan_box=187,2664,769,2818 size=700x185
2026-12-03 11:45:38 UTC  CROP  P36 P36_c01.jpg scan_box=846,2638,1164,2774 size=700x299
2026-12-03 11:45:38 UTC  CROP  P37 P37_c01.jpg scan_box=1711,2439,1970,2720 size=645x700
2026-12-03 11:45:38 UTC  CROP  P39 P39_c01.jpg scan_box=1616,108,2205,218 size=700x131 on=G01
2026-12-03 11:45:38 UTC  CROP  P40 P40_c01.jpg scan_box=1763,254,1929,360 size=700x447 on=G01
2026-12-03 11:46:53 UTC  CROP  P10 P10_c03.jpg scan_box=632,814,927,930 size=700x275 on=G03
2026-12-03 11:46:54 UTC  CROP  P39 P39_c02.jpg scan_box=1950,115,2134,218 size=700x392 on=G01
2026-12-03 11:46:55 UTC  CROP  P40 P40_c02.jpg scan_box=1550,479,2202,581 size=700x110 on=G01
2026-12-03 11:46:55 UTC  CROP  P19 P19_c02.jpg scan_box=295,1190,442,1273 size=700x395 on=G04
2026-12-03 11:46:55 UTC  CROP  P20 P20_c02.jpg scan_box=495,1195,582,1259 size=700x515 on=G04
2026-12-03 11:48:01 UTC  READINGS  places=31 letters=61 seen_sha256=25aa62a3624366ed642efc865d44530d2210a2c56dfb40a839dbfe726c0feff7
2026-12-03 11:49:37 UTC  CROP  P24 P24_c02.jpg scan_box=646,1707,736,1824 size=538x700 on=G05
2026-12-03 11:49:37 UTC  CROP  X01 X01_c01.jpg scan_box=326,1188,444,1362 size=475x700 on=G04
2026-12-03 11:49:37 UTC  CROP  X02 X02_c01.jpg scan_box=1876,1566,2104,1663 size=700x298 on=G05
2026-12-03 11:52:54 UTC  APPLY  places=31 changed=14 page_sha256=c91de10ff575a11d3f09629e15b4b04268ff492011181bf323c9a2ff088cb4bb answers_sha256=5827c3f5f1c8027cc5b3effbbcbb14b657d3aa654ec893af7ead920ecb5dbf9d unknown_commands=0
2026-12-03 11:52:54 UTC  DONE  all conditions hold
```
