# How the run worked: Q134x3_15_134-3_038

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x3_15_134-3_038

Page: cote 134-3, scan 38. Written by tools/done.py from out/progress.log, 2026-12-03 15:56:28 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| mine | 10 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 3 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 6 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:50:42 UTC  PLACES  places=12 pictures=9 his=0 placed_by_map=30
2026-12-03 15:51:32 UTC  CROP  P02 P02_c01.jpg scan_box=955,540,1052,604 size=700x462
2026-12-03 15:51:33 UTC  CROP  P05 P05_c01.jpg scan_box=617,822,706,881 size=700x464
2026-12-03 15:51:33 UTC  CROP  P06 P06_c01.jpg scan_box=968,1120,1093,1173 size=700x297
2026-12-03 15:51:33 UTC  CROP  P07 P07_c01.jpg scan_box=193,1221,392,1281 size=700x211
2026-12-03 15:51:33 UTC  CROP  P08 P08_c01.jpg scan_box=639,1273,711,1324 size=700x496
2026-12-03 15:51:34 UTC  CROP  P10 P10_c01.jpg scan_box=357,1534,433,1593 size=700x543
2026-12-03 15:51:34 UTC  CROP  P12 P12_c01.jpg scan_box=424,1642,497,1698 size=700x537
2026-12-03 15:51:34 UTC  CROP  P13 P13_c01.jpg scan_box=841,1646,908,1698 size=700x543
2026-12-03 15:51:34 UTC  CROP  P14 P14_c01.jpg scan_box=1086,1639,1158,1698 size=700x574
2026-12-03 15:51:35 UTC  CROP  P20 P20_c01.jpg scan_box=1446,1746,1507,1796 size=700x574
2026-12-03 15:51:35 UTC  CROP  P27 P27_c01.jpg scan_box=1517,2066,1560,2116 size=602x700
2026-12-03 15:51:35 UTC  CROP  P30 P30_c01.jpg scan_box=1212,2150,1391,2225 size=700x293
2026-12-03 15:51:35 UTC  CROP  X01 X01_c01.jpg scan_box=985,1953,1035,2014 size=574x700 on=G08
2026-12-03 15:52:59 UTC  READINGS  places=12 letters=12 seen_sha256=a09083696aaab6a44da81d7e01ea9e39499ba78474437ee21c1c209203f25ef6
2026-12-03 15:54:43 UTC  CROP  X02 X02_c01.jpg scan_box=1147,2100,1295,2191 size=700x430 on=G09
2026-12-03 15:54:44 UTC  CROP  X03 X03_c01.jpg scan_box=1324,1614,1449,1695 size=700x454 on=G07
2026-12-03 15:56:28 UTC  APPLY  places=12 changed=14 page_sha256=7ec553421b9f99d3015c26f62d08a3d013d154fc44914549fb8e67289b1b001c answers_sha256=077b4d295cff9012dc6b9199b87acd9948191fdb860cda07bc297c781672b766 unknown_commands=0
2026-12-03 15:56:28 UTC  DONE  all conditions hold
```
