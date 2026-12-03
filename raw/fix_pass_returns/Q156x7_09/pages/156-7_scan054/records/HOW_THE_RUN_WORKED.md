# How the run worked: Q156x7_09_156-7_054

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x7_09_156-7_054

Page: cote 156-7, scan 54. Written by tools/done.py from out/progress.log, 2026-12-03 09:31:39 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 31 place pictures, 10 `_his` pictures |
| step 2, cut with crop.py | 31 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

31 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 9 |
| open | 8 |

| decided by | places |
|---|---|
| HIS | 2 |
| INK | 7 |
| PAGE | 3 |
| SKELETON | 10 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 16 |
| low | 6 |
| medium | 9 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 15 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 09:23:30 UTC  PLACES  places=31 pictures=4 his=10 placed_by_map=31
2026-12-03 09:24:57 UTC  CROP  P01 P01_c01.jpg scan_box=1190,221,1652,371 size=700x227
2026-12-03 09:24:57 UTC  CROP  P01 P01_c02.jpg scan_box=238,288,558,441 size=700x335
2026-12-03 09:24:57 UTC  CROP  P02 P02_c01.jpg scan_box=506,412,752,528 size=700x330
2026-12-03 09:24:57 UTC  CROP  P04 P04_c01.jpg scan_box=1249,395,1636,474 size=700x143
2026-12-03 09:24:57 UTC  CROP  P05 P05_c01.jpg scan_box=365,506,588,592 size=700x270
2026-12-03 09:24:58 UTC  CROP  P06 P06_c01.jpg scan_box=1350,594,1630,685 size=700x228
2026-12-03 09:24:58 UTC  CROP  P07 P07_c01.jpg scan_box=539,703,839,823 size=700x280
2026-12-03 09:24:58 UTC  CROP  P09 P09_c01.jpg scan_box=948,835,1093,920 size=700x410
2026-12-03 09:24:58 UTC  CROP  P10 P10_c01.jpg scan_box=984,900,1331,998 size=700x198
2026-12-03 09:24:58 UTC  CROP  P11 P11_c01.jpg scan_box=1340,959,1664,1038 size=700x171
2026-12-03 09:24:58 UTC  CROP  P12 P12_c01.jpg scan_box=1109,1015,1497,1143 size=700x231
2026-12-03 09:24:58 UTC  CROP  P14 P14_c01.jpg scan_box=1268,1101,1657,1189 size=700x158
2026-12-03 09:24:58 UTC  CROP  P15 P15_c01.jpg scan_box=349,1214,542,1291 size=700x279
2026-12-03 09:24:59 UTC  CROP  P16 P16_c01.jpg scan_box=254,1278,874,1365 size=700x98
2026-12-03 09:24:59 UTC  CROP  P17 P17_c01.jpg scan_box=962,1275,1231,1406 size=700x341
2026-12-03 09:24:59 UTC  CROP  P18 P18_c01.jpg scan_box=857,1573,1148,1649 size=700x183
2026-12-03 09:24:59 UTC  CROP  P19 P19_c01.jpg scan_box=1356,1652,1475,1716 size=700x376
2026-12-03 09:24:59 UTC  CROP  P20 P20_c01.jpg scan_box=1326,1692,1488,1767 size=700x324
2026-12-03 09:24:59 UTC  CROP  P21 P21_c01.jpg scan_box=256,1789,464,1879 size=700x303
2026-12-03 09:24:59 UTC  CROP  P22 P22_c01.jpg scan_box=732,1786,981,1860 size=700x208
2026-12-03 09:25:00 UTC  CROP  P23 P23_c01.jpg scan_box=799,1941,1159,2008 size=700x130
2026-12-03 09:25:00 UTC  CROP  P24 P24_c01.jpg scan_box=446,2024,625,2097 size=700x285
2026-12-03 09:25:00 UTC  CROP  P25 P25_c01.jpg scan_box=1383,2012,1461,2082 size=700x628
2026-12-03 09:25:00 UTC  CROP  P26 P26_c01.jpg scan_box=244,2079,413,2148 size=700x286
2026-12-03 09:25:00 UTC  CROP  P27 P27_c01.jpg scan_box=585,2136,785,2210 size=700x259
2026-12-03 09:25:00 UTC  CROP  P28 P28_c01.jpg scan_box=340,2215,510,2279 size=700x264
2026-12-03 09:25:00 UTC  CROP  P29 P29_c01.jpg scan_box=601,2203,840,2273 size=700x205
2026-12-03 09:25:01 UTC  CROP  P30 P30_c01.jpg scan_box=1144,2224,1548,2292 size=700x118
2026-12-03 09:25:01 UTC  CROP  P31 P31_c01.jpg scan_box=1437,2261,1678,2342 size=700x235
2026-12-03 09:25:01 UTC  CROP  P32 P32_c01.jpg scan_box=55,1782,503,2122 size=700x531 on=page.jpg
2026-12-03 09:25:01 UTC  CROP  P33 P33_c01.jpg scan_box=11,2053,451,2345 size=700x465 on=page.jpg
2026-12-03 09:26:32 UTC  READINGS  places=31 letters=58 seen_sha256=98e8a8812ff67886f2558ea8bc47deb387dbd501d5a9fe9cde9d6cf7fbd053e9
2026-12-03 09:27:50 UTC  CROP  P04 P04_c02.jpg scan_box=1384,397,1619,473 size=700x226
2026-12-03 09:27:50 UTC  CROP  P32 P32_c02.jpg scan_box=16,1875,492,2248 size=700x549 on=G04
2026-12-03 09:27:50 UTC  CROP  P33 P33_c02.jpg scan_box=13,2131,412,2360 size=700x402 on=G04
2026-12-03 09:27:50 UTC  CROP  X01 X01_c01.jpg scan_box=1470,748,1662,836 size=700x321 on=G02
2026-12-03 09:29:34 UTC  APPLY  places=31 changed=15 page_sha256=4c952413441b2c4729e9642087eeea9f8d034a9df35054897cd830f1d7f2d7c5 answers_sha256=e01eb28416b8581e9dac473599917080530771dd4ce2125169fc2f043b23e6cb unknown_commands=1
2026-12-03 09:29:34 UTC  DONE  all conditions hold
2026-12-03 09:30:07 UTC  APPLY  places=31 changed=15 page_sha256=dc94a03136c67e7e69c628ba2bfac51bfd636a9bc85021a91fba0af0e4942dcf answers_sha256=8d30c6dcd7177cd296ee516a99ad2e92973054109bdc959c1e85e52f97158ee7 unknown_commands=0
2026-12-03 09:30:07 UTC  DONE  all conditions hold
2026-12-03 09:31:39 UTC  DONE  all conditions hold
```
