# How the run worked: Q29_22_29_153

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q29_22_29_153

Page: cote 29, scan 153. Written by tools/done.py from out/progress.log, 2026-12-03 20:49:43 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 30 place pictures, 2 `_his` pictures |
| step 2, cut with crop.py | 32 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

30 places listed.

| by choice | places |
|---|---|
| a letter | 19 |
| mine | 7 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 4 |
| SENSE | 2 |
| SKELETON | 8 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 21 |
| low | 2 |
| medium | 7 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 20 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:41:55 UTC  PLACES  places=30 pictures=6 his=2 placed_by_map=32
2026-12-03 20:42:07 UTC  CROP  P01 P01_c01.jpg scan_box=1080,28,1617,150 size=700x159
2026-12-03 20:42:07 UTC  CROP  P01 P01_c02.jpg scan_box=230,127,716,243 size=700x167
2026-12-03 20:42:07 UTC  CROP  P02 P02_c01.jpg scan_box=700,141,1108,250 size=700x187
2026-12-03 20:42:07 UTC  CROP  P03 P03_c01.jpg scan_box=309,240,527,328 size=700x283
2026-12-03 20:42:07 UTC  CROP  P04 P04_c01.jpg scan_box=1406,222,1761,345 size=700x243
2026-12-03 20:42:07 UTC  CROP  P05 P05_c01.jpg scan_box=340,517,665,600 size=700x179
2026-12-03 20:42:07 UTC  CROP  P06 P06_c01.jpg scan_box=989,592,1204,679 size=700x283
2026-12-03 20:42:07 UTC  CROP  P11 P11_c01.jpg scan_box=1210,759,1573,856 size=700x187
2026-12-03 20:42:07 UTC  CROP  P13 P13_c01.jpg scan_box=374,1111,636,1225 size=700x305
2026-12-03 20:42:07 UTC  CROP  P15 P15_c01.jpg scan_box=1469,1316,1752,1437 size=700x299
2026-12-03 20:42:08 UTC  CROP  P16 P16_c01.jpg scan_box=1347,1268,1731,1341 size=700x133
2026-12-03 20:42:08 UTC  CROP  P18 P18_c01.jpg scan_box=476,1596,822,1677 size=700x164
2026-12-03 20:42:08 UTC  CROP  P19 P19_c01.jpg scan_box=1321,1542,1752,1692 size=700x244
2026-12-03 20:42:08 UTC  CROP  P20 P20_c01.jpg scan_box=730,1650,996,1774 size=700x326
2026-12-03 20:43:46 UTC  CROP  P21 P21_c01.jpg scan_box=1090,1678,1223,1775 size=700x511
2026-12-03 20:43:47 UTC  CROP  P22 P22_c01.jpg scan_box=1391,1682,1600,1778 size=700x322
2026-12-03 20:43:47 UTC  CROP  P24 P24_c01.jpg scan_box=586,1810,714,1881 size=700x388
2026-12-03 20:43:47 UTC  CROP  P25 P25_c01.jpg scan_box=766,1789,1042,1888 size=700x251
2026-12-03 20:43:47 UTC  CROP  P26 P26_c01.jpg scan_box=609,1873,784,1986 size=700x452
2026-12-03 20:43:47 UTC  CROP  P27 P27_c01.jpg scan_box=1110,1871,1368,1946 size=700x203
2026-12-03 20:43:47 UTC  CROP  P28 P28_c01.jpg scan_box=441,1986,701,2067 size=700x218
2026-12-03 20:43:47 UTC  CROP  P29 P29_c01.jpg scan_box=839,1954,1510,2060 size=700x111
2026-12-03 20:43:47 UTC  CROP  P31 P31_c01.jpg scan_box=492,2122,722,2189 size=700x204
2026-12-03 20:43:47 UTC  CROP  P32 P32_c01.jpg scan_box=885,2121,1046,2193 size=700x313
2026-12-03 20:43:48 UTC  CROP  P33 P33_c01.jpg scan_box=1597,2128,1717,2197 size=700x402
2026-12-03 20:43:48 UTC  CROP  P34 P34_c01.jpg scan_box=158,1536,402,1691 size=700x445 on=M01
2026-12-03 20:43:48 UTC  CROP  P35 P35_c01.jpg scan_box=155,1636,472,1806 size=700x375 on=M01
2026-12-03 20:43:48 UTC  CROP  P36 P36_c01.jpg scan_box=193,1715,492,1886 size=700x400 on=M01
2026-12-03 20:43:48 UTC  CROP  P37 P37_c01.jpg scan_box=224,1792,546,2007 size=700x467 on=M01
2026-12-03 20:43:48 UTC  CROP  P38 P38_c01.jpg scan_box=217,1882,578,2100 size=700x423 on=G05
2026-12-03 20:43:48 UTC  CROP  P40 P40_c01.jpg scan_box=151,1546,573,1829 size=700x469
2026-12-03 20:43:48 UTC  CROP  P40 P40_c02.jpg scan_box=178,1750,579,2052 size=700x527
2026-12-03 20:44:19 UTC  READINGS  places=30 letters=58 seen_sha256=d51bb1e87cfa8039920c44255d8fedb336fcd6c749402ad52d28489d68665ebd
2026-12-03 20:45:28 UTC  APPLY  places=30 changed=10 page_sha256=76cc6d00ec3ea2cb47363b80476403b6854375164f74021c5f86722ef89fcb41 answers_sha256=a6b0046115500783446c56e950cce8b52527d3dfeba54c1384f72fffce2d7554 unknown_commands=0
2026-12-03 20:45:28 UTC  DONE  all conditions hold
2026-12-03 20:49:43 UTC  DONE  all conditions hold
```
