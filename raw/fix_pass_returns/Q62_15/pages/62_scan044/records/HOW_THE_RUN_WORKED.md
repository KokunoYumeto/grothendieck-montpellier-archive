# How the run worked: Q62_15_62_044

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q62_15_62_044

Page: cote 62, scan 44. Written by tools/done.py from out/progress.log, 2026-12-02 13:03:39 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 30 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 30 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

30 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 4 |
| open | 14 |

| decided by | places |
|---|---|
| INK | 13 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 14 |
| low | 9 |
| medium | 7 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 19 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:23:09 UTC  PLACES  places=30 pictures=4 his=0 placed_by_map=36
2026-12-02 12:25:13 UTC  CROP  P02 P02_c01.jpg scan_box=1006,130,1619,247 size=700x134
2026-12-02 12:25:14 UTC  CROP  P03 P03_c01.jpg scan_box=566,218,798,307 size=700x269
2026-12-02 12:25:15 UTC  CROP  P03 P03_c02.jpg scan_box=798,221,878,324 size=544x700
2026-12-02 12:25:15 UTC  CROP  P04 P04_c01.jpg scan_box=764,356,865,429 size=700x506
2026-12-02 12:25:16 UTC  CROP  P05 P05_c01.jpg scan_box=1286,340,1430,414 size=700x360
2026-12-02 12:25:17 UTC  CROP  P06 P06_c01.jpg scan_box=255,475,351,555 size=700x583
2026-12-02 12:25:17 UTC  CROP  P07 P07_c01.jpg scan_box=1296,391,1682,518 size=700x230
2026-12-02 12:25:18 UTC  CROP  P09 P09_c01.jpg scan_box=1596,428,1683,506 size=700x628
2026-12-02 12:25:19 UTC  CROP  P10 P10_c01.jpg scan_box=548,554,630,625 size=700x606
2026-12-02 12:25:20 UTC  CROP  P12 P12_c01.jpg scan_box=1305,514,1463,595 size=700x359
2026-12-02 12:25:20 UTC  CROP  P14 P14_c01.jpg scan_box=784,624,1039,735 size=700x305
2026-12-02 12:25:21 UTC  CROP  P15 P15_c01.jpg scan_box=1377,849,1598,944 size=700x301
2026-12-02 12:25:22 UTC  CROP  P18 P18_c01.jpg scan_box=1354,1051,1451,1169 size=575x700
2026-12-02 12:25:22 UTC  CROP  P21 P21_c01.jpg scan_box=1302,1243,1651,1340 size=700x195
2026-12-02 12:25:23 UTC  CROP  P22 P22_c01.jpg scan_box=477,1348,734,1454 size=700x289
2026-12-02 12:25:24 UTC  CROP  P23 P23_c01.jpg scan_box=953,1352,1031,1442 size=607x700
2026-12-02 12:25:25 UTC  CROP  P24 P24_c01.jpg scan_box=1027,1345,1126,1429 size=700x594
2026-12-02 12:25:26 UTC  CROP  P25 P25_c01.jpg scan_box=1122,1430,1215,1562 size=493x700
2026-12-02 12:25:26 UTC  CROP  P26 P26_c01.jpg scan_box=929,1626,1060,1732 size=700x566
2026-12-02 12:25:27 UTC  CROP  P27 P27_c01.jpg scan_box=1359,1634,1483,1722 size=700x497
2026-12-02 12:25:28 UTC  CROP  P29 P29_c01.jpg scan_box=990,1748,1062,1829 size=622x700
2026-12-02 12:25:29 UTC  CROP  P30 P30_c01.jpg scan_box=1242,1747,1412,1839 size=700x379
2026-12-02 12:25:29 UTC  CROP  P30 P30_c02.jpg scan_box=1481,1741,1584,1842 size=700x686
2026-12-02 12:25:30 UTC  CROP  P31 P31_c01.jpg scan_box=791,1817,1041,1923 size=700x297
2026-12-02 12:25:31 UTC  CROP  P32 P32_c01.jpg scan_box=1392,1846,1590,1930 size=700x297
2026-12-02 12:25:32 UTC  CROP  P33 P33_c01.jpg scan_box=1127,1939,1256,2041 size=700x553
2026-12-02 12:25:33 UTC  CROP  P34 P34_c01.jpg scan_box=1293,1945,1433,2025 size=700x400
2026-12-02 12:25:34 UTC  CROP  P35 P35_c01.jpg scan_box=910,2036,1094,2132 size=700x365
2026-12-02 12:25:35 UTC  CROP  P36 P36_c01.jpg scan_box=1042,2031,1373,2138 size=700x226
2026-12-02 12:25:36 UTC  CROP  P36 P36_c02.jpg scan_box=1394,2032,1667,2140 size=700x277
2026-12-02 12:27:54 UTC  READINGS  places=30 letters=57 seen_sha256=c5ae91ac8c65a855d3b1dd461b17a790f51584ba4d863771832c5e5c358bb07e
2026-12-02 12:30:19 UTC  CROP  P02 P02_c02.jpg scan_box=1054,143,1283,221 size=700x238
2026-12-02 12:30:20 UTC  CROP  P08 P08_c01.jpg scan_box=1488,439,1600,493 size=700x338
2026-12-02 12:30:20 UTC  CROP  P37 P37_c01.jpg scan_box=1291,327,1682,517 size=700x340 on=G01
2026-12-02 12:34:45 UTC  APPLY  places=30 changed=10 page_sha256=748582ff7dcae76ad492f6312e5adc7c1c7589282f4c6994b8ab13649cf0e0e3 answers_sha256=265a4d07b820d408088241707bec3f7e286acf891a4e422faa36069f1412d313 unknown_commands=0
2026-12-02 12:34:45 UTC  DONE  all conditions hold
2026-12-02 13:03:39 UTC  DONE  all conditions hold
```
