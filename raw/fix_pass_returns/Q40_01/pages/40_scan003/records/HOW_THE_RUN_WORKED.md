# How the run worked: Q40_01_40_003

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q40_01_40_003

Page: cote 40, scan 3. Written by tools/done.py from out/progress.log, 2026-12-02 13:01:56 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 3 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 11 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:35:05 UTC  PLACES  places=16 pictures=5 his=0 placed_by_map=19
2026-12-02 12:36:41 UTC  CROP  P01 P01_c01.jpg scan_box=278,50,536,140 size=700x244
2026-12-02 12:36:41 UTC  CROP  P03 P03_c01.jpg scan_box=887,79,1091,151 size=700x247
2026-12-02 12:36:41 UTC  CROP  P04 P04_c01.jpg scan_box=764,145,1061,235 size=700x212
2026-12-02 12:36:41 UTC  CROP  P04 P04_c02.jpg scan_box=661,222,736,318 size=547x700
2026-12-02 12:36:41 UTC  CROP  P04 P04_c03.jpg scan_box=1440,229,1693,323 size=700x260
2026-12-02 12:36:42 UTC  CROP  P05 P05_c01.jpg scan_box=469,336,1161,446 size=700x111
2026-12-02 12:36:42 UTC  CROP  P06 P06_c01.jpg scan_box=592,442,973,487 size=700x83
2026-12-02 12:36:42 UTC  CROP  P07 P07_c01.jpg scan_box=593,680,716,756 size=700x433
2026-12-02 12:36:42 UTC  CROP  P09 P09_c01.jpg scan_box=346,1008,423,1058 size=700x455
2026-12-02 12:36:42 UTC  CROP  P10 P10_c01.jpg scan_box=513,983,605,1070 size=700x662
2026-12-02 12:36:43 UTC  CROP  P11 P11_c01.jpg scan_box=533,1142,1008,1247 size=700x155
2026-12-02 12:36:43 UTC  CROP  P12 P12_c01.jpg scan_box=767,1178,947,1233 size=700x214
2026-12-02 12:36:43 UTC  CROP  P13 P13_c01.jpg scan_box=955,1275,1326,1374 size=700x187
2026-12-02 12:36:43 UTC  CROP  P13 P13_c02.jpg scan_box=1374,1290,1648,1365 size=700x192
2026-12-02 12:36:43 UTC  CROP  P14 P14_c01.jpg scan_box=558,1449,720,1513 size=700x277
2026-12-02 12:36:44 UTC  CROP  P15 P15_c01.jpg scan_box=1277,1532,1398,1588 size=700x324
2026-12-02 12:36:44 UTC  CROP  P16 P16_c01.jpg scan_box=1395,1615,1629,1693 size=700x233
2026-12-02 12:36:44 UTC  CROP  P17 P17_c01.jpg scan_box=544,1922,986,2006 size=700x133
2026-12-02 12:36:44 UTC  CROP  P19 P19_c01.jpg scan_box=889,2083,1036,2182 size=700x471
2026-12-02 12:37:33 UTC  READINGS  places=16 letters=30 seen_sha256=9e851e84df9802d4512158fd20cfd9ea5e88b316f146f55348e2f0ea89f5e9c5
2026-12-02 12:39:54 UTC  APPLY  places=16 changed=5 page_sha256=0e9023d2e66bf95ae1bf763f2d30f89f427a46fc67490d888bb2c8f1009a6ce6 answers_sha256=e53b52fc92f5055d96de3bd351fb9308350dbab9df51eeabe42d65b9494855fb unknown_commands=0
2026-12-02 12:39:55 UTC  DONE  all conditions hold
2026-12-02 13:01:56 UTC  DONE  all conditions hold
```
