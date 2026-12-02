# How the run worked: Q121_05_121_043

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q121_05_121_043

Page: cote 121, scan 43. Written by tools/done.py from out/progress.log, 2026-12-02 09:15:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 2 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 3 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:43:43 UTC  PLACES  places=9 pictures=6 his=0 placed_by_map=8
2026-12-02 08:45:54 UTC  CROP  P01 P01_c01.jpg scan_box=413,181,567,335 size=700x700
2026-12-02 08:45:54 UTC  CROP  P02 P02_c01.jpg scan_box=1079,185,1263,269 size=700x320
2026-12-02 08:45:54 UTC  CROP  P02 P02_c02.jpg scan_box=1258,376,1552,499 size=700x293
2026-12-02 08:45:55 UTC  CROP  P04 P04_c01.jpg scan_box=1162,711,1388,799 size=700x273
2026-12-02 08:45:55 UTC  CROP  P04 P04_c02.jpg scan_box=834,566,1000,632 size=700x278
2026-12-02 08:45:55 UTC  CROP  P05 P05_c01.jpg scan_box=536,1258,1005,1463 size=700x306 on=G04
2026-12-02 08:45:55 UTC  CROP  P06 P06_c01.jpg scan_box=1328,1155,1687,1357 size=700x394
2026-12-02 08:45:55 UTC  CROP  P07 P07_c01.jpg scan_box=568,1631,931,1873 size=700x467
2026-12-02 08:45:56 UTC  CROP  P07 P07_c02.jpg scan_box=598,1817,849,1943 size=700x351 on=G05
2026-12-02 08:45:56 UTC  CROP  P08 P08_c01.jpg scan_box=1034,1543,1402,1641 size=700x186
2026-12-02 08:45:56 UTC  CROP  P08 P08_c02.jpg scan_box=1137,1629,1637,1783 size=700x216
2026-12-02 08:45:56 UTC  CROP  P09 P09_c01.jpg scan_box=1341,1941,1626,2033 size=700x226
2026-12-02 08:46:54 UTC  CROP  P03 P03_c01.jpg scan_box=1087,581,1404,720 size=700x307
2026-12-02 08:46:54 UTC  CROP  P08 P08_c03.jpg scan_box=1169,1513,1351,1599 size=700x331 on=G04
2026-12-02 08:48:13 UTC  READINGS  places=9 letters=18 seen_sha256=69bd15323f0fcfa42037672cb132e44265584a3234a62818a75efa871911a68e
2026-12-02 08:51:14 UTC  CROP  P05 P05_c02.jpg scan_box=176,731,247,810 size=629x700 on=G03
2026-12-02 08:53:27 UTC  APPLY  places=9 changed=8 page_sha256=0c7f3d2afa8dc504caba84e52a83311a716a3a0c27413840f3fb5242e2217e05 answers_sha256=577f959a1394bcccfbe29fb68d1a51df8ce7132ac00ee135508c0a222bebbdd2 unknown_commands=0
2026-12-02 08:53:28 UTC  DONE  all conditions hold
2026-12-02 09:15:20 UTC  DONE  all conditions hold
```
