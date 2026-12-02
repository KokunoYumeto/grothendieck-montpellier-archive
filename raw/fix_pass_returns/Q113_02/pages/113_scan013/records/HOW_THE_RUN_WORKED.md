# How the run worked: Q113_02_113_013

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q113_02_113_013

Page: cote 113, scan 13. Written by tools/done.py from out/progress.log, 2026-12-02 09:03:05 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 33 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 39 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

33 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 10 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 8 |
| PLAIN | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 15 |

| confidence | places |
|---|---|
| high | 17 |
| low | 7 |
| medium | 9 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 20 |
| kept, on a close-up | 15 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:35:59 UTC  PLACES  places=33 pictures=2 his=0 placed_by_map=33
2026-12-02 08:39:32 UTC  CROP  P01 P01_c01.jpg scan_box=116,268,429,447 size=700x400
2026-12-02 08:39:32 UTC  CROP  P02 P02_c01.jpg scan_box=292,438,541,583 size=700x408
2026-12-02 08:39:33 UTC  CROP  P03 P03_c01.jpg scan_box=82,625,425,756 size=700x267
2026-12-02 08:39:33 UTC  CROP  P04 P04_c01.jpg scan_box=349,772,624,883 size=700x283
2026-12-02 08:39:33 UTC  CROP  P05 P05_c01.jpg scan_box=680,825,1110,965 size=700x228
2026-12-02 08:39:33 UTC  CROP  P06 P06_c01.jpg scan_box=347,959,517,1132 size=688x700 on=G02
2026-12-02 08:39:33 UTC  CROP  P07 P07_c01.jpg scan_box=90,1211,260,1374 size=700x671 on=G02
2026-12-02 08:39:33 UTC  CROP  P08 P08_c01.jpg scan_box=259,1329,563,1473 size=700x332 on=G02
2026-12-02 08:39:34 UTC  CROP  P09 P09_c01.jpg scan_box=62,1528,332,1689 size=700x417 on=G02
2026-12-02 08:39:34 UTC  CROP  P10 P10_c01.jpg scan_box=965,1498,1313,1809 size=700x626 on=page.jpg
2026-12-02 08:39:34 UTC  CROP  P11 P11_c01.jpg scan_box=1264,157,1509,260 size=700x294
2026-12-02 08:39:34 UTC  CROP  P12 P12_c01.jpg scan_box=1366,244,1526,330 size=700x376
2026-12-02 08:39:34 UTC  CROP  P13 P13_c01.jpg scan_box=1594,222,1951,345 size=700x241
2026-12-02 08:39:35 UTC  CROP  P14 P14_c01.jpg scan_box=1296,509,1426,652 size=636x700
2026-12-02 08:39:35 UTC  CROP  P17 P17_c01.jpg scan_box=1545,901,1924,1081 size=700x332 on=G02
2026-12-02 08:39:35 UTC  CROP  P18 P18_c01.jpg scan_box=1584,1045,1795,1146 size=700x335 on=G02
2026-12-02 08:39:35 UTC  CROP  P19 P19_c01.jpg scan_box=1471,1225,1832,1439 size=700x415
2026-12-02 08:39:35 UTC  CROP  P20 P20_c01.jpg scan_box=1458,1430,2122,1716 size=700x302 on=page.jpg
2026-12-02 08:39:35 UTC  CROP  P21 P21_c01.jpg scan_box=2044,1617,2174,1799 size=500x700 on=page.jpg
2026-12-02 08:39:36 UTC  CROP  P22 P22_c01.jpg scan_box=1271,1715,1520,1882 size=700x469 on=page.jpg
2026-12-02 08:39:36 UTC  CROP  P23 P23_c01.jpg scan_box=1551,1824,1956,2027 size=700x351 on=page.jpg
2026-12-02 08:39:37 UTC  CROP  P24 P24_c01.jpg scan_box=1292,2099,1764,2291 size=700x285 on=page.jpg
2026-12-02 08:39:37 UTC  CROP  P25 P25_c01.jpg scan_box=1722,2286,2179,2457 size=700x262 on=page.jpg
2026-12-02 08:39:37 UTC  CROP  P26 P26_c01.jpg scan_box=1302,2322,1889,2488 size=700x198 on=page.jpg
2026-12-02 08:39:37 UTC  CROP  P27 P27_c01.jpg scan_box=1271,2498,1759,2659 size=700x231 on=page.jpg
2026-12-02 08:39:37 UTC  CROP  P28 P28_c01.jpg scan_box=1712,2493,2148,2670 size=700x284 on=page.jpg
2026-12-02 08:39:37 UTC  CROP  P29 P29_c01.jpg scan_box=1302,2571,2018,2794 size=700x218 on=page.jpg
2026-12-02 08:39:38 UTC  CROP  P30 P30_c01.jpg scan_box=129,1835,1110,2037 size=700x144 on=page.jpg
2026-12-02 08:39:38 UTC  CROP  P31 P31_c01.jpg scan_box=72,1954,1131,2141 size=700x124 on=page.jpg
2026-12-02 08:39:38 UTC  CROP  P32 P32_c01.jpg scan_box=72,2032,934,2229 size=700x160 on=page.jpg
2026-12-02 08:39:38 UTC  CROP  P33 P33_c01.jpg scan_box=160,2177,846,2390 size=700x217 on=page.jpg
2026-12-02 08:39:38 UTC  CROP  P34 P34_c01.jpg scan_box=949,1653,1173,2291 size=246x700 on=page.jpg
2026-12-02 08:39:39 UTC  CROP  P35 P35_c01.jpg scan_box=949,2275,1178,2872 size=269x700 on=page.jpg
2026-12-02 08:42:04 UTC  CROP  P26 P26_c02.jpg scan_box=1940,2317,2081,2462 size=681x700 on=page.jpg
2026-12-02 08:42:04 UTC  CROP  P28 P28_c02.jpg scan_box=1634,2545,1764,2670 size=700x673 on=page.jpg
2026-12-02 08:42:04 UTC  CROP  P30 P30_c02.jpg scan_box=1292,2648,1801,2784 size=700x187 on=page.jpg
2026-12-02 08:42:04 UTC  CROP  P31 P31_c02.jpg scan_box=876,1980,1292,2151 size=700x288 on=page.jpg
2026-12-02 08:42:04 UTC  CROP  P34 P34_c02.jpg scan_box=949,2389,1173,2488 size=700x309 on=page.jpg
2026-12-02 08:42:05 UTC  CROP  P35 P35_c02.jpg scan_box=949,1430,1173,1747 size=495x700 on=page.jpg
2026-12-02 08:46:09 UTC  READINGS  places=33 letters=66 seen_sha256=9e8ca3761307fdbdf84681001d31003476f7b94a5bf1fc359a815d6992690c75
2026-12-02 08:48:57 UTC  CROP  X01 X01_c01.jpg scan_box=1327,156,1496,260 size=700x431 on=G01
2026-12-02 08:48:58 UTC  CROP  X02 X02_c01.jpg scan_box=1333,2223,2034,2364 size=700x141 on=page.jpg
2026-12-02 08:48:58 UTC  CROP  X03 X03_c01.jpg scan_box=705,2000,1271,2229 size=700x283 on=page.jpg
2026-12-02 08:59:44 UTC  APPLY  places=33 changed=20 page_sha256=f67f5cb586749999a521f406eaa8bc5af01bd4ee5287ce3ea1f1fbedca30aad8 answers_sha256=ad2bffb6bd48bb1c67f5ebe5afd593299436fba214785d0d57f151d780a6cf06 unknown_commands=0
2026-12-02 08:59:44 UTC  DONE  all conditions hold
2026-12-02 09:01:58 UTC  DONE  all conditions hold
2026-12-02 09:03:05 UTC  DONE  all conditions hold
```
