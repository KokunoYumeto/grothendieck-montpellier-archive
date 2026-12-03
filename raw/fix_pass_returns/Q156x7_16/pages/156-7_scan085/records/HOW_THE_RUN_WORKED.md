# How the run worked: Q156x7_16_156-7_085

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x7_16_156-7_085

Page: cote 156-7, scan 85. Written by tools/done.py from out/progress.log, 2026-12-03 14:56:54 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 1 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 6 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SKELETON | 4 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 10 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:52:07 UTC  PLACES  places=12 pictures=4 his=1 placed_by_map=15
2026-12-03 14:52:59 UTC  CROP  P01 P01_c01.jpg scan_box=455,486,551,605 size=565x700
2026-12-03 14:52:59 UTC  CROP  P02 P02_c01.jpg scan_box=746,485,935,595 size=700x407
2026-12-03 14:52:59 UTC  CROP  P04 P04_c01.jpg scan_box=869,722,1307,839 size=700x187
2026-12-03 14:52:59 UTC  CROP  P06 P06_c01.jpg scan_box=975,1003,1100,1100 size=700x543
2026-12-03 14:53:00 UTC  CROP  P08 P08_c01.jpg scan_box=1358,1372,1489,1447 size=700x401
2026-12-03 14:53:00 UTC  CROP  P10 P10_c01.jpg scan_box=849,1608,1003,1699 size=700x414
2026-12-03 14:53:00 UTC  CROP  P10 P10_c02.jpg scan_box=1176,1578,1377,1690 size=700x390
2026-12-03 14:53:00 UTC  CROP  P11 P11_c01.jpg scan_box=1239,1706,1567,1830 size=700x265
2026-12-03 14:53:00 UTC  CROP  P12 P12_c01.jpg scan_box=806,1885,940,1970 size=700x444
2026-12-03 14:53:01 UTC  CROP  P13 P13_c01.jpg scan_box=855,1981,1115,2127 size=700x393
2026-12-03 14:53:01 UTC  CROP  P15 P15_c01.jpg scan_box=853,2180,976,2301 size=700x689
2026-12-03 14:53:01 UTC  CROP  P15 P15_c02.jpg scan_box=1194,2163,1441,2259 size=700x272
2026-12-03 14:53:30 UTC  CROP  P05 P05_c01.jpg scan_box=813,824,1021,906 size=700x276
2026-12-03 14:53:30 UTC  CROP  P14 P14_c01.jpg scan_box=319,2095,804,2200 size=700x152
2026-12-03 14:53:30 UTC  CROP  P16 P16_c01.jpg scan_box=1311,1972,1670,2108 size=700x265 on=page.jpg
2026-12-03 14:54:01 UTC  READINGS  places=12 letters=20 seen_sha256=809c8154f5d37e451c2b327f69709e8189a026164f6736a604982508404baa3a
2026-12-03 14:54:45 UTC  CROP  P11 P11_c02.jpg scan_box=1057,1744,1239,1826 size=700x315
2026-12-03 14:55:51 UTC  CROP  P16 P16_c02.jpg scan_box=1550,1920,1674,2080 size=542x700 on=page.jpg
2026-12-03 14:56:54 UTC  APPLY  places=12 changed=6 page_sha256=acc98faa46d95481fb5aa304cb6e94da5966f566eb12aebebe93b953c37d4f44 answers_sha256=5eea1287961b61ae4d309fcbc283fc8d0949835b91f7e8408b4a86ce30997baf unknown_commands=0
2026-12-03 14:56:54 UTC  DONE  all conditions hold
```
