# How the run worked: Q64_18_64_045

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q64_18_64_045

Page: cote 64, scan 45. Written by tools/done.py from out/progress.log, 2026-12-03 17:29:01 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 4 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 7 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:18:24 UTC  PLACES  places=12 pictures=5 his=0 placed_by_map=31
2026-12-03 17:20:24 UTC  CROP  P01 P01_c01.jpg scan_box=840,128,958,207 size=700x469
2026-12-03 17:20:24 UTC  CROP  P03 P03_c01.jpg scan_box=1071,360,1435,460 size=700x192
2026-12-03 17:20:24 UTC  CROP  P04 P04_c01.jpg scan_box=589,683,1143,800 size=700x148
2026-12-03 17:20:25 UTC  CROP  P10 P10_c01.jpg scan_box=514,1038,913,1166 size=700x225
2026-12-03 17:20:25 UTC  CROP  P10 P10_c02.jpg scan_box=884,985,1317,1120 size=700x218
2026-12-03 17:20:25 UTC  CROP  P15 P15_c01.jpg scan_box=399,1377,652,1469 size=700x255
2026-12-03 17:20:25 UTC  CROP  P17 P17_c01.jpg scan_box=829,1280,1513,1492 size=700x217
2026-12-03 17:20:25 UTC  CROP  P18 P18_c01.jpg scan_box=1282,1480,1585,1598 size=700x273
2026-12-03 17:20:26 UTC  CROP  P21 P21_c01.jpg scan_box=1292,1607,1471,1711 size=700x407
2026-12-03 17:20:26 UTC  CROP  P24 P24_c01.jpg scan_box=1423,1668,1665,1777 size=700x315
2026-12-03 17:20:26 UTC  CROP  P25 P25_c01.jpg scan_box=264,1882,686,2009 size=700x211
2026-12-03 17:20:26 UTC  CROP  P27 P27_c01.jpg scan_box=1155,1893,1391,1988 size=700x282
2026-12-03 17:20:26 UTC  CROP  P28 P28_c01.jpg scan_box=870,2026,1219,2135 size=700x219
2026-12-03 17:21:50 UTC  READINGS  places=12 letters=24 seen_sha256=6f5609aa7a31bafc3667ca3631b9825b7486a5efd9b75b06a70b9ca9c0fff04d
2026-12-03 17:23:22 UTC  CROP  X01 X01_c01.jpg scan_box=906,1081,1051,1160 size=700x381 on=G03
2026-12-03 17:23:23 UTC  CROP  P17 P17_c02.jpg scan_box=1335,1332,1561,1404 size=700x223
2026-12-03 17:24:31 UTC  CROP  X02 X02_c01.jpg scan_box=1002,2140,1222,2271 size=700x417 on=G05
2026-12-03 17:28:30 UTC  APPLY  places=12 changed=10 page_sha256=ae11767baf24094478b6165f3f00d7a8187e033079601ed1073536ac9b260b65 answers_sha256=f496c487c5f7ce1b5fa99e7971e252784c87d548995a78b60e97f09868cb258f unknown_commands=0
2026-12-03 17:28:30 UTC  DONE  all conditions hold
2026-12-03 17:29:01 UTC  DONE  all conditions hold
```
