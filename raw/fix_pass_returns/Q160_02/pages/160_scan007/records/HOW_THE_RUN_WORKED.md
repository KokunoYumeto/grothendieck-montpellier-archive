# How the run worked: Q160_02_160_007

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q160_02_160_007

Page: cote 160, scan 7. Written by tools/done.py from out/progress.log, 2026-12-02 09:33:37 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 5 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| PLAIN | 1 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 11 |
| low | 2 |
| medium | 8 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 10 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:48:52 UTC  PLACES  places=21 pictures=4 his=0 placed_by_map=23
2026-12-02 08:50:12 UTC  CROP  P01 P01_c01.jpg scan_box=195,39,513,125 size=700x189
2026-12-02 08:50:13 UTC  CROP  P02 P02_c01.jpg scan_box=920,23,1020,66 size=700x301
2026-12-02 08:50:13 UTC  CROP  P04 P04_c01.jpg scan_box=1318,42,1437,139 size=700x571
2026-12-02 08:50:13 UTC  CROP  P05 P05_c01.jpg scan_box=734,123,829,205 size=700x604
2026-12-02 08:50:13 UTC  CROP  P06 P06_c01.jpg scan_box=836,126,1044,217 size=700x306
2026-12-02 08:50:13 UTC  CROP  P07 P07_c01.jpg scan_box=1549,149,1641,207 size=700x441
2026-12-02 08:50:13 UTC  CROP  P10 P10_c01.jpg scan_box=872,245,1008,328 size=700x427
2026-12-02 08:50:14 UTC  CROP  P11 P11_c01.jpg scan_box=931,321,1227,504 size=700x433
2026-12-02 08:50:14 UTC  CROP  P12 P12_c01.jpg scan_box=586,839,861,942 size=700x262
2026-12-02 08:50:14 UTC  CROP  P15 P15_c01.jpg scan_box=838,1153,994,1293 size=700x628
2026-12-02 08:50:14 UTC  CROP  P17 P17_c01.jpg scan_box=1365,1416,1540,1516 size=700x400
2026-12-02 08:50:14 UTC  CROP  P18 P18_c01.jpg scan_box=1027,1459,1250,1555 size=700x301
2026-12-02 08:50:14 UTC  CROP  P19 P19_c01.jpg scan_box=1393,1492,1489,1578 size=700x627
2026-12-02 08:50:15 UTC  CROP  P20 P20_c01.jpg scan_box=577,1575,1000,1668 size=700x154
2026-12-02 08:50:15 UTC  CROP  P20 P20_c02.jpg scan_box=1294,1569,1521,1662 size=700x287
2026-12-02 08:50:15 UTC  CROP  P22 P22_c01.jpg scan_box=1417,1861,1672,1961 size=700x275
2026-12-02 08:50:15 UTC  CROP  P23 P23_c01.jpg scan_box=1474,1994,1676,2123 size=700x447
2026-12-02 08:50:43 UTC  CROP  P08 P08_c01.jpg scan_box=351,199,531,274 size=700x292
2026-12-02 08:50:43 UTC  CROP  P09 P09_c01.jpg scan_box=629,194,908,256 size=700x156
2026-12-02 08:50:44 UTC  CROP  P12 P12_c02.jpg scan_box=907,839,1069,926 size=700x376
2026-12-02 08:50:44 UTC  CROP  P22 P22_c02.jpg scan_box=561,1838,955,1978 size=700x249
2026-12-02 08:50:44 UTC  CROP  P24 P24_c01.jpg scan_box=15,2275,100,2351 size=700x626
2026-12-02 08:52:43 UTC  READINGS  places=21 letters=41 seen_sha256=becd6c35f18e396674e0f6962616f0975630e7eb3ad7f93a538480adc30cc2b9
2026-12-02 09:00:27 UTC  CROP  P22 P22_c03.jpg scan_box=1252,1848,1433,1956 size=700x418
2026-12-02 09:02:24 UTC  APPLY  places=21 changed=9 page_sha256=2169bd97bc0c307e3bccd2d7dcbef773e3dca11b1dc16f04806d5627b6cd8100 answers_sha256=57a1f27cf803d9963b786ef15700f71f4969074ce686e3dc133a751ad1f0204f unknown_commands=0
2026-12-02 09:02:24 UTC  DONE  all conditions hold
2026-12-02 09:33:37 UTC  DONE  all conditions hold
```
