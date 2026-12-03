# How the run worked: Q137_04_137_014

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q137_04_137_014

Page: cote 137, scan 14. Written by tools/done.py from out/progress.log, 2026-12-03 14:40:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 24 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

24 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 8 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 16 |
| low | 3 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 16 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:15:15 UTC  PLACES  places=24 pictures=6 his=0 placed_by_map=30
2026-12-03 14:16:18 UTC  CROP  P02 P02_c01.jpg scan_box=580,129,645,192 size=700x678
2026-12-03 14:16:18 UTC  CROP  P03 P03_c01.jpg scan_box=877,93,946,146 size=700x538
2026-12-03 14:16:18 UTC  CROP  P05 P05_c01.jpg scan_box=369,311,445,373 size=700x571
2026-12-03 14:16:19 UTC  CROP  P06 P06_c01.jpg scan_box=256,527,548,614 size=700x209
2026-12-03 14:16:19 UTC  CROP  P07 P07_c01.jpg scan_box=947,497,1448,601 size=700x145
2026-12-03 14:16:20 UTC  CROP  P08 P08_c01.jpg scan_box=457,615,539,688 size=700x623
2026-12-03 14:16:20 UTC  CROP  P10 P10_c01.jpg scan_box=265,786,407,888 size=700x503
2026-12-03 14:16:20 UTC  CROP  P11 P11_c01.jpg scan_box=1182,862,1484,921 size=700x137
2026-12-03 14:16:21 UTC  CROP  P12 P12_c01.jpg scan_box=475,961,558,1017 size=700x472
2026-12-03 14:16:21 UTC  CROP  P14 P14_c01.jpg scan_box=489,1116,574,1173 size=700x469
2026-12-03 14:16:22 UTC  CROP  P15 P15_c01.jpg scan_box=1213,1068,1297,1131 size=700x525
2026-12-03 14:16:22 UTC  CROP  P17 P17_c01.jpg scan_box=684,1205,927,1323 size=700x340
2026-12-03 14:16:22 UTC  CROP  P18 P18_c01.jpg scan_box=1021,1197,1177,1297 size=700x449
2026-12-03 14:16:23 UTC  CROP  P20 P20_c01.jpg scan_box=1268,1382,1488,1457 size=700x239
2026-12-03 14:16:23 UTC  CROP  P21 P21_c01.jpg scan_box=655,1475,1015,1555 size=700x156
2026-12-03 14:16:24 UTC  CROP  P22 P22_c01.jpg scan_box=996,1590,1108,1659 size=700x431
2026-12-03 14:16:24 UTC  CROP  P23 P23_c01.jpg scan_box=297,1656,1373,1724 size=700x44
2026-12-03 14:16:24 UTC  CROP  P24 P24_c01.jpg scan_box=1049,1693,1133,1749 size=700x467
2026-12-03 14:16:25 UTC  CROP  P26 P26_c01.jpg scan_box=840,1848,1256,1934 size=700x145
2026-12-03 14:16:25 UTC  CROP  P27 P27_c01.jpg scan_box=477,1960,594,2039 size=700x473
2026-12-03 14:16:26 UTC  CROP  P28 P28_c01.jpg scan_box=1294,1981,1367,2032 size=700x489
2026-12-03 14:16:26 UTC  CROP  P30 P30_c01.jpg scan_box=490,2140,864,2202 size=700x116
2026-12-03 14:16:26 UTC  CROP  P31 P31_c01.jpg scan_box=36,1574,427,1945 size=700x664 on=page.jpg
2026-12-03 14:16:27 UTC  CROP  P32 P32_c01.jpg scan_box=33,1787,427,2188 size=688x700 on=page.jpg
2026-12-03 14:17:28 UTC  CROP  P23 P23_c02.jpg scan_box=1089,1577,1404,1661 size=700x187
2026-12-03 14:17:29 UTC  CROP  P23 P23_c03.jpg scan_box=326,1669,856,1743 size=700x98 on=G05
2026-12-03 14:17:29 UTC  CROP  P23 P23_c04.jpg scan_box=826,1639,1361,1714 size=700x98 on=G05
2026-12-03 14:18:08 UTC  READINGS  places=24 letters=45 seen_sha256=b06f40e7f18b4158120800f0cb0dc573e54ef646ac67dac789d61265f3b16aa1
2026-12-03 14:21:25 UTC  APPLY  places=24 changed=17 page_sha256=5105f63253e6d6b7cceb05981e321eac3136dbd37edfbeacc593d444e7227d03 answers_sha256=01adcfa157b2c85b320fc67f59b299b54abf721e8f181be26df5bf5cf5d7b415 unknown_commands=0
2026-12-03 14:21:26 UTC  DONE  all conditions hold
2026-12-03 14:39:23 UTC  APPLY  places=24 changed=16 page_sha256=6997fd4d8c6f789f62a645007d375b74a7042fceaf39d9c320c651c1ca515ccb answers_sha256=ac59d3aadf05a62d66120b660f2a77fadd83fd04962cc62c7cc8abd94d5df702 unknown_commands=0
2026-12-03 14:39:23 UTC  DONE  all conditions hold
2026-12-03 14:40:08 UTC  DONE  all conditions hold
```
