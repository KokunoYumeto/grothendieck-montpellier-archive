# How the run worked: Q157x2_54_157-2_271

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_54_157-2_271

Page: cote 157-2, scan 271. Written by tools/done.py from out/progress.log, 2026-12-03 16:00:11 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 2 |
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
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 3 |
| medium | 9 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:52:53 UTC  PLACES  places=12 pictures=5 his=0 placed_by_map=16
2026-12-03 15:54:03 UTC  CROP  P01 P01_c01.jpg scan_box=896,76,1065,144 size=700x282
2026-12-03 15:54:03 UTC  CROP  P02 P02_c01.jpg scan_box=1461,69,1591,166 size=700x522
2026-12-03 15:54:04 UTC  CROP  P03 P03_c01.jpg scan_box=1116,149,1226,218 size=700x439
2026-12-03 15:54:04 UTC  CROP  P06 P06_c01.jpg scan_box=1169,501,1572,598 size=700x168
2026-12-03 15:54:05 UTC  CROP  P07 P07_c01.jpg scan_box=218,1197,621,1273 size=700x132
2026-12-03 15:54:05 UTC  CROP  P09 P09_c01.jpg scan_box=852,1391,994,1473 size=700x404
2026-12-03 15:54:06 UTC  CROP  P10 P10_c01.jpg scan_box=556,1462,958,1580 size=700x205
2026-12-03 15:54:06 UTC  CROP  P11 P11_c01.jpg scan_box=250,1584,781,1699 size=700x152 on=G04
2026-12-03 15:54:07 UTC  CROP  P12 P12_c01.jpg scan_box=248,1927,387,2024 size=700x488 on=G04
2026-12-03 15:54:08 UTC  CROP  P14 P14_c01.jpg scan_box=346,2068,537,2141 size=700x268
2026-12-03 15:54:08 UTC  CROP  P15 P15_c01.jpg scan_box=681,2042,775,2136 size=700x700
2026-12-03 15:54:09 UTC  CROP  P16 P16_c01.jpg scan_box=427,2129,529,2222 size=700x638
2026-12-03 15:55:32 UTC  CROP  P02 P02_c02.jpg scan_box=202,150,315,231 size=700x502
2026-12-03 15:56:11 UTC  READINGS  places=12 letters=12 seen_sha256=4120979fa99fc3e4e863b73fe9b76267d863c610eb875b7388402b88dbbee9cf
2026-12-03 15:58:34 UTC  CROP  P11 P11_c02.jpg scan_box=795,1656,1338,1766 size=700x142 on=G04
2026-12-03 15:58:34 UTC  CROP  X01 X01_c01.jpg scan_box=783,1100,1254,1196 size=700x143 on=G03
2026-12-03 16:00:11 UTC  APPLY  places=12 changed=9 page_sha256=c1c353d3321a8edb04566a2ead7bbe8b44eca71c37c928c8d90f109e456d7290 answers_sha256=8512de8dc72800ba8beb1145abece3cc26199b678594306838a7e414c46f6780 unknown_commands=0
2026-12-03 16:00:11 UTC  DONE  all conditions hold
```
