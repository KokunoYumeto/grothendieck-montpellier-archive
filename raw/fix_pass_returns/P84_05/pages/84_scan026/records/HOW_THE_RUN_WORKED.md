# How the run worked: P84_05_84_026

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P84_05_84_026

Page: cote 84, scan 26. Written by tools/done.py from out/progress.log, 2026-12-02 08:34:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 4 |
| SKELETON | 4 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 13 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 7 |
| kept, without a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-01 18:41:09 UTC  PLACES  places=16 pictures=5 his=0 placed_by_map=18
2026-12-01 18:41:44 UTC  CROP  P01 P01_c01.jpg scan_box=1540,21,1634,145 size=531x700
2026-12-01 18:41:45 UTC  CROP  P04 P04_c01.jpg scan_box=952,537,1154,596 size=700x204
2026-12-01 18:41:45 UTC  CROP  P05 P05_c01.jpg scan_box=1233,485,1636,568 size=700x144
2026-12-01 18:41:45 UTC  CROP  P06 P06_c01.jpg scan_box=653,649,921,752 size=700x269
2026-12-01 18:41:46 UTC  CROP  P06 P06_c02.jpg scan_box=1043,632,1335,762 size=700x312
2026-12-01 18:41:46 UTC  CROP  P06 P06_c03.jpg scan_box=1350,613,1640,734 size=700x292
2026-12-01 18:41:47 UTC  CROP  P09 P09_c01.jpg scan_box=299,982,780,1078 size=700x140
2026-12-01 18:41:47 UTC  CROP  P13 P13_c01.jpg scan_box=1481,1331,1599,1418 size=700x516
2026-12-01 18:41:47 UTC  CROP  P14 P14_c01.jpg scan_box=1178,1475,1260,1527 size=700x444
2026-12-01 18:41:48 UTC  CROP  P15 P15_c01.jpg scan_box=742,1565,1045,1705 size=700x323
2026-12-01 18:41:49 UTC  CROP  P16 P16_c01.jpg scan_box=680,1772,874,1869 size=700x350
2026-12-01 18:41:51 UTC  CROP  P16 P16_c02.jpg scan_box=916,1719,1050,1812 size=700x486
2026-12-01 18:41:51 UTC  CROP  P16 P16_c03.jpg scan_box=1084,1748,1221,1827 size=700x404
2026-12-01 18:41:52 UTC  CROP  P17 P17_c01.jpg scan_box=280,1918,570,1992 size=700x179
2026-12-01 18:41:52 UTC  CROP  P18 P18_c01.jpg scan_box=517,1981,842,2117 size=700x293
2026-12-01 18:41:52 UTC  CROP  P18 P18_c02.jpg scan_box=1011,1930,1309,2045 size=700x270
2026-12-01 18:41:53 UTC  CROP  P18 P18_c03.jpg scan_box=1350,1927,1608,2032 size=700x285
2026-12-01 18:41:53 UTC  CROP  P18 P18_c04.jpg scan_box=685,2145,1203,2345 size=700x270
2026-12-01 18:42:21 UTC  CROP  P19 P19_c01.jpg scan_box=143,187,619,706 size=642x700 on=page.jpg
2026-12-01 18:42:22 UTC  CROP  P19 P19_c02.jpg scan_box=15,534,423,1089 size=515x700 on=page.jpg
2026-12-02 08:04:48 UTC  READINGS  places=16 letters=32 seen_sha256=5f273e30dea25c908c0adcd9d8305781820648db4d988760cfcf7aad48e4c5c3
2026-12-02 08:06:08 UTC  CROP  P05 P05_c02.jpg scan_box=1286,550,1438,624 size=700x341
2026-12-02 08:08:32 UTC  APPLY  places=16 changed=5 page_sha256=a402650c428cd1d3c10c6adebdd0f9a9a36ce968feb9aad6f1cd34484e925c6b answers_sha256=cc63631a202766299ad7950db28e6f18c9c3a705651149da6ed480c09ab343eb unknown_commands=0
2026-12-02 08:08:32 UTC  DONE  all conditions hold
2026-12-02 08:34:02 UTC  APPLY  places=16 changed=5 page_sha256=a402650c428cd1d3c10c6adebdd0f9a9a36ce968feb9aad6f1cd34484e925c6b answers_sha256=08c4123abfee2459f26b26f89fedf579783096b59830567c9be7b191f99a7585 unknown_commands=0
2026-12-02 08:34:02 UTC  DONE  all conditions hold
```
