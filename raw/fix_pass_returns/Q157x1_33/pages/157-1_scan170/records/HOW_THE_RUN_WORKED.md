# How the run worked: Q157x1_33_157-1_170

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_33_157-1_170

Page: cote 157-1, scan 170. Written by tools/done.py from out/progress.log, 2026-12-03 15:45:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 3 |
| low | 4 |
| medium | 7 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:31:07 UTC  PLACES  places=14 pictures=5 his=0 placed_by_map=18
2026-12-03 15:33:12 UTC  CROP  P01 P01_c01.jpg scan_box=744,68,886,131 size=700x311
2026-12-03 15:33:12 UTC  CROP  P02 P02_c01.jpg scan_box=1582,207,1650,292 size=560x700
2026-12-03 15:33:13 UTC  CROP  P03 P03_c01.jpg scan_box=541,930,1034,1043 size=700x160
2026-12-03 15:33:13 UTC  CROP  P05 P05_c01.jpg scan_box=1344,1178,1664,1306 size=700x280
2026-12-03 15:33:13 UTC  CROP  P08 P08_c01.jpg scan_box=323,1455,641,1564 size=700x240 on=G03
2026-12-03 15:33:14 UTC  CROP  P09 P09_c01.jpg scan_box=463,1556,629,1633 size=700x325 on=G03
2026-12-03 15:33:14 UTC  CROP  P13 P13_c01.jpg scan_box=632,1725,1144,1839 size=700x156 on=G04
2026-12-03 15:33:14 UTC  CROP  P14 P14_c01.jpg scan_box=563,1835,708,1941 size=700x512 on=G04
2026-12-03 15:33:14 UTC  CROP  P15 P15_c01.jpg scan_box=1071,1849,1234,1923 size=700x318
2026-12-03 15:33:15 UTC  CROP  P17 P17_c01.jpg scan_box=863,1972,1000,2040 size=700x347
2026-12-03 15:33:15 UTC  CROP  P18 P18_c01.jpg scan_box=1237,1909,1355,1988 size=700x469
2026-12-03 15:33:15 UTC  CROP  P19 P19_c01.jpg scan_box=368,2259,469,2329 size=700x485
2026-12-03 15:33:16 UTC  CROP  P20 P20_c01.jpg scan_box=15,1104,339,1563 size=494x700 on=page.jpg
2026-12-03 15:33:16 UTC  CROP  P20 P20_c02.jpg scan_box=11,657,331,1172 size=435x700 on=page.jpg
2026-12-03 15:33:16 UTC  CROP  P23 P23_c01.jpg scan_box=20,1581,557,1992 size=700x536
2026-12-03 15:33:16 UTC  CROP  P23 P23_c02.jpg scan_box=6,1902,573,2335 size=700x535
2026-12-03 15:35:23 UTC  CROP  P13 P13_c02.jpg scan_box=1115,1667,1616,1814 size=700x205 on=G04
2026-12-03 15:36:11 UTC  READINGS  places=14 letters=14 seen_sha256=e1187d5c1bf3666662d0cf055908387be4654d119eba9570ad1984c10fb1e836
2026-12-03 15:38:44 UTC  CROP  X01 X01_c01.jpg scan_box=210,1784,777,1917 size=700x164 on=G03
2026-12-03 15:44:46 UTC  APPLY  places=14 changed=12 page_sha256=3b390a380a08eff90841875f1cc1e512cecb630b4254885a044c7a0a24a7df56 answers_sha256=52bdf24d0f5fc886e87efbc993cdb8bdbda9fd533e30060f35395fdbe329bd31 unknown_commands=0
2026-12-03 15:44:46 UTC  DONE  all conditions hold
2026-12-03 15:45:20 UTC  DONE  all conditions hold
```
