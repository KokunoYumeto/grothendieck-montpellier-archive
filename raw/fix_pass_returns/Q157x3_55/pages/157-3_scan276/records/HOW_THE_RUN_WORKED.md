# How the run worked: Q157x3_55_157-3_276

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_55_157-3_276

Page: cote 157-3, scan 276. Written by tools/done.py from out/progress.log, 2026-12-03 16:08:31 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:58:15 UTC  PLACES  places=9 pictures=5 his=0 placed_by_map=19
2026-12-03 15:59:16 UTC  CROP  P01 P01_c01.jpg scan_box=1474,70,1596,150 size=700x459
2026-12-03 15:59:16 UTC  CROP  P03 P03_c01.jpg scan_box=212,416,301,508 size=677x700
2026-12-03 15:59:17 UTC  CROP  P06 P06_c01.jpg scan_box=534,508,865,609 size=700x214
2026-12-03 15:59:17 UTC  CROP  P06 P06_c02.jpg scan_box=1407,468,1550,564 size=700x470 on=G01
2026-12-03 15:59:17 UTC  CROP  P06 P06_c03.jpg scan_box=838,586,973,672 size=700x446
2026-12-03 15:59:17 UTC  CROP  P07 P07_c01.jpg scan_box=607,970,774,1069 size=700x415
2026-12-03 15:59:17 UTC  CROP  P07 P07_c02.jpg scan_box=1032,924,1224,1030 size=700x386
2026-12-03 15:59:18 UTC  CROP  P08 P08_c01.jpg scan_box=658,1223,846,1324 size=700x376
2026-12-03 15:59:18 UTC  CROP  P08 P08_c02.jpg scan_box=1339,1186,1639,1269 size=700x194
2026-12-03 15:59:18 UTC  CROP  P09 P09_c01.jpg scan_box=1146,1391,1419,1497 size=700x272
2026-12-03 15:59:18 UTC  CROP  P13 P13_c01.jpg scan_box=663,2097,940,2189 size=700x232
2026-12-03 15:59:19 UTC  CROP  P16 P16_c01.jpg scan_box=381,2243,471,2339 size=656x700
2026-12-03 15:59:19 UTC  CROP  P17 P17_c01.jpg scan_box=634,2213,785,2318 size=700x487
2026-12-03 15:59:19 UTC  CROP  X01 X01_c01.jpg scan_box=886,2216,982,2284 size=700x496 on=G05
2026-12-03 16:01:20 UTC  READINGS  places=9 letters=9 seen_sha256=bf63783f74e75d14ff3ca57709e3f55b147b03674dc4a023167ccfadde1f61b6
2026-12-03 16:07:57 UTC  APPLY  places=9 changed=8 page_sha256=d50622383913b5cf9d9cc26d02a500035cfa534e456c9deaa0e06fa493f8fb73 answers_sha256=1b43b55e64a3e6bbe71136ee0cdd4a6b5b2025b7752cbf4e3413f18591f343c0 unknown_commands=0
2026-12-03 16:07:57 UTC  DONE  all conditions hold
2026-12-03 16:08:31 UTC  DONE  all conditions hold
```
