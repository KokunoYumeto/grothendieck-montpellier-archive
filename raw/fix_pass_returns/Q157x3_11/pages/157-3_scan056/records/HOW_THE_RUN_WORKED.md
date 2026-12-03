# How the run worked: Q157x3_11_157-3_056

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_11_157-3_056

Page: cote 157-3, scan 56. Written by tools/done.py from out/progress.log, 2026-12-03 15:28:04 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SKELETON | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 5 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:17:16 UTC  PLACES  places=12 pictures=7 his=0 placed_by_map=25
2026-12-03 15:18:23 UTC  CROP  P01 P01_c01.jpg scan_box=773,66,1071,135 size=700x162
2026-12-03 15:18:23 UTC  CROP  P02 P02_c01.jpg scan_box=1309,139,1553,219 size=700x230
2026-12-03 15:18:24 UTC  CROP  P05 P05_c01.jpg scan_box=603,630,877,725 size=700x243
2026-12-03 15:18:24 UTC  CROP  P05 P05_c02.jpg scan_box=1035,628,1456,730 size=700x170
2026-12-03 15:18:24 UTC  CROP  P07 P07_c01.jpg scan_box=409,901,728,997 size=700x211
2026-12-03 15:18:24 UTC  CROP  P08 P08_c01.jpg scan_box=876,898,1066,960 size=700x228
2026-12-03 15:18:25 UTC  CROP  P10 P10_c01.jpg scan_box=1011,977,1099,1045 size=700x541
2026-12-03 15:18:25 UTC  CROP  P15 P15_c01.jpg scan_box=1388,1433,1521,1522 size=700x468
2026-12-03 15:18:25 UTC  CROP  P16 P16_c01.jpg scan_box=245,1549,386,1618 size=700x343
2026-12-03 15:18:25 UTC  CROP  P18 P18_c01.jpg scan_box=1315,1537,1437,1630 size=700x534
2026-12-03 15:18:25 UTC  CROP  P22 P22_c01.jpg scan_box=1045,1762,1320,1839 size=700x196
2026-12-03 15:18:26 UTC  CROP  P23 P23_c01.jpg scan_box=253,1871,364,1955 size=700x530
2026-12-03 15:18:26 UTC  CROP  P26 P26_c01.jpg scan_box=30,1010,388,1405 size=634x700 on=G04
2026-12-03 15:18:26 UTC  CROP  P26 P26_c02.jpg scan_box=23,1215,290,1631 size=449x700 on=G04
2026-12-03 15:20:16 UTC  CROP  P26 P26_c03.jpg scan_box=18,1328,292,1644 size=607x700 on=G04
2026-12-03 15:21:39 UTC  READINGS  places=12 letters=12 seen_sha256=d486783c77dae03fb4bd3b89a370e236997546a418737f2a0e584b07fb4fa3c9
2026-12-03 15:27:11 UTC  APPLY  places=12 changed=9 page_sha256=f6e754a16eb89d54c36e0eb136e36e5036ef5b01f8f4e7ca9c4088fd2ee63a75 answers_sha256=4cba0d8983a966334c623a3a2c50f3fc5b6c2b9cf5b8801d8088290129401eb2 unknown_commands=0
2026-12-03 15:27:11 UTC  DONE  all conditions hold
2026-12-03 15:28:04 UTC  DONE  all conditions hold
```
