# How the run worked: Q157x5_71_157-5_357

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_71_157-5_357

Page: cote 157-5, scan 357. Written by tools/done.py from out/progress.log, 2026-12-03 18:21:45 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 10 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 9 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:16:57 UTC  PLACES  places=14 pictures=5 his=0 placed_by_map=19
2026-12-03 18:17:39 UTC  CROP  P01 P01_c01.jpg scan_box=647,29,813,124 size=700x401
2026-12-03 18:17:39 UTC  CROP  P02 P02_c01.jpg scan_box=1366,144,1459,231 size=700x655
2026-12-03 18:17:40 UTC  CROP  P03 P03_c01.jpg scan_box=941,242,1108,325 size=700x348
2026-12-03 18:17:40 UTC  CROP  P04 P04_c01.jpg scan_box=929,522,1364,616 size=700x151
2026-12-03 18:17:40 UTC  CROP  P05 P05_c01.jpg scan_box=402,793,760,926 size=700x260
2026-12-03 18:17:40 UTC  CROP  P06 P06_c01.jpg scan_box=580,881,1168,1071 size=700x226
2026-12-03 18:17:40 UTC  CROP  P08 P08_c01.jpg scan_box=1269,1287,1394,1374 size=700x487
2026-12-03 18:17:40 UTC  CROP  P09 P09_c01.jpg scan_box=575,1572,730,1665 size=700x420
2026-12-03 18:17:41 UTC  CROP  P10 P10_c01.jpg scan_box=1104,1542,1206,1646 size=687x700
2026-12-03 18:17:41 UTC  CROP  P10 P10_c02.jpg scan_box=1302,1478,1467,1559 size=700x344
2026-12-03 18:17:41 UTC  CROP  P12 P12_c01.jpg scan_box=470,1705,658,1790 size=700x316
2026-12-03 18:17:41 UTC  CROP  P14 P14_c01.jpg scan_box=1299,1650,1461,1723 size=700x315
2026-12-03 18:17:41 UTC  CROP  P15 P15_c01.jpg scan_box=232,1894,454,1964 size=700x221
2026-12-03 18:17:41 UTC  CROP  P15 P15_c02.jpg scan_box=1031,1805,1140,1905 size=700x642
2026-12-03 18:17:42 UTC  CROP  P19 P19_c01.jpg scan_box=1088,2213,1197,2297 size=700x539
2026-12-03 18:17:42 UTC  CROP  P21 P21_c01.jpg scan_box=11,1223,248,1577 size=469x700 on=G03
2026-12-03 18:19:02 UTC  READINGS  places=14 letters=14 seen_sha256=c8f0f211290426ee45e8b3ab50506fd7d4aa37091008938290aca6f62e38a654
2026-12-03 18:19:19 UTC  CROP  X01 X01_c01.jpg scan_box=1412,218,1655,345 size=700x366 on=G01
2026-12-03 18:19:19 UTC  CROP  X02 X02_c01.jpg scan_box=1169,417,1493,520 size=700x223 on=G02
2026-12-03 18:21:45 UTC  APPLY  places=14 changed=13 page_sha256=d633c90cd42c05b4ebb94921a85cf68162ea6a0116497c4225fbba6b30563ad9 answers_sha256=3f06be2b8d085570dbfb17e40c4d5aecb505cca09a5a48e8a7cc79abab15eb4a unknown_commands=0
2026-12-03 18:21:45 UTC  DONE  all conditions hold
```
