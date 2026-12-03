# How the run worked: Q64_12_64_008

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q64_12_64_008

Page: cote 64, scan 8. Written by tools/done.py from out/progress.log, 2026-12-03 12:07:49 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 28 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

28 places listed.

| by choice | places |
|---|---|
| a letter | 19 |
| mine | 5 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 4 |
| PLAIN | 1 |
| SKELETON | 13 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 22 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 18 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 11:57:03 UTC  PLACES  places=28 pictures=6 his=0 placed_by_map=25
2026-12-03 11:58:54 UTC  CROP  P01 P01_c01.jpg scan_box=349,57,638,132 size=700x182
2026-12-03 11:58:54 UTC  CROP  P05 P05_c01.jpg scan_box=682,219,966,314 size=700x234
2026-12-03 11:58:54 UTC  CROP  P06 P06_c01.jpg scan_box=480,310,1073,457 size=700x174
2026-12-03 11:58:54 UTC  CROP  P07 P07_c01.jpg scan_box=1358,440,1507,504 size=700x301
2026-12-03 11:58:55 UTC  CROP  P08 P08_c01.jpg scan_box=609,550,907,619 size=700x162
2026-12-03 11:58:55 UTC  CROP  P09 P09_c01.jpg scan_box=1490,507,1663,600 size=700x376
2026-12-03 11:58:55 UTC  CROP  P10 P10_c01.jpg scan_box=672,721,923,972 size=700x700
2026-12-03 11:58:55 UTC  CROP  P10 P10_c02.jpg scan_box=868,819,1365,916 size=700x137
2026-12-03 11:58:55 UTC  CROP  P11 P11_c01.jpg scan_box=246,997,464,1079 size=700x263
2026-12-03 11:58:55 UTC  CROP  P12 P12_c01.jpg scan_box=942,1046,1197,1135 size=700x244
2026-12-03 11:58:56 UTC  CROP  P13 P13_c01.jpg scan_box=243,1186,564,1279 size=700x203
2026-12-03 11:58:56 UTC  CROP  P14 P14_c01.jpg scan_box=662,1398,1251,1535 size=700x163
2026-12-03 11:58:56 UTC  CROP  P15 P15_c01.jpg scan_box=652,1562,818,1646 size=700x354
2026-12-03 11:58:56 UTC  CROP  P16 P16_c01.jpg scan_box=1234,1541,1609,1617 size=700x142
2026-12-03 11:58:56 UTC  CROP  P17 P17_c01.jpg scan_box=449,1618,1107,1721 size=700x110
2026-12-03 11:58:56 UTC  CROP  P18 P18_c01.jpg scan_box=569,1858,725,1917 size=700x265
2026-12-03 11:58:56 UTC  CROP  P19 P19_c01.jpg scan_box=1285,1795,1609,1927 size=700x285
2026-12-03 11:58:57 UTC  CROP  P20 P20_c01.jpg scan_box=333,1928,711,2017 size=700x165
2026-12-03 11:58:57 UTC  CROP  P21 P21_c01.jpg scan_box=1414,1898,1653,2036 size=700x404
2026-12-03 11:58:57 UTC  CROP  P22 P22_c01.jpg scan_box=763,2024,883,2080 size=700x327
2026-12-03 11:58:57 UTC  CROP  P23 P23_c01.jpg scan_box=222,2105,471,2200 size=700x267
2026-12-03 11:58:57 UTC  CROP  P24 P24_c01.jpg scan_box=494,2107,598,2172 size=700x438
2026-12-03 11:58:57 UTC  CROP  P25 P25_c01.jpg scan_box=1421,2203,1541,2239 size=700x210
2026-12-03 11:58:58 UTC  CROP  P26 P26_c01.jpg scan_box=16,699,636,1347 size=670x700 on=page.jpg
2026-12-03 11:58:58 UTC  CROP  P27 P27_c01.jpg scan_box=475,391,1067,456 size=700x77 on=G01
2026-12-03 11:58:58 UTC  CROP  P28 P28_c01.jpg scan_box=12,1462,148,1635 size=550x700 on=page.jpg
2026-12-03 12:01:36 UTC  READINGS  places=28 letters=54 seen_sha256=8ab3214b9cc2e2fdbf7f73ab93e7b56febd95c8df57ebcad91dbf13a43386bcf
2026-12-03 12:04:45 UTC  CROP  P27 P27_c02.jpg scan_box=72,715,632,1331 size=636x700 on=page.jpg
2026-12-03 12:04:45 UTC  CROP  P23 P23_c02.jpg scan_box=1487,1986,1632,2057 size=700x343
2026-12-03 12:04:45 UTC  CROP  P25 P25_c02.jpg scan_box=204,2273,380,2330 size=700x227 on=G06
2026-12-03 12:07:49 UTC  APPLY  places=28 changed=7 page_sha256=c4882d710c3fb4295da7f57d662d4a0cf53e83a09601ae8a034bd1ff80242b8d answers_sha256=bd3add16c2f71f0a66b4f34334a23b81254dd9a71df2460f17c47e8b21cc7209 unknown_commands=0
2026-12-03 12:07:49 UTC  DONE  all conditions hold
```
