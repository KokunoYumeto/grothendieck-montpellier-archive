# How the run worked: Q157x3_69_157-3_343

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_69_157-3_343

Page: cote 157-3, scan 343. Written by tools/done.py from out/progress.log, 2026-12-03 15:48:35 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| mine | 8 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 2 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 6 |
| low | 5 |
| medium | 3 |

Flags (out/flags.tsv): 6.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:40:45 UTC  PLACES  places=14 pictures=4 his=0 placed_by_map=24
2026-12-03 15:42:36 UTC  CROP  P01 P01_c01.jpg scan_box=618,27,711,136 size=597x700 on=page.jpg
2026-12-03 15:42:37 UTC  CROP  P02 P02_c01.jpg scan_box=412,244,501,376 size=472x700
2026-12-03 15:42:37 UTC  CROP  P04 P04_c01.jpg scan_box=1205,782,1470,903 size=700x320
2026-12-03 15:42:37 UTC  CROP  P05 P05_c01.jpg scan_box=914,906,966,991 size=428x700
2026-12-03 15:42:37 UTC  CROP  P08 P08_c01.jpg scan_box=1090,1213,1541,1321 size=700x168
2026-12-03 15:42:38 UTC  CROP  P09 P09_c01.jpg scan_box=593,1355,655,1425 size=620x700
2026-12-03 15:42:38 UTC  CROP  P10 P10_c01.jpg scan_box=1436,1323,1638,1405 size=700x284
2026-12-03 15:42:38 UTC  CROP  P12 P12_c01.jpg scan_box=665,1450,800,1560 size=700x570
2026-12-03 15:42:39 UTC  CROP  P14 P14_c01.jpg scan_box=696,1600,905,1667 size=700x224
2026-12-03 15:42:39 UTC  CROP  P17 P17_c01.jpg scan_box=1215,1676,1289,1732 size=700x530
2026-12-03 15:42:39 UTC  CROP  P18 P18_c01.jpg scan_box=1341,1660,1599,1730 size=700x190
2026-12-03 15:42:40 UTC  CROP  P21 P21_c01.jpg scan_box=450,2050,528,2121 size=700x637
2026-12-03 15:42:40 UTC  CROP  P23 P23_c01.jpg scan_box=284,2228,401,2317 size=700x532
2026-12-03 15:42:40 UTC  CROP  P24 P24_c01.jpg scan_box=1404,2207,1525,2304 size=700x561
2026-12-03 15:43:48 UTC  READINGS  places=14 letters=14 seen_sha256=ba3b0f3410f37b252da6d3793a7979c0c7437fb3d302d97a438e6fe87a95c6c0
2026-12-03 15:45:39 UTC  CROP  P02 P02_c02.jpg scan_box=656,309,728,369 size=700x583
2026-12-03 15:45:40 UTC  CROP  P21 P21_c02.jpg scan_box=306,2071,552,2219 size=700x421
2026-12-03 15:45:40 UTC  CROP  P06 P06_c01.jpg scan_box=919,1020,1022,1112 size=700x625
2026-12-03 15:45:40 UTC  CROP  X01 X01_c01.jpg scan_box=1379,1767,1473,1850 size=700x618 on=G04
2026-12-03 15:47:05 UTC  CROP  P13 P13_c01.jpg scan_box=255,1615,535,1724 size=700x272
2026-12-03 15:48:35 UTC  APPLY  places=14 changed=11 page_sha256=d6391d584d25aae29e9ceba3ceb69b20b33bbbab3070bcbb393b47171f3a19ae answers_sha256=d3bfff849666e7df8cc15494891be67a532e9fd3f8336898a4c4dbe68511a06f unknown_commands=0
2026-12-03 15:48:35 UTC  DONE  all conditions hold
```
