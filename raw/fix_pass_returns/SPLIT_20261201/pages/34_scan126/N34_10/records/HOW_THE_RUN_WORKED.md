# How the run worked: N34_10_34_126

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run N34_10_34_126

Page: cote 34, scan 126. Written by tools/done.py from out/progress.log, 2026-12-01 18:05:59 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| SKELETON | 1 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 6 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 17:45:08 UTC  PLACES  places=9 pictures=4 his=0 placed_by_map=9
2026-12-01 17:45:38 UTC  CROP  P09 P09_c01.jpg scan_box=167,439,360,581 size=700x515
2026-12-01 17:45:39 UTC  CROP  P09 P09_c02.jpg scan_box=159,576,238,735 size=348x700
2026-12-01 17:45:39 UTC  CROP  P10 P10_c01.jpg scan_box=590,505,923,572 size=700x141
2026-12-01 17:45:40 UTC  CROP  P12 P12_c01.jpg scan_box=1498,899,1612,970 size=700x436
2026-12-01 17:45:40 UTC  CROP  P16 P16_c01.jpg scan_box=227,1247,492,1355 size=700x285
2026-12-01 17:45:41 UTC  CROP  P16 P16_c02.jpg scan_box=539,1222,739,1346 size=700x434
2026-12-01 17:45:42 UTC  CROP  P17 P17_c01.jpg scan_box=1214,1200,1312,1264 size=700x457
2026-12-01 17:45:42 UTC  CROP  P18 P18_c01.jpg scan_box=1334,1255,1577,1315 size=700x173
2026-12-01 17:45:43 UTC  CROP  P21 P21_c01.jpg scan_box=237,1468,565,1550 size=700x175
2026-12-01 17:45:43 UTC  CROP  P21 P21_c02.jpg scan_box=709,1465,872,1549 size=700x361
2026-12-01 17:45:43 UTC  CROP  P22 P22_c01.jpg scan_box=866,1412,1158,1487 size=700x180
2026-12-01 17:45:44 UTC  CROP  P27 P27_c01.jpg scan_box=989,1803,1612,1881 size=700x88
2026-12-01 17:46:15 UTC  READINGS  places=9 letters=18 seen_sha256=9a7118260bedb18f06f2e32f0fbb5a1e0bda9f098b76f2c313a8a852a78abedb
2026-12-01 17:47:02 UTC  CROP  P17 P17_c02.jpg scan_box=1061,1211,1347,1315 size=700x255
2026-12-01 17:47:03 UTC  CROP  P12 P12_c02.jpg scan_box=224,987,319,1049 size=700x457
2026-12-01 17:49:00 UTC  APPLY  places=9 changed=5 page_sha256=1102bf63b54e67e1393d3ead13ff5bee3868b5d5a23c2912b2aad63afb9512e6 answers_sha256=ace56b5e3c78df30dadff5baf3098d2d5cab5b071d7a6193566b690835a8a3b5 unknown_commands=0
2026-12-01 17:49:00 UTC  DONE  all conditions hold
2026-12-01 18:05:59 UTC  DONE  all conditions hold
```
