# How the run worked: Q157x3_55_157-3_272

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_55_157-3_272

Page: cote 157-3, scan 272. Written by tools/done.py from out/progress.log, 2026-12-03 15:49:28 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| mine | 11 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SENSE | 3 |
| SKELETON | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 9 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:43:24 UTC  PLACES  places=15 pictures=5 his=0 placed_by_map=32
2026-12-03 15:44:26 UTC  CROP  P01 P01_c01.jpg scan_box=1051,97,1148,180 size=700x599
2026-12-03 15:44:26 UTC  CROP  P04 P04_c01.jpg scan_box=1322,263,1499,339 size=700x301
2026-12-03 15:44:26 UTC  CROP  P06 P06_c01.jpg scan_box=219,607,519,690 size=700x194
2026-12-03 15:44:27 UTC  CROP  P07 P07_c01.jpg scan_box=831,580,941,663 size=700x528
2026-12-03 15:44:27 UTC  CROP  P09 P09_c01.jpg scan_box=627,758,730,853 size=700x646
2026-12-03 15:44:27 UTC  CROP  P09 P09_c02.jpg scan_box=991,744,1131,829 size=700x425
2026-12-03 15:44:27 UTC  CROP  P13 P13_c01.jpg scan_box=679,1016,795,1083 size=700x404
2026-12-03 15:44:28 UTC  CROP  P14 P14_c01.jpg scan_box=365,1099,513,1200 size=700x478
2026-12-03 15:44:28 UTC  CROP  P15 P15_c01.jpg scan_box=1313,1078,1595,1184 size=700x263
2026-12-03 15:44:28 UTC  CROP  P16 P16_c01.jpg scan_box=240,1350,423,1455 size=700x402
2026-12-03 15:44:28 UTC  CROP  P21 P21_c01.jpg scan_box=775,1477,974,1585 size=700x380
2026-12-03 15:44:29 UTC  CROP  P22 P22_c01.jpg scan_box=712,1598,849,1708 size=700x562
2026-12-03 15:44:29 UTC  CROP  P24 P24_c01.jpg scan_box=1263,1506,1539,1650 size=700x365
2026-12-03 15:44:29 UTC  CROP  P28 P28_c01.jpg scan_box=899,1831,1241,1984 size=700x313
2026-12-03 15:44:29 UTC  CROP  P29 P29_c01.jpg scan_box=857,1962,1028,2063 size=700x413
2026-12-03 15:44:29 UTC  CROP  P31 P31_c01.jpg scan_box=728,2087,949,2230 size=700x453
2026-12-03 15:45:57 UTC  READINGS  places=15 letters=15 seen_sha256=6e7df64e66e7e58da2404150de660eb66c782c3012bf35e1fa3aeaa36c0abb31
2026-12-03 15:47:38 UTC  CROP  P22 P22_c02.jpg scan_box=712,1562,1049,1698 size=700x282
2026-12-03 15:49:28 UTC  APPLY  places=15 changed=13 page_sha256=688cbb9b4ce404c643c5dfc6f0ac8275a3bf1617d9cb12c91092c514ea52c4fe answers_sha256=fb051bf9e0798222d25eb6f6c2d8b01388a8e410b5406203951b661bf4e14bb5 unknown_commands=0
2026-12-03 15:49:28 UTC  DONE  all conditions hold
```
