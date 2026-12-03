# How the run worked: Q29_19_29_131

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q29_19_29_131

Page: cote 29, scan 131. Written by tools/done.py from out/progress.log, 2026-12-03 15:04:11 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 28 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 29 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

28 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 6 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 5 |
| SENSE | 2 |
| SKELETON | 5 |
| STROKE | 14 |

| confidence | places |
|---|---|
| high | 20 |
| low | 3 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 16 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:53:51 UTC  PLACES  places=28 pictures=5 his=0 placed_by_map=26
2026-12-03 14:55:26 UTC  CROP  P01 P01_c01.jpg scan_box=1238,117,1486,206 size=700x251
2026-12-03 14:55:26 UTC  CROP  P02 P02_c01.jpg scan_box=1474,129,1712,210 size=700x238
2026-12-03 14:55:27 UTC  CROP  P03 P03_c01.jpg scan_box=988,214,1090,288 size=700x508
2026-12-03 14:55:27 UTC  CROP  P04 P04_c01.jpg scan_box=1282,200,1480,297 size=700x343
2026-12-03 14:55:28 UTC  CROP  P05 P05_c01.jpg scan_box=948,286,1026,352 size=700x592
2026-12-03 14:55:28 UTC  CROP  P06 P06_c01.jpg scan_box=1172,285,1258,357 size=700x586
2026-12-03 14:55:29 UTC  CROP  P09 P09_c01.jpg scan_box=265,598,571,702 size=700x238
2026-12-03 14:55:29 UTC  CROP  P09 P09_c02.jpg scan_box=562,595,854,695 size=700x240
2026-12-03 14:55:30 UTC  CROP  P11 P11_c01.jpg scan_box=259,714,462,796 size=700x283
2026-12-03 14:55:31 UTC  CROP  P13 P13_c01.jpg scan_box=908,660,1192,746 size=700x212
2026-12-03 14:55:31 UTC  CROP  P15 P15_c01.jpg scan_box=413,831,986,909 size=700x95
2026-12-03 14:55:32 UTC  CROP  P16 P16_c01.jpg scan_box=1326,825,1539,910 size=700x279
2026-12-03 14:55:32 UTC  CROP  P17 P17_c01.jpg scan_box=625,905,1170,989 size=700x108
2026-12-03 14:55:33 UTC  CROP  P18 P18_c01.jpg scan_box=390,968,492,1043 size=700x515
2026-12-03 14:55:33 UTC  CROP  P19 P19_c01.jpg scan_box=1032,1030,1274,1110 size=700x231
2026-12-03 14:55:34 UTC  CROP  P21 P21_c01.jpg scan_box=840,1174,1088,1243 size=700x195
2026-12-03 14:55:35 UTC  CROP  P22 P22_c01.jpg scan_box=967,1250,1060,1338 size=700x662
2026-12-03 14:55:35 UTC  CROP  P24 P24_c01.jpg scan_box=940,1582,1034,1668 size=700x640
2026-12-03 14:55:36 UTC  CROP  P25 P25_c01.jpg scan_box=351,1675,1078,1773 size=700x94
2026-12-03 14:55:36 UTC  CROP  P26 P26_c01.jpg scan_box=223,1804,336,1889 size=700x527
2026-12-03 14:56:32 UTC  CROP  P27 P27_c01.jpg scan_box=216,2015,311,2114 size=672x700 on=page.jpg
2026-12-03 14:56:33 UTC  CROP  P28 P28_c01.jpg scan_box=240,2007,548,2114 size=700x243 on=page.jpg
2026-12-03 14:56:34 UTC  CROP  P29 P29_c01.jpg scan_box=315,2015,489,2110 size=700x382 on=page.jpg
2026-12-03 14:56:34 UTC  CROP  P30 P30_c01.jpg scan_box=390,2007,769,2126 size=700x220 on=page.jpg
2026-12-03 14:56:35 UTC  CROP  P31 P31_c01.jpg scan_box=638,2011,993,2129 size=700x233 on=page.jpg
2026-12-03 14:56:35 UTC  CROP  P33 P33_c01.jpg scan_box=283,2003,993,2110 size=700x105 on=page.jpg
2026-12-03 14:56:36 UTC  CROP  P34 P34_c01.jpg scan_box=1221,871,1651,1317 size=675x700 on=page.jpg
2026-12-03 14:56:36 UTC  CROP  P35 P35_c01.jpg scan_box=1107,1261,1714,1640 size=700x437 on=page.jpg
2026-12-03 14:56:37 UTC  CROP  P36 P36_c01.jpg scan_box=1099,1522,1714,1834 size=700x355 on=page.jpg
2026-12-03 14:58:20 UTC  READINGS  places=28 letters=54 seen_sha256=bb1a2c251399d752e69ab0da728a20acd200660af5d5eaa41a116ea6613d6a48
2026-12-03 15:00:38 UTC  CROP  P36 P36_c02.jpg scan_box=1091,1150,1458,1248 size=700x187 on=G03
2026-12-03 15:00:38 UTC  CROP  X01 X01_c01.jpg scan_box=259,1050,358,1112 size=700x438 on=G03
2026-12-03 15:00:39 UTC  CROP  X02 X02_c01.jpg scan_box=421,1412,671,1504 size=700x258 on=G03
2026-12-03 15:04:11 UTC  APPLY  places=28 changed=14 page_sha256=0c3835056fc9246829830eabca207e6ffb0ac326f55a98ae08c0b94d017c9bad answers_sha256=8e95a1e3144e3b12a516a3b4bdc8f0188901241b46dc566b995458d12082971b unknown_commands=0
2026-12-03 15:04:11 UTC  DONE  all conditions hold
```
