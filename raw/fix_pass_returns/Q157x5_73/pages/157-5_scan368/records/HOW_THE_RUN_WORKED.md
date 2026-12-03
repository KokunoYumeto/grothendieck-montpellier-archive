# How the run worked: Q157x5_73_157-5_368

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_73_157-5_368

Page: cote 157-5, scan 368. Written by tools/done.py from out/progress.log, 2026-12-03 17:39:19 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 2 |
| low | 4 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:33:07 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=18
2026-12-03 17:33:56 UTC  CROP  P02 P02_c01.jpg scan_box=1362,199,1609,324 size=700x354
2026-12-03 17:33:56 UTC  CROP  P05 P05_c01.jpg scan_box=792,430,1194,529 size=700x172
2026-12-03 17:33:56 UTC  CROP  P06 P06_c01.jpg scan_box=516,813,858,1000 size=700x383
2026-12-03 17:33:56 UTC  CROP  P09 P09_c01.jpg scan_box=236,1264,452,1411 size=700x476
2026-12-03 17:33:57 UTC  CROP  P09 P09_c02.jpg scan_box=584,1159,1219,1295 size=700x150
2026-12-03 17:33:57 UTC  CROP  P10 P10_c01.jpg scan_box=1301,1244,1484,1336 size=700x352
2026-12-03 17:33:57 UTC  CROP  P12 P12_c01.jpg scan_box=1062,1551,1398,1677 size=700x262
2026-12-03 17:33:57 UTC  CROP  P14 P14_c01.jpg scan_box=264,1999,693,2151 size=700x248
2026-12-03 17:33:58 UTC  CROP  P18 P18_c01.jpg scan_box=890,2140,1326,2324 size=700x295
2026-12-03 17:33:58 UTC  CROP  P18 P18_c02.jpg scan_box=1316,2068,1667,2331 size=700x525
2026-12-03 17:35:42 UTC  READINGS  places=8 letters=8 seen_sha256=5755b83aabaa8d54f1d7877a4a502b418a2bd074db820155a249df3788ee6136
2026-12-03 17:36:52 UTC  CROP  P08 P08_c01.jpg scan_box=1444,759,1671,890 size=700x404 on=G02
2026-12-03 17:36:52 UTC  CROP  X01 X01_c01.jpg scan_box=891,1324,1079,1447 size=700x458 on=G03
2026-12-03 17:37:33 UTC  CROP  P13 P13_c01.jpg scan_box=1412,1507,1669,1684 size=700x482 on=G04
2026-12-03 17:39:19 UTC  APPLY  places=8 changed=5 page_sha256=4a6c6986c1e31e486885131dd85400b2607312afa63984ee48dd9ba1a765f56f answers_sha256=0d3e45f354a32282f2e164cb857efe008ba59d40840d3c8d7615fc2694ebe7d0 unknown_commands=0
2026-12-03 17:39:19 UTC  DONE  all conditions hold
```
