# How the run worked: Q157x3_14_157-3_071

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_14_157-3_071

Page: cote 157-3, scan 71. Written by tools/done.py from out/progress.log, 2026-12-03 16:29:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 2 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 2 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:09:27 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=27
2026-12-03 16:10:17 UTC  CROP  P07 P07_c01.jpg scan_box=1179,502,1374,570 size=700x244
2026-12-03 16:10:17 UTC  CROP  P09 P09_c01.jpg scan_box=242,897,472,968 size=700x216
2026-12-03 16:10:18 UTC  CROP  P11 P11_c01.jpg scan_box=393,1023,496,1110 size=700x591
2026-12-03 16:10:18 UTC  CROP  P14 P14_c01.jpg scan_box=625,1294,756,1379 size=700x454
2026-12-03 16:10:18 UTC  CROP  P17 P17_c01.jpg scan_box=1097,1404,1262,1482 size=700x331 on=G04
2026-12-03 16:10:18 UTC  CROP  P20 P20_c01.jpg scan_box=1211,1631,1358,1707 size=700x362
2026-12-03 16:10:18 UTC  CROP  P20 P20_c02.jpg scan_box=1395,1627,1519,1700 size=700x412
2026-12-03 16:10:19 UTC  CROP  P28 P28_c01.jpg scan_box=17,1645,306,2043 size=508x700 on=G04
2026-12-03 16:10:19 UTC  CROP  P29 P29_c01.jpg scan_box=24,1859,321,2153 size=700x693 on=G04
2026-12-03 16:10:19 UTC  CROP  P29 P29_c02.jpg scan_box=17,2066,310,2337 size=700x647 on=G04
2026-12-03 16:13:17 UTC  READINGS  places=8 letters=8 seen_sha256=1270e5f9cd3a03f2094b52d393dfe044b7781e90d53d44edb4a232cd598b798f
2026-12-03 16:15:24 UTC  CROP  P08 P08_c01.jpg scan_box=1292,733,1384,797 size=700x487
2026-12-03 16:15:25 UTC  CROP  X01 X01_c01.jpg scan_box=507,1193,806,1322 size=700x302 on=G03
2026-12-03 16:17:49 UTC  APPLY  places=8 changed=5 page_sha256=213623175b9988a6f487463b0f16630a61712c29f3554ed5d968c058355c0766 answers_sha256=a64110a402fc963599b0176a0eb98f2373b1cf9a4cb8d1fb68527eefe4667e20 unknown_commands=0
2026-12-03 16:17:49 UTC  DONE  all conditions hold
2026-12-03 16:29:00 UTC  DONE  all conditions hold
```
