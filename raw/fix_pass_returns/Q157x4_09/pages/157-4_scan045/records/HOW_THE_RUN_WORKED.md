# How the run worked: Q157x4_09_157-4_045

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_09_157-4_045

Page: cote 157-4, scan 45. Written by tools/done.py from out/progress.log, 2026-12-03 16:22:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SKELETON | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 2 |
| medium | 7 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:15:11 UTC  PLACES  places=9 pictures=4 his=0 placed_by_map=15
2026-12-03 16:16:20 UTC  CROP  P01 P01_c01.jpg scan_box=475,177,697,282 size=700x331
2026-12-03 16:16:20 UTC  CROP  P03 P03_c01.jpg scan_box=447,398,622,532 size=700x536
2026-12-03 16:16:21 UTC  CROP  P03 P03_c02.jpg scan_box=821,485,1138,596 size=700x245
2026-12-03 16:16:21 UTC  CROP  P05 P05_c01.jpg scan_box=758,774,1016,907 size=700x361
2026-12-03 16:16:21 UTC  CROP  P06 P06_c01.jpg scan_box=921,1172,1465,1283 size=700x143
2026-12-03 16:16:21 UTC  CROP  P09 P09_c01.jpg scan_box=213,1557,316,1667 size=655x700
2026-12-03 16:16:21 UTC  CROP  P10 P10_c01.jpg scan_box=490,1650,628,1767 size=700x593
2026-12-03 16:16:21 UTC  CROP  P12 P12_c01.jpg scan_box=297,1902,472,2011 size=700x436
2026-12-03 16:16:22 UTC  CROP  P14 P14_c01.jpg scan_box=1308,1815,1521,1914 size=700x325
2026-12-03 16:16:22 UTC  CROP  P14 P14_c02.jpg scan_box=320,1985,477,2073 size=700x392
2026-12-03 16:16:22 UTC  CROP  P15 P15_c01.jpg scan_box=1403,2080,1615,2196 size=700x383
2026-12-03 16:17:57 UTC  CROP  P05 P05_c02.jpg scan_box=523,794,625,881 size=700x597
2026-12-03 16:19:08 UTC  READINGS  places=9 letters=9 seen_sha256=801e521dde8cc57d569f1eeb48113391fdbd8adc8e0bc3f11e21c833b6ace4ba
2026-12-03 16:21:03 UTC  CROP  P05 P05_c03.jpg scan_box=988,904,1162,978 size=700x298
2026-12-03 16:22:08 UTC  APPLY  places=9 changed=7 page_sha256=44eee3610ee343addb48694fce60dfae9c1cf369bddabc7c14ff818a46d317f3 answers_sha256=27d349a8f88662814d96ba1a7fccd3aa98442784110a0f145222c0083f6ec662 unknown_commands=0
2026-12-03 16:22:08 UTC  DONE  all conditions hold
```
