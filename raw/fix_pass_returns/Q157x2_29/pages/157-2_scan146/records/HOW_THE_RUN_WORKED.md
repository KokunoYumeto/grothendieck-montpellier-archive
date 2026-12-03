# How the run worked: Q157x2_29_157-2_146

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_29_157-2_146

Page: cote 157-2, scan 146. Written by tools/done.py from out/progress.log, 2026-12-03 16:42:18 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:32:02 UTC  PLACES  places=11 pictures=5 his=0 placed_by_map=21
2026-12-03 16:33:14 UTC  CROP  P01 P01_c01.jpg scan_box=1316,211,1663,323 size=700x226
2026-12-03 16:33:15 UTC  CROP  P03 P03_c01.jpg scan_box=1324,482,1427,575 size=700x632
2026-12-03 16:33:15 UTC  CROP  P05 P05_c01.jpg scan_box=823,570,926,654 size=700x571
2026-12-03 16:33:15 UTC  CROP  P06 P06_c01.jpg scan_box=262,692,592,771 size=700x168
2026-12-03 16:33:15 UTC  CROP  P12 P12_c01.jpg scan_box=1379,1201,1659,1300 size=700x248
2026-12-03 16:33:15 UTC  CROP  P13 P13_c01.jpg scan_box=687,1364,1226,1454 size=700x117 on=G04
2026-12-03 16:33:15 UTC  CROP  P13 P13_c02.jpg scan_box=1191,1365,1642,1446 size=700x126 on=G04
2026-12-03 16:33:16 UTC  CROP  P14 P14_c01.jpg scan_box=1348,1421,1461,1481 size=700x372
2026-12-03 16:33:16 UTC  CROP  P15 P15_c01.jpg scan_box=248,1530,524,1604 size=700x188
2026-12-03 16:33:16 UTC  CROP  P18 P18_c01.jpg scan_box=563,1750,1047,1857 size=700x155
2026-12-03 16:33:16 UTC  CROP  P19 P19_c01.jpg scan_box=651,1881,1320,1977 size=700x100
2026-12-03 16:33:16 UTC  CROP  P21 P21_c01.jpg scan_box=840,2075,1073,2288 size=700x640
2026-12-03 16:34:59 UTC  CROP  P18 P18_c02.jpg scan_box=257,1869,435,1949 size=700x315
2026-12-03 16:34:59 UTC  CROP  P19 P19_c02.jpg scan_box=1325,1885,1512,1978 size=700x348
2026-12-03 16:35:33 UTC  READINGS  places=11 letters=11 seen_sha256=09489ea497176b54160854801dae23c424e0a4b1ac0e00d173299cd1d3636892
2026-12-03 16:37:17 UTC  CROP  X01 X01_c01.jpg scan_box=1267,1480,1664,1578 size=700x173 on=G04
2026-12-03 16:38:01 UTC  APPLY  places=11 changed=6 page_sha256=d09b7e629b3f7709fc3007a84f34ae78dc470cdaafa31a8f192924ef12d8825b answers_sha256=2b005f75f31d3b40c093d2458e22c23aa85796d675e6643b9ccc157fe7268fe3 unknown_commands=0
2026-12-03 16:38:01 UTC  DONE  all conditions hold
2026-12-03 16:42:18 UTC  DONE  all conditions hold
```
