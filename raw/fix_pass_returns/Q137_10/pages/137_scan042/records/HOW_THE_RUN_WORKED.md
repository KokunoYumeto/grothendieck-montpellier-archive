# How the run worked: Q137_10_137_042

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q137_10_137_042

Page: cote 137, scan 42. Written by tools/done.py from out/progress.log, 2026-12-03 12:20:59 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 4 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 8 |
| medium | 8 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:14:59 UTC  PLACES  places=16 pictures=6 his=0 placed_by_map=17
2026-12-03 12:15:52 UTC  CROP  P01 P01_c01.jpg scan_box=644,102,934,199 size=700x234
2026-12-03 12:15:52 UTC  CROP  P02 P02_c01.jpg scan_box=778,196,863,253 size=700x469
2026-12-03 12:15:53 UTC  CROP  P04 P04_c01.jpg scan_box=982,206,1150,250 size=700x183
2026-12-03 12:15:53 UTC  CROP  P06 P06_c01.jpg scan_box=492,349,781,417 size=700x165
2026-12-03 12:15:53 UTC  CROP  P07 P07_c01.jpg scan_box=294,474,557,567 size=700x248
2026-12-03 12:15:53 UTC  CROP  P07 P07_c02.jpg scan_box=1351,437,1523,550 size=700x460
2026-12-03 12:15:53 UTC  CROP  P08 P08_c01.jpg scan_box=490,599,940,719 size=700x187
2026-12-03 12:15:53 UTC  CROP  P08 P08_c02.jpg scan_box=533,725,933,823 size=700x172
2026-12-03 12:15:54 UTC  CROP  P10 P10_c01.jpg scan_box=486,1308,579,1377 size=700x519 on=G04
2026-12-03 12:15:54 UTC  CROP  P11 P11_c01.jpg scan_box=945,1332,1251,1418 size=700x197
2026-12-03 12:15:54 UTC  CROP  P12 P12_c01.jpg scan_box=1242,1346,1500,1406 size=700x163
2026-12-03 12:15:54 UTC  CROP  P13 P13_c01.jpg scan_box=789,1425,960,1481 size=700x229
2026-12-03 12:15:54 UTC  CROP  P14 P14_c01.jpg scan_box=1297,1393,1497,1476 size=700x290
2026-12-03 12:15:54 UTC  CROP  P15 P15_c01.jpg scan_box=579,1487,972,1573 size=700x153
2026-12-03 12:15:55 UTC  CROP  P15 P15_c02.jpg scan_box=1013,1474,1499,1558 size=700x121
2026-12-03 12:15:55 UTC  CROP  P16 P16_c01.jpg scan_box=612,1638,1090,1771 size=700x195
2026-12-03 12:15:55 UTC  CROP  P16 P16_c02.jpg scan_box=708,1946,1159,2046 size=700x155
2026-12-03 12:15:55 UTC  CROP  P17 P17_c01.jpg scan_box=626,2103,935,2196 size=700x211
2026-12-03 12:15:55 UTC  CROP  P18 P18_c01.jpg scan_box=902,896,1512,1125 size=700x263 on=G03
2026-12-03 12:15:55 UTC  CROP  P18 P18_c02.jpg scan_box=904,1113,1502,1302 size=700x221 on=G03
2026-12-03 12:15:56 UTC  CROP  P19 P19_c01.jpg scan_box=48,1167,301,1371 size=700x564 on=page.jpg
2026-12-03 12:17:20 UTC  READINGS  places=16 letters=30 seen_sha256=8da0ea84ad801fe0b9d122ef4af1c4af09f1fbf42e2c355f55b5e1bf1c339f33
2026-12-03 12:20:59 UTC  APPLY  places=16 changed=11 page_sha256=5d13a1ce15c8c383278e6be2964eecb3299d62b16650c252756efdc68d83bbee answers_sha256=d76b8bb137f21069c7cbb26a4f5eb2fbdad9667bc28f0419b2f17895ac771e97 unknown_commands=0
2026-12-03 12:20:59 UTC  DONE  all conditions hold
```
