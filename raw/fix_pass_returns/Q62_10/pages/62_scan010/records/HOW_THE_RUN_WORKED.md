# How the run worked: Q62_10_62_010

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q62_10_62_010

Page: cote 62, scan 10. Written by tools/done.py from out/progress.log, 2026-12-02 12:09:59 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 4 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 12 |
| low | 3 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 14 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:51:27 UTC  PLACES  places=20 pictures=7 his=0 placed_by_map=26
2026-12-02 11:53:28 UTC  CROP  P01 P01_c01.jpg scan_box=1079,37,1511,157 size=700x194
2026-12-02 11:53:29 UTC  CROP  P04 P04_c01.jpg scan_box=376,357,452,424 size=700x617
2026-12-02 11:53:29 UTC  CROP  P07 P07_c01.jpg scan_box=885,688,1254,755 size=700x127
2026-12-02 11:53:29 UTC  CROP  P08 P08_c01.jpg scan_box=1308,653,1542,758 size=700x314
2026-12-02 11:53:29 UTC  CROP  P08 P08_c02.jpg scan_box=1515,647,1666,756 size=700x505
2026-12-02 11:53:30 UTC  CROP  P11 P11_c01.jpg scan_box=1183,776,1506,849 size=700x158
2026-12-02 11:53:30 UTC  CROP  P12 P12_c01.jpg scan_box=1238,746,1639,808 size=700x108
2026-12-02 11:53:30 UTC  CROP  P14 P14_c01.jpg scan_box=1117,891,1228,957 size=700x416
2026-12-02 11:53:30 UTC  CROP  P15 P15_c01.jpg scan_box=1261,852,1629,929 size=700x146
2026-12-02 11:53:30 UTC  CROP  P16 P16_c01.jpg scan_box=451,977,651,1065 size=700x308
2026-12-02 11:53:31 UTC  CROP  P17 P17_c01.jpg scan_box=941,955,1008,1019 size=700x669
2026-12-02 11:53:31 UTC  CROP  P18 P18_c01.jpg scan_box=1083,912,1377,1009 size=700x231
2026-12-02 11:53:31 UTC  CROP  P19 P19_c01.jpg scan_box=722,1067,925,1147 size=700x276
2026-12-02 11:53:31 UTC  CROP  P19 P19_c02.jpg scan_box=1204,1062,1510,1140 size=700x178
2026-12-02 11:53:31 UTC  CROP  P20 P20_c01.jpg scan_box=468,1171,782,1261 size=700x201
2026-12-02 11:53:32 UTC  CROP  P21 P21_c01.jpg scan_box=1165,1240,1313,1314 size=700x350
2026-12-02 11:53:32 UTC  CROP  P25 P25_c01.jpg scan_box=455,1569,711,1641 size=700x197
2026-12-02 11:53:32 UTC  CROP  P26 P26_c01.jpg scan_box=919,1820,1101,1892 size=700x277
2026-12-02 11:53:32 UTC  CROP  P27 P27_c01.jpg scan_box=26,1125,313,1373 size=700x605 on=page.jpg
2026-12-02 11:53:32 UTC  CROP  P28 P28_c01.jpg scan_box=53,1537,377,1777 size=700x519 on=page.jpg
2026-12-02 11:53:32 UTC  CROP  P29 P29_c01.jpg scan_box=108,534,472,630 size=700x185 on=G02
2026-12-02 11:53:33 UTC  CROP  P29 P29_c02.jpg scan_box=476,529,776,614 size=700x198 on=G02
2026-12-02 11:53:33 UTC  CROP  X01 X01_c01.jpg scan_box=485,1361,595,1468 size=700x681 on=G04
2026-12-02 11:55:32 UTC  READINGS  places=20 letters=40 seen_sha256=7d96c8fb5455786e72d208a937a53cd358f09a93c423ed774d5e54b57f10ac45
2026-12-02 11:58:14 UTC  CROP  P28 P28_c02.jpg scan_box=57,1224,278,1381 size=700x497 on=page.jpg
2026-12-02 11:59:58 UTC  APPLY  places=20 changed=7 page_sha256=b166acf5589c684c776f33849e9cc4a61047af328c44af6f1c589628313eb7b8 answers_sha256=f1b7e5a643d4502e4320458b13f026446c00b91a9e44e4ea8afabbd755abf299 unknown_commands=0
2026-12-02 11:59:58 UTC  DONE-NOT-YET  1 missing
2026-12-02 12:00:12 UTC  CROP  P22 P22_c01.jpg scan_box=491,1367,577,1457 size=669x700 on=G04
2026-12-02 12:00:12 UTC  APPLY  places=20 changed=7 page_sha256=b166acf5589c684c776f33849e9cc4a61047af328c44af6f1c589628313eb7b8 answers_sha256=f1b7e5a643d4502e4320458b13f026446c00b91a9e44e4ea8afabbd755abf299 unknown_commands=0
2026-12-02 12:00:12 UTC  DONE  all conditions hold
2026-12-02 12:00:41 UTC  APPLY  places=20 changed=6 page_sha256=390c29f928db718e748042991d82b616ce338a2810b7c46d0ae64cabc6301e19 answers_sha256=b8fdcb92f185d40c7f85560b8a4dad817a041d68a483d59a062054b0636aa602 unknown_commands=0
2026-12-02 12:00:41 UTC  DONE  all conditions hold
2026-12-02 12:09:59 UTC  DONE  all conditions hold
```
