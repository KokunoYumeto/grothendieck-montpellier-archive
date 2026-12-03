# How the run worked: Q157x1_17_157-1_082

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_17_157-1_082

Page: cote 157-1, scan 82. Written by tools/done.py from out/progress.log, 2026-12-03 15:22:00 UTC.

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
| mine | 12 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SENSE | 3 |
| SKELETON | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| low | 3 |
| medium | 8 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 16 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:12:36 UTC  PLACES  places=16 pictures=6 his=0 placed_by_map=32
2026-12-03 15:14:21 UTC  CROP  P01 P01_c01.jpg scan_box=773,18,863,72 size=700x420
2026-12-03 15:14:22 UTC  CROP  P05 P05_c01.jpg scan_box=242,297,368,360 size=700x350
2026-12-03 15:14:22 UTC  CROP  P06 P06_c01.jpg scan_box=642,264,1144,351 size=700x121
2026-12-03 15:14:22 UTC  CROP  P07 P07_c01.jpg scan_box=1269,261,1662,355 size=700x167
2026-12-03 15:14:22 UTC  CROP  P08 P08_c01.jpg scan_box=364,393,687,468 size=700x163
2026-12-03 15:14:23 UTC  CROP  P10 P10_c01.jpg scan_box=564,680,700,746 size=700x340
2026-12-03 15:14:23 UTC  CROP  P11 P11_c01.jpg scan_box=1322,802,1432,859 size=700x363
2026-12-03 15:14:23 UTC  CROP  P12 P12_c01.jpg scan_box=329,1008,484,1079 size=700x321
2026-12-03 15:14:23 UTC  CROP  P13 P13_c01.jpg scan_box=909,987,1252,1061 size=700x151
2026-12-03 15:14:24 UTC  CROP  P16 P16_c01.jpg scan_box=247,1188,326,1273 size=651x700
2026-12-03 15:14:24 UTC  CROP  P17 P17_c01.jpg scan_box=1066,1162,1158,1261 size=651x700
2026-12-03 15:14:24 UTC  CROP  P18 P18_c01.jpg scan_box=776,1230,1495,1326 size=700x93
2026-12-03 15:14:24 UTC  CROP  P19 P19_c01.jpg scan_box=313,1356,659,1447 size=700x184
2026-12-03 15:14:25 UTC  CROP  P20 P20_c01.jpg scan_box=870,1305,1335,1403 size=700x148
2026-12-03 15:14:25 UTC  CROP  P25 P25_c01.jpg scan_box=938,1516,1136,1595 size=700x279
2026-12-03 15:14:25 UTC  CROP  P34 P34_c01.jpg scan_box=19,1527,411,2242 size=384x700 on=G04
2026-12-03 15:14:25 UTC  CROP  P34 P34_c02.jpg scan_box=102,1143,659,1803 size=591x700 on=G04
2026-12-03 15:15:06 UTC  CROP  P25 P25_c02.jpg scan_box=977,1608,1158,1689 size=700x313
2026-12-03 15:15:06 UTC  CROP  X01 X01_c01.jpg scan_box=807,578,973,647 size=700x291 on=G02
2026-12-03 15:15:06 UTC  CROP  P29 P29_c01.jpg scan_box=266,1969,681,2066 size=700x164 on=G05
2026-12-03 15:15:06 UTC  CROP  P19 P19_c02.jpg scan_box=231,1343,479,1452 size=700x308
2026-12-03 15:17:33 UTC  READINGS  places=16 letters=16 seen_sha256=cc0f6803004923e6715431fc5e0afb4d37e4a8fc4ae675e94e0e04ae38966397
2026-12-03 15:22:00 UTC  APPLY  places=16 changed=16 page_sha256=210ff53984e2c5eb21040d0bad0419528333710e3698935542034b7da47fabf5 answers_sha256=c096a0b6919dae566fce20207d9a6b58d077829387c3d93e4da1259382c8591a unknown_commands=0
2026-12-03 15:22:00 UTC  DONE  all conditions hold
```
