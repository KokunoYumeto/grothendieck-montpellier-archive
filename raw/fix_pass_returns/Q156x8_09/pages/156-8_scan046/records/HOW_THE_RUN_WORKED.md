# How the run worked: Q156x8_09_156-8_046

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x8_09_156-8_046

Page: cote 156-8, scan 46. Written by tools/done.py from out/progress.log, 2026-12-03 11:59:50 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 3 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| PLAIN | 1 |
| SKELETON | 2 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 11 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-03 11:54:49 UTC  PLACES  places=17 pictures=8 his=0 placed_by_map=27
2026-12-03 11:55:46 UTC  CROP  P04 P04_c01.jpg scan_box=1334,331,1522,409 size=700x290
2026-12-03 11:55:46 UTC  CROP  P05 P05_c01.jpg scan_box=832,409,909,475 size=700x600
2026-12-03 11:55:46 UTC  CROP  P06 P06_c01.jpg scan_box=1410,403,1582,472 size=700x281
2026-12-03 11:55:46 UTC  CROP  P08 P08_c01.jpg scan_box=691,590,915,724 size=700x419
2026-12-03 11:55:46 UTC  CROP  P09 P09_c01.jpg scan_box=537,717,653,787 size=700x422
2026-12-03 11:55:46 UTC  CROP  P09 P09_c02.jpg scan_box=721,784,900,889 size=700x411
2026-12-03 11:55:46 UTC  CROP  P13 P13_c01.jpg scan_box=553,1258,717,1332 size=700x316
2026-12-03 11:55:47 UTC  CROP  P15 P15_c01.jpg scan_box=455,1405,600,1476 size=700x343
2026-12-03 11:55:47 UTC  CROP  P17 P17_c01.jpg scan_box=713,1422,1037,1515 size=700x201
2026-12-03 11:55:47 UTC  CROP  P18 P18_c01.jpg scan_box=826,1525,1056,1668 size=700x435
2026-12-03 11:56:11 UTC  CROP  P19 P19_c01.jpg scan_box=436,1755,522,1821 size=700x537
2026-12-03 11:56:11 UTC  CROP  P21 P21_c01.jpg scan_box=509,1877,837,1955 size=700x166
2026-12-03 11:56:11 UTC  CROP  P22 P22_c01.jpg scan_box=840,1946,1029,2057 size=700x411
2026-12-03 11:56:11 UTC  CROP  P23 P23_c01.jpg scan_box=316,2024,765,2120 size=700x150
2026-12-03 11:56:11 UTC  CROP  P24 P24_c01.jpg scan_box=656,2107,772,2174 size=700x404
2026-12-03 11:56:11 UTC  CROP  P25 P25_c01.jpg scan_box=336,2176,886,2241 size=700x83
2026-12-03 11:56:11 UTC  CROP  P28 P28_c01.jpg scan_box=1050,2269,1123,2329 size=700x575
2026-12-03 11:56:12 UTC  CROP  P29 P29_c01.jpg scan_box=19,640,459,1040 size=700x636
2026-12-03 11:56:52 UTC  READINGS  places=17 letters=34 seen_sha256=cfa9d5bb8fcb74c4bbec0791612ed57e0173bf64583b48d6e4bb26051625fc63
2026-12-03 11:57:57 UTC  CROP  P09 P09_c03.jpg scan_box=710,607,899,715 size=700x400
2026-12-03 11:57:57 UTC  CROP  P13 P13_c02.jpg scan_box=607,1186,717,1322 size=566x700
2026-12-03 11:57:57 UTC  CROP  P29 P29_c02.jpg scan_box=15,690,429,1012 size=700x544
2026-12-03 11:59:49 UTC  APPLY  places=17 changed=6 page_sha256=6cd3bad27aa92a49a0da3edd3f1c45940e785e270cbbada1361725e390e1fa43 answers_sha256=6e6c70f86d52d27985ffb03f5f2e5aec4a25b36a259d4b59a8d025f27410ee93 unknown_commands=0
2026-12-03 11:59:50 UTC  DONE  all conditions hold
```
