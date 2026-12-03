# How the run worked: Q157x5_30_157-5_154

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_30_157-5_154

Page: cote 157-5, scan 154. Written by tools/done.py from out/progress.log, 2026-12-03 16:03:22 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 8 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| SENSE | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 7 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:53:31 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=14
2026-12-03 15:54:34 UTC  CROP  P01 P01_c01.jpg scan_box=437,104,568,181 size=700x411
2026-12-03 15:54:34 UTC  CROP  P02 P02_c01.jpg scan_box=863,66,1061,162 size=700x339
2026-12-03 15:54:35 UTC  CROP  P03 P03_c01.jpg scan_box=880,164,962,252 size=652x700
2026-12-03 15:54:35 UTC  CROP  P04 P04_c01.jpg scan_box=607,274,877,361 size=700x226
2026-12-03 15:54:35 UTC  CROP  P05 P05_c01.jpg scan_box=1074,237,1289,320 size=700x270
2026-12-03 15:54:35 UTC  CROP  P06 P06_c01.jpg scan_box=247,766,663,881 size=700x194
2026-12-03 15:54:36 UTC  CROP  P07 P07_c01.jpg scan_box=1347,960,1454,1045 size=700x556
2026-12-03 15:54:36 UTC  CROP  P09 P09_c01.jpg scan_box=849,1336,924,1428 size=571x700
2026-12-03 15:54:36 UTC  CROP  P12 P12_c01.jpg scan_box=1162,1453,1439,1562 size=700x275
2026-12-03 15:54:36 UTC  CROP  P13 P13_c01.jpg scan_box=1353,1609,1539,1701 size=700x346
2026-12-03 15:54:36 UTC  CROP  P14 P14_c01.jpg scan_box=946,1947,1366,2049 size=700x170
2026-12-03 15:56:53 UTC  READINGS  places=11 letters=11 seen_sha256=32936e6889f30cdd7750878f35dd4331c5fefc7d05c6fbe59a8b61b646f4e342
2026-12-03 16:03:22 UTC  APPLY  places=11 changed=9 page_sha256=671d786230539e454715639497063031fc86f730d728b564fbf57b02dd2787fd answers_sha256=d2408e9833c7bdccdea37e6698606bcb22d12670aa260a6bab8e1e2fbce8f49d unknown_commands=0
2026-12-03 16:03:22 UTC  DONE  all conditions hold
```
