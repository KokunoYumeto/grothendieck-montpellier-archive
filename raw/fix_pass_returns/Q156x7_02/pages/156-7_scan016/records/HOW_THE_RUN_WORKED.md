# How the run worked: Q156x7_02_156-7_016

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x7_02_156-7_016

Page: cote 156-7, scan 16. Written by tools/done.py from out/progress.log, 2026-12-03 08:55:47 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 27 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 29 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

27 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 8 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 4 |
| SKELETON | 6 |
| STROKE | 16 |

| confidence | places |
|---|---|
| high | 14 |
| low | 2 |
| medium | 11 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 18 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:49:27 UTC  PLACES  places=27 pictures=6 his=0 placed_by_map=30
2026-12-03 08:50:36 UTC  CROP  P01 P01_c01.jpg scan_box=270,169,492,232 size=700x199
2026-12-03 08:50:37 UTC  CROP  P02 P02_c01.jpg scan_box=290,234,534,299 size=700x186
2026-12-03 08:50:37 UTC  CROP  P03 P03_c01.jpg scan_box=836,206,1001,277 size=700x301
2026-12-03 08:50:37 UTC  CROP  P04 P04_c01.jpg scan_box=975,840,1154,931 size=700x356
2026-12-03 08:50:37 UTC  CROP  P04 P04_c02.jpg scan_box=681,396,776,498 size=652x700
2026-12-03 08:50:37 UTC  CROP  P05 P05_c01.jpg scan_box=452,936,601,1040 size=700x489
2026-12-03 08:50:37 UTC  CROP  P06 P06_c01.jpg scan_box=1491,904,1632,985 size=700x402
2026-12-03 08:50:38 UTC  CROP  P07 P07_c01.jpg scan_box=535,1032,965,1117 size=700x138
2026-12-03 08:50:38 UTC  CROP  P08 P08_c01.jpg scan_box=724,1184,1025,1347 size=700x379
2026-12-03 08:50:38 UTC  CROP  P08 P08_c02.jpg scan_box=942,1406,1106,1488 size=700x350
2026-12-03 08:50:38 UTC  CROP  P09 P09_c01.jpg scan_box=826,1478,925,1554 size=700x537
2026-12-03 08:50:38 UTC  CROP  P12 P12_c01.jpg scan_box=474,1576,700,1666 size=700x279
2026-12-03 08:50:38 UTC  CROP  P13 P13_c01.jpg scan_box=959,1575,1148,1640 size=700x241
2026-12-03 08:50:39 UTC  CROP  P14 P14_c01.jpg scan_box=232,1756,400,1836 size=700x333
2026-12-03 08:50:39 UTC  CROP  P15 P15_c01.jpg scan_box=725,1720,900,1816 size=700x384
2026-12-03 08:50:39 UTC  CROP  P16 P16_c01.jpg scan_box=911,1711,1112,1813 size=700x355
2026-12-03 08:50:39 UTC  CROP  P17 P17_c01.jpg scan_box=468,1798,724,1899 size=700x276
2026-12-03 08:50:39 UTC  CROP  P18 P18_c01.jpg scan_box=1009,1814,1265,1883 size=700x189
2026-12-03 08:50:40 UTC  CROP  P19 P19_c01.jpg scan_box=1544,1801,1679,1892 size=700x472
2026-12-03 08:50:40 UTC  CROP  P20 P20_c01.jpg scan_box=444,1907,638,1981 size=700x267
2026-12-03 08:50:40 UTC  CROP  P21 P21_c01.jpg scan_box=773,1892,1027,1983 size=700x251
2026-12-03 08:50:40 UTC  CROP  P22 P22_c01.jpg scan_box=1357,1881,1653,1965 size=700x199
2026-12-03 08:50:40 UTC  CROP  P23 P23_c01.jpg scan_box=262,2012,416,2098 size=700x391
2026-12-03 08:50:40 UTC  CROP  P25 P25_c01.jpg scan_box=994,2061,1372,2124 size=700x117
2026-12-03 08:50:41 UTC  CROP  P26 P26_c01.jpg scan_box=290,2164,489,2233 size=700x243
2026-12-03 08:50:41 UTC  CROP  P27 P27_c01.jpg scan_box=506,2155,689,2218 size=700x241
2026-12-03 08:50:41 UTC  CROP  P28 P28_c01.jpg scan_box=1088,2129,1346,2199 size=700x190
2026-12-03 08:50:41 UTC  CROP  P29 P29_c01.jpg scan_box=874,2209,1084,2273 size=700x213
2026-12-03 08:50:41 UTC  CROP  P30 P30_c01.jpg scan_box=915,2280,1089,2341 size=700x245
2026-12-03 08:52:33 UTC  READINGS  places=27 letters=50 seen_sha256=92ac2713d90659c7995cff74d8737c3483f62e7a0f7f2084397b8550a1f41714
2026-12-03 08:54:16 UTC  CROP  X01 X01_c01.jpg scan_box=747,2141,904,2205 size=700x285 on=G06
2026-12-03 08:55:47 UTC  APPLY  places=27 changed=18 page_sha256=387ab9e0baf9653b4b9df8983fa50cd61523d718ac1b878eb681bd3b8799a010 answers_sha256=ac053cf8fd37e019517797b8d11ca4d7ca0e9baa00fc0c092de2523e60d0cd28 unknown_commands=0
2026-12-03 08:55:47 UTC  DONE  all conditions hold
```
