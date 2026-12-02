# How the run worked: Q19_03_19_018

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q19_03_19_018

Page: cote 19, scan 18. Written by tools/done.py from out/progress.log, 2026-12-02 09:03:56 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 1 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 10 |
| low | 4 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 11 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:56:25 UTC  PLACES  places=17 pictures=5 his=0 placed_by_map=18
2026-12-02 08:58:19 UTC  CROP  P01 P01_c01.jpg scan_box=543,71,1036,132 size=700x87
2026-12-02 08:58:20 UTC  CROP  P02 P02_c01.jpg scan_box=637,154,750,223 size=700x427
2026-12-02 08:58:20 UTC  CROP  P03 P03_c01.jpg scan_box=1136,145,1413,229 size=700x212
2026-12-02 08:58:20 UTC  CROP  P04 P04_c01.jpg scan_box=1425,121,1729,237 size=700x267
2026-12-02 08:58:20 UTC  CROP  P05 P05_c01.jpg scan_box=319,231,408,315 size=700x661
2026-12-02 08:58:20 UTC  CROP  P06 P06_c01.jpg scan_box=853,238,1044,310 size=700x264
2026-12-02 08:58:20 UTC  CROP  P07 P07_c01.jpg scan_box=689,342,887,401 size=700x209
2026-12-02 08:58:20 UTC  CROP  P08 P08_c01.jpg scan_box=1188,322,1292,390 size=700x458
2026-12-02 08:58:21 UTC  CROP  P09 P09_c01.jpg scan_box=764,454,913,553 size=700x465
2026-12-02 08:58:21 UTC  CROP  P10 P10_c01.jpg scan_box=1039,866,1443,939 size=700x126
2026-12-02 08:58:21 UTC  CROP  P11 P11_c01.jpg scan_box=1523,860,1703,943 size=700x323
2026-12-02 08:58:21 UTC  CROP  P12 P12_c01.jpg scan_box=557,1012,856,1117 size=700x246
2026-12-02 08:58:21 UTC  CROP  P12 P12_c02.jpg scan_box=1117,1051,1455,1135 size=700x174
2026-12-02 08:58:21 UTC  CROP  P14 P14_c01.jpg scan_box=576,1604,731,1683 size=700x357
2026-12-02 08:58:21 UTC  CROP  P15 P15_c01.jpg scan_box=628,1796,1112,1899 size=700x149
2026-12-02 08:58:21 UTC  CROP  P17 P17_c01.jpg scan_box=902,1978,982,2053 size=700x656
2026-12-02 08:58:22 UTC  CROP  P18 P18_c01.jpg scan_box=1313,2111,1606,2191 size=700x191
2026-12-02 08:58:22 UTC  CROP  P18 P18_c02.jpg scan_box=1039,2165,1174,2213 size=700x249
2026-12-02 08:59:04 UTC  READINGS  places=17 letters=34 seen_sha256=c717befeccce2bab966a93f2c92b31d637e7cfc583b5134a37e05994464ff720
2026-12-02 08:59:42 UTC  CROP  P12 P12_c03.jpg scan_box=1442,1057,1576,1110 size=700x277
2026-12-02 08:59:42 UTC  CROP  P12 P12_c04.jpg scan_box=972,1063,1105,1123 size=700x316
2026-12-02 08:59:42 UTC  CROP  P09 P09_c02.jpg scan_box=1358,472,1511,556 size=700x384
2026-12-02 09:00:25 UTC  CROP  P12 P12_c05.jpg scan_box=1481,1043,1571,1091 size=700x373
2026-12-02 09:02:19 UTC  APPLY  places=17 changed=5 page_sha256=662261df1a90d89af0b09c4fb601ad4200bf631668ca3aa43d0dc1ae02256320 answers_sha256=56c342ffd43af0eb88affab2f2fce691c51d625ae61ed682fbf16c14a72dcb6e unknown_commands=0
2026-12-02 09:02:19 UTC  DONE  all conditions hold
2026-12-02 09:03:56 UTC  DONE  all conditions hold
```
