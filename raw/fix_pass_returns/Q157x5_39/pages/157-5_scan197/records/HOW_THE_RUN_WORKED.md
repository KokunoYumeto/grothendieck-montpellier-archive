# How the run worked: Q157x5_39_157-5_197

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_39_157-5_197

Page: cote 157-5, scan 197. Written by tools/done.py from out/progress.log, 2026-12-03 16:06:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| mine | 11 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 7 |
| low | 2 |
| medium | 8 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 16 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:31:28 UTC  PLACES  places=17 pictures=6 his=0 placed_by_map=30
2026-12-03 15:32:56 UTC  CROP  P01 P01_c01.jpg scan_box=660,57,920,157 size=700x269
2026-12-03 15:32:56 UTC  CROP  P02 P02_c01.jpg scan_box=801,147,947,236 size=700x427
2026-12-03 15:32:56 UTC  CROP  P03 P03_c01.jpg scan_box=713,246,1162,338 size=700x143
2026-12-03 15:32:56 UTC  CROP  P03 P03_c02.jpg scan_box=1158,228,1326,313 size=700x354
2026-12-03 15:32:57 UTC  CROP  P05 P05_c01.jpg scan_box=1336,406,1474,498 size=700x467
2026-12-03 15:32:57 UTC  CROP  P06 P06_c01.jpg scan_box=535,560,667,676 size=700x615
2026-12-03 15:32:57 UTC  CROP  P09 P09_c01.jpg scan_box=518,920,693,1012 size=700x368
2026-12-03 15:32:57 UTC  CROP  P10 P10_c01.jpg scan_box=895,895,1017,991 size=700x551
2026-12-03 15:32:58 UTC  CROP  P12 P12_c01.jpg scan_box=255,1094,756,1178 size=700x117 on=G02
2026-12-03 15:32:58 UTC  CROP  P13 P13_c01.jpg scan_box=228,1158,760,1279 size=700x159
2026-12-03 15:32:58 UTC  CROP  P15 P15_c01.jpg scan_box=955,1342,1081,1452 size=700x611
2026-12-03 15:32:58 UTC  CROP  P18 P18_c01.jpg scan_box=1243,1406,1638,1533 size=700x225
2026-12-03 15:32:59 UTC  CROP  P20 P20_c01.jpg scan_box=985,1495,1301,1614 size=700x264
2026-12-03 15:32:59 UTC  CROP  P22 P22_c01.jpg scan_box=437,1800,526,1881 size=700x637
2026-12-03 15:32:59 UTC  CROP  P29 P29_c01.jpg scan_box=1027,2139,1580,2248 size=700x138
2026-12-03 15:32:59 UTC  CROP  P30 P30_c01.jpg scan_box=509,2241,882,2345 size=700x195
2026-12-03 15:33:00 UTC  CROP  P31 P31_c01.jpg scan_box=15,522,599,1049 size=700x632 on=page.jpg
2026-12-03 15:33:00 UTC  CROP  P32 P32_c01.jpg scan_box=11,905,523,1436 size=675x700 on=page.jpg
2026-12-03 15:34:42 UTC  CROP  X01 X01_c01.jpg scan_box=1290,840,1416,948 size=700x600 on=G02
2026-12-03 15:36:48 UTC  READINGS  places=17 letters=17 seen_sha256=9d072a53db3293d5701ce5f44204f91826033e0f209ec6b5f0fd219037dfd9ac
2026-12-03 15:40:29 UTC  CROP  X02 X02_c01.jpg scan_box=563,787,1077,915 size=700x174 on=G02
2026-12-03 15:41:48 UTC  APPLY  places=17 changed=16 page_sha256=2ffc889cb33fdd42cc677441365ed143aefe88f8c544044dc557720b362cb569 answers_sha256=f6eb1470022e68ca0f5ef24a86fa631b7e9745f65017548909a8385af93b0690 unknown_commands=0
2026-12-03 15:41:48 UTC  DONE  all conditions hold
2026-12-03 16:06:13 UTC  DONE  all conditions hold
```
