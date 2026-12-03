# How the run worked: Q157x2_06_157-2_027

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_06_157-2_027

Page: cote 157-2, scan 27. Written by tools/done.py from out/progress.log, 2026-12-03 15:41:39 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| mine | 8 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 4 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 7 |
| low | 3 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:34:33 UTC  PLACES  places=15 pictures=5 his=0 placed_by_map=22
2026-12-03 15:35:33 UTC  CROP  P01 P01_c01.jpg scan_box=969,169,1238,255 size=700x224
2026-12-03 15:35:33 UTC  CROP  P03 P03_c01.jpg scan_box=952,550,1260,640 size=700x205
2026-12-03 15:35:33 UTC  CROP  P04 P04_c01.jpg scan_box=1270,674,1455,734 size=700x227
2026-12-03 15:35:34 UTC  CROP  P05 P05_c01.jpg scan_box=637,819,991,913 size=700x186
2026-12-03 15:35:34 UTC  CROP  P06 P06_c01.jpg scan_box=892,933,981,997 size=700x503
2026-12-03 15:35:34 UTC  CROP  P07 P07_c01.jpg scan_box=262,1128,643,1204 size=700x140
2026-12-03 15:35:34 UTC  CROP  P08 P08_c01.jpg scan_box=633,1119,738,1183 size=700x427
2026-12-03 15:35:35 UTC  CROP  P09 P09_c01.jpg scan_box=1054,1090,1178,1164 size=700x418
2026-12-03 15:35:35 UTC  CROP  P10 P10_c01.jpg scan_box=1518,1142,1593,1221 size=665x700
2026-12-03 15:35:35 UTC  CROP  P13 P13_c01.jpg scan_box=1292,1346,1375,1418 size=700x607
2026-12-03 15:35:35 UTC  CROP  P14 P14_c01.jpg scan_box=642,1547,846,1623 size=700x261
2026-12-03 15:35:36 UTC  CROP  P15 P15_c01.jpg scan_box=359,1717,542,1794 size=700x295
2026-12-03 15:35:36 UTC  CROP  P16 P16_c01.jpg scan_box=988,1639,1153,1769 size=700x552
2026-12-03 15:35:36 UTC  CROP  P17 P17_c01.jpg scan_box=964,1799,1068,1875 size=700x512
2026-12-03 15:35:36 UTC  CROP  P21 P21_c01.jpg scan_box=307,2287,545,2342 size=700x162
2026-12-03 15:36:36 UTC  CROP  P15 P15_c02.jpg scan_box=390,1760,559,1844 size=700x348
2026-12-03 15:37:32 UTC  READINGS  places=15 letters=15 seen_sha256=98bd000c3fa500f54c383b806d665491a8f72bb2e05d47f8cf1ff2d2ff36bbbf
2026-12-03 15:39:18 UTC  CROP  X01 X01_c01.jpg scan_box=239,1730,415,1839 size=700x434 on=G04
2026-12-03 15:39:18 UTC  CROP  P09 P09_c02.jpg scan_box=1290,1153,1477,1235 size=700x307 on=G03
2026-12-03 15:41:38 UTC  APPLY  places=15 changed=10 page_sha256=38b656e42395e577f57a9a1eb0305ff2dd031adc45a5701e63e1f32d5804794f answers_sha256=b70944c1ff667143cd52e12baaf5b8c157e162bca3b5695fdeb4dbe5d8b2b19a unknown_commands=0
2026-12-03 15:41:39 UTC  DONE  all conditions hold
```
