# How the run worked: Q157x5_95_157-5_477

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_95_157-5_477

Page: cote 157-5, scan 477. Written by tools/done.py from out/progress.log, 2026-12-03 15:54:51 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| mine | 8 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| SKELETON | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 8 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:46:32 UTC  PLACES  places=12 pictures=3 his=0 placed_by_map=22
2026-12-03 15:47:08 UTC  CROP  P01 P01_c01.jpg scan_box=416,215,595,329 size=700x446
2026-12-03 15:47:08 UTC  CROP  P02 P02_c01.jpg scan_box=1369,174,1575,286 size=700x381
2026-12-03 15:47:08 UTC  CROP  P03 P03_c01.jpg scan_box=278,326,1136,446 size=700x98
2026-12-03 15:47:09 UTC  CROP  P04 P04_c01.jpg scan_box=439,424,591,503 size=700x364
2026-12-03 15:47:09 UTC  CROP  P05 P05_c01.jpg scan_box=1144,475,1353,584 size=700x365
2026-12-03 15:47:09 UTC  CROP  P06 P06_c01.jpg scan_box=1366,454,1669,555 size=700x233
2026-12-03 15:47:09 UTC  CROP  P07 P07_c01.jpg scan_box=276,768,592,886 size=700x261
2026-12-03 15:47:10 UTC  CROP  P09 P09_c01.jpg scan_box=552,1117,654,1256 size=514x700
2026-12-03 15:47:10 UTC  CROP  P09 P09_c02.jpg scan_box=920,1055,1509,1192 size=700x163
2026-12-03 15:47:10 UTC  CROP  P11 P11_c01.jpg scan_box=1378,1292,1661,1405 size=700x280
2026-12-03 15:47:11 UTC  CROP  P14 P14_c01.jpg scan_box=494,1679,578,1740 size=700x508
2026-12-03 15:47:11 UTC  CROP  P15 P15_c01.jpg scan_box=1120,1530,1285,1635 size=700x445
2026-12-03 15:47:11 UTC  CROP  P17 P17_c01.jpg scan_box=1227,1624,1580,1779 size=700x307
2026-12-03 15:48:32 UTC  CROP  P03 P03_c02.jpg scan_box=687,321,900,415 size=700x309
2026-12-03 15:48:32 UTC  CROP  P11 P11_c02.jpg scan_box=1477,1169,1665,1313 size=700x536 on=page.jpg
2026-12-03 15:48:43 UTC  CROP  P11 P11_c03.jpg scan_box=1489,1297,1681,1417 size=700x438 on=page.jpg
2026-12-03 15:49:18 UTC  READINGS  places=12 letters=12 seen_sha256=9c21277cf682311cca0f4c202389ba60f8586ba19d294d51ce53e8269241c557
2026-12-03 15:51:31 UTC  CROP  X01 X01_c01.jpg scan_box=792,218,972,290 size=700x280 on=G01
2026-12-03 15:54:51 UTC  APPLY  places=12 changed=12 page_sha256=608fe1e3010950e135ffa351575604daea549fef2c825a3061d6bd8f31bbd0db answers_sha256=9660dac106b2a204e000453ee2aa0a049d73faa04e23fc04a81d17352be7a2da unknown_commands=0
2026-12-03 15:54:51 UTC  DONE  all conditions hold
```
