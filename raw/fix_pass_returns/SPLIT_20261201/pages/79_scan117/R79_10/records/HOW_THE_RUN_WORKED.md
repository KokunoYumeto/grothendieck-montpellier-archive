# How the run worked: R79_10_79_117

Model and effort: GPT-6.2 Sol at reasoning effort max (ChatGPT Work), run R79_10_79_117

Page: cote 79, scan 117. Written by tools/done.py from out/progress.log, 2026-12-01 18:07:48 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 2 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 17:51:23 UTC  PLACES  places=7 pictures=5 his=0 placed_by_map=7
2026-12-01 17:51:51 UTC  CROP  P04 P04_c01.jpg scan_box=786,671,869,748 size=700x649
2026-12-01 17:51:52 UTC  CROP  P06 P06_c01.jpg scan_box=1424,663,1553,731 size=700x369
2026-12-01 17:51:52 UTC  CROP  P08 P08_c01.jpg scan_box=313,1125,548,1198 size=700x217
2026-12-01 17:51:53 UTC  CROP  P08 P08_c02.jpg scan_box=663,1098,798,1171 size=700x379
2026-12-01 17:51:53 UTC  CROP  P12 P12_c01.jpg scan_box=1058,1489,1250,1591 size=700x372
2026-12-01 17:51:54 UTC  CROP  P12 P12_c02.jpg scan_box=513,1466,746,1564 size=700x294
2026-12-01 17:51:54 UTC  CROP  P13 P13_c01.jpg scan_box=1126,1852,1212,1940 size=684x700
2026-12-01 17:51:55 UTC  CROP  P14 P14_c01.jpg scan_box=471,1994,1230,2081 size=700x80
2026-12-01 17:51:56 UTC  CROP  P14 P14_c02.jpg scan_box=1375,1924,1631,2071 size=700x402
2026-12-01 17:52:20 UTC  READINGS  places=7 letters=14 seen_sha256=5a2c28322f5b4eccf90014fcf3affac21bc318add15e4996d2f41a11e3609a93
2026-12-01 17:53:26 UTC  APPLY  places=7 changed=1 page_sha256=b202eab6c0a5a1ea8ddcbd2d6b2c8fb89b358c95415b84b2396305798a77cb1a answers_sha256=2f09975f67c0d3cb3999d08e4fc45b2cd132708a1b7f8dbd8d1400af4a819ed5 unknown_commands=0
2026-12-01 17:53:26 UTC  DONE  all conditions hold
2026-12-01 18:07:48 UTC  DONE  all conditions hold
```
