# How the run worked: Q157x5_49_157-5_249

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_49_157-5_249

Page: cote 157-5, scan 249. Written by tools/done.py from out/progress.log, 2026-12-03 16:09:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| SKELETON | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 7 |
| low | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:02:57 UTC  PLACES  places=8 pictures=5 his=0 placed_by_map=23
2026-12-03 16:03:48 UTC  CROP  P01 P01_c01.jpg scan_box=210,101,568,200 size=700x194
2026-12-03 16:03:48 UTC  CROP  P02 P02_c01.jpg scan_box=838,169,1008,257 size=700x362
2026-12-03 16:03:49 UTC  CROP  P06 P06_c01.jpg scan_box=1289,323,1520,408 size=700x258
2026-12-03 16:03:49 UTC  CROP  P06 P06_c02.jpg scan_box=1039,364,1385,476 size=700x227
2026-12-03 16:03:49 UTC  CROP  P08 P08_c01.jpg scan_box=1288,475,1465,582 size=700x423
2026-12-03 16:03:49 UTC  CROP  P14 P14_c01.jpg scan_box=505,1574,903,1685 size=700x195
2026-12-03 16:03:49 UTC  CROP  P16 P16_c01.jpg scan_box=1140,1522,1393,1631 size=700x302
2026-12-03 16:03:50 UTC  CROP  P19 P19_c01.jpg scan_box=1265,1694,1566,1802 size=700x251
2026-12-03 16:03:50 UTC  CROP  P24 P24_c01.jpg scan_box=1458,802,1678,1197 size=390x700 on=page.jpg
2026-12-03 16:03:50 UTC  CROP  P24 P24_c02.jpg scan_box=1472,1005,1664,1176 size=700x623 on=G04
2026-12-03 16:05:21 UTC  READINGS  places=8 letters=8 seen_sha256=7b0236e942d2c74a139fbf1572e52c3a7b9f4523c763fffe527cc825ec7d2951
2026-12-03 16:08:52 UTC  APPLY  places=8 changed=7 page_sha256=03cc53c04796c56591ac325d91ee21c5e9f6d69a6bc92e67d261706e2391cc3b answers_sha256=4a5dd3b7c5527c4d7499397cab7fae61fbf00342015d8c452f07106cd7ce5ad5 unknown_commands=0
2026-12-03 16:08:52 UTC  DONE  all conditions hold
2026-12-03 16:09:20 UTC  DONE  all conditions hold
```
