# How the run worked: Q101_05_101_029

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q101_05_101_029

Page: cote 101, scan 29. Written by tools/done.py from out/progress.log, 2026-12-02 12:05:17 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 7 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 3 |
| PLAIN | 1 |
| SENSE | 2 |
| SKELETON | 4 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 13 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 9 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:37:22 UTC  PLACES  places=19 pictures=5 his=0 placed_by_map=27
2026-12-02 11:38:36 UTC  CROP  P03 P03_c01.jpg scan_box=740,253,826,337 size=700x684
2026-12-02 11:38:36 UTC  CROP  P04 P04_c01.jpg scan_box=1391,373,1517,442 size=700x383
2026-12-02 11:38:36 UTC  CROP  P07 P07_c01.jpg scan_box=327,737,753,818 size=700x133
2026-12-02 11:38:37 UTC  CROP  P08 P08_c01.jpg scan_box=1066,741,1399,844 size=700x217
2026-12-02 11:38:37 UTC  CROP  P10 P10_c01.jpg scan_box=902,975,1407,1073 size=700x136
2026-12-02 11:38:37 UTC  CROP  P11 P11_c01.jpg scan_box=796,1067,893,1198 size=518x700
2026-12-02 11:38:37 UTC  CROP  P12 P12_c01.jpg scan_box=1220,1210,1382,1291 size=700x350
2026-12-02 11:38:37 UTC  CROP  P13 P13_c01.jpg scan_box=1435,1206,1585,1314 size=700x504
2026-12-02 11:38:37 UTC  CROP  P15 P15_c01.jpg scan_box=656,1322,742,1415 size=647x700
2026-12-02 11:38:38 UTC  CROP  P16 P16_c01.jpg scan_box=1034,1340,1150,1416 size=700x459
2026-12-02 11:38:38 UTC  CROP  P16 P16_c02.jpg scan_box=1176,1301,1458,1425 size=700x308
2026-12-02 11:38:38 UTC  CROP  P17 P17_c01.jpg scan_box=1309,1417,1456,1500 size=700x395
2026-12-02 11:38:38 UTC  CROP  P18 P18_c01.jpg scan_box=692,1617,857,1738 size=700x513
2026-12-02 11:38:38 UTC  CROP  P18 P18_c02.jpg scan_box=955,1612,1346,1761 size=700x267
2026-12-02 11:38:38 UTC  CROP  P19 P19_c01.jpg scan_box=1021,1775,1239,1860 size=700x273
2026-12-02 11:38:38 UTC  CROP  P20 P20_c01.jpg scan_box=713,1854,819,1938 size=700x555
2026-12-02 11:38:39 UTC  CROP  P20 P20_c02.jpg scan_box=1062,1850,1247,1940 size=700x341
2026-12-02 11:38:39 UTC  CROP  P21 P21_c01.jpg scan_box=943,1925,1055,1997 size=700x450
2026-12-02 11:38:39 UTC  CROP  P22 P22_c01.jpg scan_box=1117,1936,1292,2004 size=700x272
2026-12-02 11:38:39 UTC  CROP  P24 P24_c01.jpg scan_box=408,1982,554,2050 size=700x326
2026-12-02 11:38:39 UTC  CROP  P26 P26_c01.jpg scan_box=1284,1984,1430,2055 size=700x340
2026-12-02 11:39:53 UTC  READINGS  places=19 letters=37 seen_sha256=e695a3313c4d6e86713d8cba0a78544dabd0f9c775a46d9b21a6ce949d3b6344
2026-12-02 11:41:28 UTC  CROP  P18 P18_c03.jpg scan_box=392,1625,505,1708 size=700x514
2026-12-02 11:41:28 UTC  CROP  P20 P20_c03.jpg scan_box=410,1856,548,1938 size=700x416
2026-12-02 11:43:12 UTC  APPLY  places=19 changed=9 page_sha256=bff41dbc5eeb967a65da24c766ef46cf854cb69a8d605e91989d8eea0e40a8de answers_sha256=8a7ad07cdeaa0be9ea4692d11fd8cbb130dcb3018e30bbaa0746093d97b758b2 unknown_commands=0
2026-12-02 11:43:12 UTC  DONE  all conditions hold
2026-12-02 12:04:31 UTC  APPLY  places=19 changed=9 page_sha256=bff41dbc5eeb967a65da24c766ef46cf854cb69a8d605e91989d8eea0e40a8de answers_sha256=8a7ad07cdeaa0be9ea4692d11fd8cbb130dcb3018e30bbaa0746093d97b758b2 unknown_commands=0
2026-12-02 12:04:31 UTC  DONE  all conditions hold
2026-12-02 12:05:17 UTC  DONE  all conditions hold
```
