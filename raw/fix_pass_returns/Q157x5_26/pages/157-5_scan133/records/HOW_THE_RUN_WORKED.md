# How the run worked: Q157x5_26_157-5_133

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_26_157-5_133

Page: cote 157-5, scan 133. Written by tools/done.py from out/progress.log, 2026-12-03 15:47:50 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 26 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 28 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

26 places listed.

| by choice | places |
|---|---|
| mine | 10 |
| open | 16 |

| decided by | places |
|---|---|
| INK | 11 |
| PAGE | 6 |
| SKELETON | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 10 |
| low | 8 |
| medium | 8 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 19 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:29:37 UTC  PLACES  places=26 pictures=3 his=0 placed_by_map=63
2026-12-03 15:31:11 UTC  CROP  P02 P02_c01.jpg scan_box=1176,14,1351,56 size=700x168
2026-12-03 15:31:11 UTC  CROP  P03 P03_c01.jpg scan_box=347,38,978,201 size=700x181
2026-12-03 15:31:12 UTC  CROP  P07 P07_c01.jpg scan_box=674,26,1045,180 size=700x291
2026-12-03 15:31:12 UTC  CROP  P08 P08_c01.jpg scan_box=254,148,827,327 size=700x219
2026-12-03 15:31:12 UTC  CROP  P09 P09_c01.jpg scan_box=163,285,926,380 size=700x87
2026-12-03 15:31:12 UTC  CROP  P10 P10_c01.jpg scan_box=802,327,1045,425 size=700x282
2026-12-03 15:31:13 UTC  CROP  P11 P11_c01.jpg scan_box=1041,346,1232,429 size=700x304
2026-12-03 15:31:13 UTC  CROP  P12 P12_c01.jpg scan_box=1421,493,1558,590 size=700x496
2026-12-03 15:31:13 UTC  CROP  P14 P14_c01.jpg scan_box=366,598,798,704 size=700x172
2026-12-03 15:31:13 UTC  CROP  P16 P16_c01.jpg scan_box=1363,694,1456,807 size=576x700
2026-12-03 15:31:14 UTC  CROP  P63 P63_c01.jpg scan_box=1954,49,2559,159 size=700x127 on=G01
2026-12-03 15:32:57 UTC  CROP  P03 P03_c02.jpg scan_box=350,47,777,89 size=700x69
2026-12-03 15:32:57 UTC  CROP  P04 P04_c01.jpg scan_box=680,77,880,121 size=700x154
2026-12-03 15:32:57 UTC  CROP  P05 P05_c01.jpg scan_box=822,78,1003,121 size=700x166
2026-12-03 15:32:58 UTC  CROP  P06 P06_c01.jpg scan_box=378,119,989,163 size=700x50
2026-12-03 15:32:58 UTC  CROP  P50 P50_c01.jpg scan_box=691,886,1275,982 size=700x115 on=G02
2026-12-03 15:32:58 UTC  CROP  P51 P51_c01.jpg scan_box=680,944,968,1022 size=700x190 on=G02
2026-12-03 15:32:59 UTC  CROP  P52 P52_c01.jpg scan_box=721,1098,1281,1204 size=700x132 on=G02
2026-12-03 15:32:59 UTC  CROP  P53 P53_c01.jpg scan_box=419,1264,693,1356 size=700x235 on=G02
2026-12-03 15:32:59 UTC  CROP  P54 P54_c01.jpg scan_box=582,1377,868,1486 size=700x267
2026-12-03 15:33:00 UTC  CROP  P55 P55_c01.jpg scan_box=1305,1462,1435,1539 size=700x415
2026-12-03 15:33:00 UTC  CROP  P56 P56_c01.jpg scan_box=759,1675,907,1759 size=700x397
2026-12-03 15:33:00 UTC  CROP  P58 P58_c01.jpg scan_box=1283,1935,1444,2019 size=700x365
2026-12-03 15:33:01 UTC  CROP  P59 P59_c01.jpg scan_box=458,1995,604,2070 size=700x360
2026-12-03 15:33:01 UTC  CROP  P60 P60_c01.jpg scan_box=597,1980,791,2057 size=700x278
2026-12-03 15:33:01 UTC  CROP  P61 P61_c01.jpg scan_box=785,1976,939,2055 size=700x359
2026-12-03 15:33:02 UTC  CROP  P62 P62_c01.jpg scan_box=1079,1995,1256,2087 size=700x364
2026-12-03 15:34:16 UTC  CROP  P58 P58_c02.jpg scan_box=1364,1942,1593,2019 size=700x235
2026-12-03 15:35:04 UTC  READINGS  places=26 letters=26 seen_sha256=557b0c6275cf556a2a7b95e2d6848c62028b3958e79d57000bfc0aad5f265ead
2026-12-03 15:39:16 UTC  APPLY  places=26 changed=19 page_sha256=2a2d224630018f6b32ea088fc8f9cdeb94f01ed0965f1ccac70e458a1790da55 answers_sha256=9e8b4ecfb6cdbcd294f40dd90338ec72b1028fcdb35f320bc48c1c2ad6077eb7 unknown_commands=0
2026-12-03 15:39:16 UTC  DONE  all conditions hold
2026-12-03 15:47:50 UTC  DONE  all conditions hold
```
