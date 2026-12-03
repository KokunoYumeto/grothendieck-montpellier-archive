# How the run worked: Q29_25_29_170

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q29_25_29_170

Page: cote 29, scan 170. Written by tools/done.py from out/progress.log, 2026-12-03 12:48:54 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 6 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| SENSE | 2 |
| SKELETON | 7 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 17 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 11 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:40:27 UTC  PLACES  places=22 pictures=6 his=0 placed_by_map=28
2026-12-03 12:41:17 UTC  CROP  P03 P03_c01.jpg scan_box=274,188,412,288 size=700x507
2026-12-03 12:41:17 UTC  CROP  P04 P04_c01.jpg scan_box=1044,198,1168,278 size=700x452
2026-12-03 12:41:17 UTC  CROP  P08 P08_c01.jpg scan_box=1362,408,1617,488 size=700x220
2026-12-03 12:41:17 UTC  CROP  P09 P09_c01.jpg scan_box=853,509,1036,633 size=700x474
2026-12-03 12:41:18 UTC  CROP  P10 P10_c01.jpg scan_box=896,575,1606,686 size=700x109 on=G02
2026-12-03 12:41:18 UTC  CROP  P12 P12_c01.jpg scan_box=1071,930,1222,1009 size=700x366
2026-12-03 12:41:18 UTC  CROP  P14 P14_c01.jpg scan_box=344,1054,446,1141 size=700x597
2026-12-03 12:41:18 UTC  CROP  P15 P15_c01.jpg scan_box=733,1027,1086,1116 size=700x176
2026-12-03 12:41:18 UTC  CROP  P17 P17_c01.jpg scan_box=855,1239,1145,1320 size=700x196
2026-12-03 12:41:18 UTC  CROP  P18 P18_c01.jpg scan_box=1321,1189,1567,1282 size=700x265
2026-12-03 12:41:19 UTC  CROP  P20 P20_c01.jpg scan_box=741,1335,894,1439 size=700x476
2026-12-03 12:41:19 UTC  CROP  P22 P22_c01.jpg scan_box=333,1592,716,1719 size=700x232
2026-12-03 12:41:19 UTC  CROP  P23 P23_c01.jpg scan_box=1255,1512,1620,1636 size=700x238
2026-12-03 12:41:19 UTC  CROP  P24 P24_c01.jpg scan_box=365,1732,506,1811 size=700x392
2026-12-03 12:41:19 UTC  CROP  P25 P25_c01.jpg scan_box=1092,1662,1520,1769 size=700x175
2026-12-03 12:41:19 UTC  CROP  P26 P26_c01.jpg scan_box=375,1906,494,1971 size=700x382
2026-12-03 12:41:19 UTC  CROP  P29 P29_c01.jpg scan_box=30,1296,160,2015 size=127x700 on=page.jpg
2026-12-03 12:41:20 UTC  CROP  P30 P30_c01.jpg scan_box=110,1368,247,2034 size=144x700 on=page.jpg
2026-12-03 12:41:20 UTC  CROP  P31 P31_c01.jpg scan_box=197,1273,346,2030 size=138x700 on=page.jpg
2026-12-03 12:42:32 UTC  CROP  P02 P02_c01.jpg scan_box=1130,96,1342,201 size=700x347 on=G01
2026-12-03 12:42:32 UTC  CROP  P07 P07_c01.jpg scan_box=1050,394,1368,491 size=700x214 on=G01
2026-12-03 12:42:32 UTC  CROP  P27 P27_c01.jpg scan_box=369,2075,847,2135 size=700x88 on=G06
2026-12-03 12:42:33 UTC  CROP  P06 P06_c01.jpg scan_box=397,392,737,490 size=700x202 on=G01
2026-12-03 12:43:03 UTC  READINGS  places=22 letters=43 seen_sha256=095856d478456053f0de6250616a629138e0ef3763af8ae46774335ae274e1c7
2026-12-03 12:45:04 UTC  CROP  P30 P30_c02.jpg scan_box=490,703,682,794 size=700x332 on=G02
2026-12-03 12:45:04 UTC  CROP  X01 X01_c01.jpg scan_box=304,935,453,1023 size=700x413 on=page.jpg
2026-12-03 12:45:05 UTC  CROP  X02 X02_c01.jpg scan_box=558,299,753,382 size=700x298 on=G01
2026-12-03 12:47:39 UTC  APPLY-STOPPED  out/extra.tsv, row 2: that stretch lies inside a place of out/places.tsv; decide it in its row there.
2026-12-03 12:47:52 UTC  APPLY  places=22 changed=11 page_sha256=2cfe329c64e3fd253c394974f0c5d0a40d4c51f02cd5a153e2b64458d1ff3e8f answers_sha256=0399d7884e51b45b958b1ccd6e9b1e2928f7ad2a1dbabdb8c5697cfd088a9fc4 unknown_commands=0
2026-12-03 12:47:52 UTC  DONE  all conditions hold
2026-12-03 12:48:54 UTC  DONE  all conditions hold
```
