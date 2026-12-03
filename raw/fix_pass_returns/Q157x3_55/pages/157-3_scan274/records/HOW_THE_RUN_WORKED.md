# How the run worked: Q157x3_55_157-3_274

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_55_157-3_274

Page: cote 157-3, scan 274. Written by tools/done.py from out/progress.log, 2026-12-03 15:55:07 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 7 |

| decided by | places |
|---|---|
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 6 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:52:34 UTC  PLACES  places=7 pictures=5 his=0 placed_by_map=22
2026-12-03 15:53:12 UTC  CROP  P02 P02_c01.jpg scan_box=629,177,962,268 size=700x191
2026-12-03 15:53:12 UTC  CROP  P03 P03_c01.jpg scan_box=557,266,686,350 size=700x456
2026-12-03 15:53:12 UTC  CROP  P05 P05_c01.jpg scan_box=1025,395,1174,480 size=700x399
2026-12-03 15:53:12 UTC  CROP  P09 P09_c01.jpg scan_box=884,802,1034,900 size=700x457
2026-12-03 15:53:13 UTC  CROP  P09 P09_c02.jpg scan_box=1464,774,1624,875 size=700x442
2026-12-03 15:53:13 UTC  CROP  P09 P09_c03.jpg scan_box=848,919,1143,1019 size=700x237
2026-12-03 15:53:13 UTC  CROP  P15 P15_c01.jpg scan_box=1399,1363,1631,1465 size=700x308
2026-12-03 15:53:13 UTC  CROP  P20 P20_c01.jpg scan_box=1034,2166,1233,2249 size=700x292
2026-12-03 15:53:14 UTC  CROP  P21 P21_c01.jpg scan_box=276,2278,593,2340 size=700x137
2026-12-03 15:53:40 UTC  READINGS  places=7 letters=7 seen_sha256=effa07b182e33935ba433ee6aa3dcc309ec2108b734e8b594365d2c2eb79b848
2026-12-03 15:54:03 UTC  CROP  P02 P02_c02.jpg scan_box=887,186,970,258 size=700x607
2026-12-03 15:54:03 UTC  CROP  P15 P15_c02.jpg scan_box=1497,1370,1620,1452 size=700x467
2026-12-03 15:55:07 UTC  APPLY  places=7 changed=7 page_sha256=8ee7aa299d5998cec19b48a104545ee10550367845a1e4fc7d372a26c4649ecf answers_sha256=1d0b53bcf420db9d60b4044b54b32770a4cadc28681a39de5dfa9e745ff605c5 unknown_commands=0
2026-12-03 15:55:07 UTC  DONE  all conditions hold
```
