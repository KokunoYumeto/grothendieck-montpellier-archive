# How the run worked: Q156x9_04_156-9_018

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x9_04_156-9_018

Page: cote 156-9, scan 18. Written by tools/done.py from out/progress.log, 2026-12-03 12:10:51 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 37 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 36 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

37 places listed.

| by choice | places |
|---|---|
| a letter | 24 |
| mine | 7 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 10 |
| PAGE | 10 |
| SENSE | 2 |
| SKELETON | 7 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 27 |
| low | 3 |
| medium | 7 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| changed, without a close-up | 1 |
| kept, on a close-up | 14 |
| kept, without a close-up | 9 |

Changed without a close-up: P01 (none (G01 x1.00)).

## The log

```
2026-12-03 12:02:46 UTC  PLACES  places=37 pictures=6 his=0 placed_by_map=37
2026-12-03 12:04:31 UTC  CROP  P04 P04_c01.jpg scan_box=273,203,734,319 size=700x176
2026-12-03 12:04:31 UTC  CROP  P06 P06_c01.jpg scan_box=973,253,1183,316 size=700x210
2026-12-03 12:04:31 UTC  CROP  P08 P08_c01.jpg scan_box=874,402,1038,483 size=700x346
2026-12-03 12:04:31 UTC  CROP  P09 P09_c01.jpg scan_box=292,502,396,573 size=700x478
2026-12-03 12:04:31 UTC  CROP  P12 P12_c01.jpg scan_box=1384,490,1657,577 size=700x223
2026-12-03 12:04:32 UTC  CROP  P13 P13_c01.jpg scan_box=403,575,583,657 size=700x319
2026-12-03 12:04:32 UTC  CROP  P14 P14_c01.jpg scan_box=1164,582,1230,645 size=700x668
2026-12-03 12:04:32 UTC  CROP  P15 P15_c01.jpg scan_box=1220,531,1445,593 size=700x193
2026-12-03 12:04:32 UTC  CROP  P16 P16_c01.jpg scan_box=246,677,430,753 size=700x289
2026-12-03 12:04:32 UTC  CROP  P18 P18_c01.jpg scan_box=267,754,386,835 size=700x476
2026-12-03 12:04:32 UTC  CROP  P19 P19_c01.jpg scan_box=445,744,772,818 size=700x158
2026-12-03 12:04:33 UTC  CROP  P20 P20_c01.jpg scan_box=933,816,1055,912 size=700x551
2026-12-03 12:04:33 UTC  CROP  P21 P21_c01.jpg scan_box=1160,824,1357,903 size=700x281
2026-12-03 12:04:33 UTC  CROP  P22 P22_c01.jpg scan_box=1402,830,1668,903 size=700x192
2026-12-03 12:04:33 UTC  CROP  P24 P24_c01.jpg scan_box=681,995,797,1057 size=700x374
2026-12-03 12:04:33 UTC  CROP  P25 P25_c01.jpg scan_box=257,1238,411,1317 size=700x359
2026-12-03 12:04:33 UTC  CROP  P27 P27_c01.jpg scan_box=615,1405,1001,1508 size=700x187
2026-12-03 12:04:33 UTC  CROP  P27 P27_c02.jpg scan_box=1080,1401,1419,1501 size=700x206
2026-12-03 12:04:34 UTC  CROP  P28 P28_c01.jpg scan_box=614,1506,1125,1614 size=700x148
2026-12-03 12:04:34 UTC  CROP  P29 P29_c01.jpg scan_box=744,1624,1046,1795 size=700x396
2026-12-03 12:04:34 UTC  CROP  P29 P29_c02.jpg scan_box=1211,1617,1504,1805 size=700x449
2026-12-03 12:04:34 UTC  CROP  P29 P29_c03.jpg scan_box=1215,1795,1655,1926 size=700x208
2026-12-03 12:04:34 UTC  CROP  P30 P30_c01.jpg scan_box=1093,1909,1650,1974 size=700x82
2026-12-03 12:04:34 UTC  CROP  P32 P32_c01.jpg scan_box=1270,1949,1392,2012 size=700x361
2026-12-03 12:04:35 UTC  CROP  P33 P33_c01.jpg scan_box=995,2039,1479,2139 size=700x145
2026-12-03 12:04:35 UTC  CROP  P34 P34_c01.jpg scan_box=616,2117,720,2182 size=700x438
2026-12-03 12:04:35 UTC  CROP  P35 P35_c01.jpg scan_box=955,2120,1245,2184 size=700x154
2026-12-03 12:04:35 UTC  CROP  P36 P36_c01.jpg scan_box=251,2188,426,2266 size=700x312
2026-12-03 12:04:35 UTC  CROP  P38 P38_c01.jpg scan_box=23,1717,354,1874 size=700x332 on=G05
2026-12-03 12:04:35 UTC  CROP  P38 P38_c02.jpg scan_box=199,1760,762,1870 size=700x137 on=G05
2026-12-03 12:04:36 UTC  CROP  P38 P38_c03.jpg scan_box=100,1847,1088,1919 size=700x51 on=G05
2026-12-03 12:05:52 UTC  CROP  P32 P32_c02.jpg scan_box=1248,1975,1405,2051 size=700x339
2026-12-03 12:05:52 UTC  CROP  P38 P38_c04.jpg scan_box=66,1847,567,1924 size=700x108 on=G05
2026-12-03 12:05:52 UTC  CROP  P38 P38_c05.jpg scan_box=523,1840,1104,1909 size=700x83 on=G05
2026-12-03 12:05:52 UTC  CROP  P38 P38_c06.jpg scan_box=46,1708,465,1789 size=700x135 on=G05
2026-12-03 12:05:52 UTC  CROP  P38 P38_c07.jpg scan_box=562,1754,759,1857 size=700x366 on=G05
2026-12-03 12:06:42 UTC  READINGS  places=37 letters=74 seen_sha256=bd475374e094c3cc51b4c0fedad1457d7e717efa1f0ca1b6d60387692e2366e4
2026-12-03 12:08:35 UTC  CROP  X01 X01_c01.jpg scan_box=703,914,785,985 size=700x606 on=G03
2026-12-03 12:08:35 UTC  CROP  P05 P05_c01.jpg scan_box=657,255,955,320 size=700x153
2026-12-03 12:08:36 UTC  CROP  P29 P29_c04.jpg scan_box=1225,1796,1377,1862 size=700x304
2026-12-03 12:10:51 UTC  APPLY  places=37 changed=14 page_sha256=4080a33b0735749b022f958c2c95607739472bceda7faf604774d20119fdfb6f answers_sha256=6c2b20b3fe7bc7435af8fad16353b5e8a4c2f223472cfc8cac4103229dd9b5ad unknown_commands=0
2026-12-03 12:10:51 UTC  DONE  all conditions hold
```
