# How the run worked: Q64_11_64_004

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q64_11_64_004

Page: cote 64, scan 4. Written by tools/done.py from out/progress.log, 2026-12-03 12:58:21 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 10 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 5 |
| SKELETON | 7 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 16 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 17 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:32:40 UTC  PLACES  places=23 pictures=7 his=0 placed_by_map=24
2026-12-03 12:34:04 UTC  CROP  P01 P01_c01.jpg scan_box=1443,76,1557,153 size=700x473
2026-12-03 12:34:04 UTC  CROP  P02 P02_c01.jpg scan_box=629,175,734,234 size=700x393
2026-12-03 12:34:04 UTC  CROP  P03 P03_c01.jpg scan_box=680,319,976,395 size=700x180
2026-12-03 12:34:04 UTC  CROP  P04 P04_c01.jpg scan_box=1154,320,1320,385 size=700x274
2026-12-03 12:34:05 UTC  CROP  P05 P05_c01.jpg scan_box=1427,334,1525,388 size=700x386
2026-12-03 12:34:05 UTC  CROP  P07 P07_c01.jpg scan_box=806,404,933,470 size=700x364
2026-12-03 12:34:05 UTC  CROP  P08 P08_c01.jpg scan_box=1408,386,1677,484 size=700x255
2026-12-03 12:34:05 UTC  CROP  P10 P10_c01.jpg scan_box=628,802,864,942 size=700x415
2026-12-03 12:34:05 UTC  CROP  P10 P10_c02.jpg scan_box=862,805,1230,905 size=700x190
2026-12-03 12:34:05 UTC  CROP  P11 P11_c01.jpg scan_box=1447,904,1677,970 size=700x201
2026-12-03 12:34:06 UTC  CROP  P11 P11_c02.jpg scan_box=735,969,1644,1056 size=700x67
2026-12-03 12:34:06 UTC  CROP  P11 P11_c03.jpg scan_box=1192,1041,1657,1198 size=700x236
2026-12-03 12:34:06 UTC  CROP  P12 P12_c01.jpg scan_box=1049,1222,1198,1310 size=700x413
2026-12-03 12:34:06 UTC  CROP  P13 P13_c01.jpg scan_box=679,1418,796,1495 size=700x461
2026-12-03 12:34:06 UTC  CROP  P14 P14_c01.jpg scan_box=833,1419,918,1486 size=700x552
2026-12-03 12:34:06 UTC  CROP  P15 P15_c01.jpg scan_box=841,1490,984,1574 size=700x411
2026-12-03 12:34:07 UTC  CROP  P16 P16_c01.jpg scan_box=1434,1439,1658,1536 size=700x303
2026-12-03 12:34:07 UTC  CROP  P17 P17_c01.jpg scan_box=1402,1534,1553,1639 size=700x487
2026-12-03 12:34:07 UTC  CROP  P18 P18_c01.jpg scan_box=513,1835,834,1936 size=700x220
2026-12-03 12:34:07 UTC  CROP  P20 P20_c01.jpg scan_box=726,1992,885,2082 size=700x396
2026-12-03 12:34:07 UTC  CROP  P21 P21_c01.jpg scan_box=1009,1995,1315,2064 size=700x158
2026-12-03 12:34:07 UTC  CROP  P22 P22_c01.jpg scan_box=291,2150,840,2266 size=700x148
2026-12-03 12:34:07 UTC  CROP  P23 P23_c01.jpg scan_box=795,2226,998,2305 size=700x272
2026-12-03 12:34:08 UTC  CROP  P24 P24_c01.jpg scan_box=1364,2209,1644,2285 size=700x190
2026-12-03 12:34:08 UTC  CROP  P25 P25_c01.jpg scan_box=4,599,324,1024 size=527x700 on=page.jpg
2026-12-03 12:34:08 UTC  CROP  P26 P26_c01.jpg scan_box=4,599,308,1000 size=531x700 on=page.jpg
2026-12-03 12:35:19 UTC  CROP  P11 P11_c04.jpg scan_box=1046,988,1629,1062 size=700x89
2026-12-03 12:35:52 UTC  READINGS  places=23 letters=44 seen_sha256=b562b6c0829e13a1b6500c4b1fb0771502fbbfc3e21730041f931f4e2c794f5d
2026-12-03 12:38:57 UTC  CROP  X01 X01_c01.jpg scan_box=949,155,1185,237 size=700x243 on=G01
2026-12-03 12:40:47 UTC  APPLY  places=23 changed=17 page_sha256=3ad8a450f1f7d7444ce38f1d6b0bf5086ebfb83d27cf124a28e142017997255b answers_sha256=5a07eee457f69069cb7afa72aab71005efa72493c981325097be310c4891434d unknown_commands=0
2026-12-03 12:40:48 UTC  DONE  all conditions hold
2026-12-03 12:58:21 UTC  DONE  all conditions hold
```
