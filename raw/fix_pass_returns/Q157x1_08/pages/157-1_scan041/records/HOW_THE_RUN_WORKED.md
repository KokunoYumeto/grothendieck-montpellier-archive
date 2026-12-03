# How the run worked: Q157x1_08_157-1_041

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_08_157-1_041

Page: cote 157-1, scan 41. Written by tools/done.py from out/progress.log, 2026-12-03 16:20:37 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 9 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 7 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:58:54 UTC  PLACES  places=11 pictures=5 his=0 placed_by_map=22
2026-12-03 16:00:03 UTC  CROP  P01 P01_c01.jpg scan_box=616,45,792,156 size=700x441
2026-12-03 16:00:03 UTC  CROP  P03 P03_c01.jpg scan_box=1416,111,1645,198 size=700x266
2026-12-03 16:00:04 UTC  CROP  P07 P07_c01.jpg scan_box=666,684,1047,774 size=700x165
2026-12-03 16:00:04 UTC  CROP  P15 P15_c01.jpg scan_box=255,1599,625,1704 size=700x199
2026-12-03 16:00:04 UTC  CROP  P16 P16_c01.jpg scan_box=906,1527,1120,1653 size=700x412
2026-12-03 16:00:04 UTC  CROP  P17 P17_c01.jpg scan_box=1122,1546,1305,1635 size=700x340
2026-12-03 16:00:04 UTC  CROP  P18 P18_c01.jpg scan_box=417,1619,1028,1751 size=700x151
2026-12-03 16:00:05 UTC  CROP  P18 P18_c02.jpg scan_box=1012,1587,1612,1735 size=700x173
2026-12-03 16:00:05 UTC  CROP  P19 P19_c01.jpg scan_box=743,1720,850,1839 size=629x700
2026-12-03 16:00:05 UTC  CROP  P21 P21_c01.jpg scan_box=732,1893,1082,2027 size=700x268
2026-12-03 16:00:05 UTC  CROP  P21 P21_c02.jpg scan_box=1240,1880,1570,2011 size=700x278
2026-12-03 16:00:06 UTC  CROP  P23 P23_c01.jpg scan_box=3,43,416,487 size=651x700 on=page.jpg
2026-12-03 16:00:06 UTC  CROP  P27 P27_c01.jpg scan_box=23,2108,384,2360 size=700x489 on=page.jpg
2026-12-03 16:00:06 UTC  CROP  P08 P08_c01.jpg scan_box=321,818,509,890 size=700x268 on=G02
2026-12-03 16:02:53 UTC  READINGS  places=11 letters=11 seen_sha256=3d12812bdecfc5d6ed20758947b2820b6c4666f6700e8a5d332a0f37fbbe47f3
2026-12-03 16:06:34 UTC  CROP  X01 X01_c01.jpg scan_box=771,2249,889,2331 size=700x486 on=G05
2026-12-03 16:07:33 UTC  CROP  X02 X02_c01.jpg scan_box=225,247,412,326 size=700x296 on=G01
2026-12-03 16:12:53 UTC  APPLY  places=11 changed=12 page_sha256=9f12516dc76fd091594bc20838e4399c4539fb401b95002b667645c5586ef6a9 answers_sha256=b42575775ba1bc9ef80f574203e6d761a92840b320c2640c0544904dfc880499 unknown_commands=0
2026-12-03 16:12:54 UTC  DONE  all conditions hold
2026-12-03 16:20:37 UTC  DONE  all conditions hold
```
