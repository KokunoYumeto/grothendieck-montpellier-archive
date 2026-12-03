# How the run worked: Q57_07_57_057

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_07_57_057

Page: cote 57, scan 57. Written by tools/done.py from out/progress.log, 2026-12-03 14:39:27 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 3 |
| open | 11 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 1 |
| SKELETON | 6 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 9 |
| low | 5 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:31:03 UTC  PLACES  places=20 pictures=4 his=0 placed_by_map=29
2026-12-03 14:32:24 UTC  CROP  P05 P05_c01.jpg scan_box=1398,144,1617,256 size=700x358
2026-12-03 14:32:25 UTC  CROP  P07 P07_c01.jpg scan_box=923,223,1282,334 size=700x216
2026-12-03 14:32:25 UTC  CROP  P10 P10_c01.jpg scan_box=637,333,1391,469 size=700x126
2026-12-03 14:32:25 UTC  CROP  P13 P13_c01.jpg scan_box=1235,472,1607,542 size=700x132
2026-12-03 14:32:25 UTC  CROP  P14 P14_c01.jpg scan_box=327,523,1320,581 size=700x41
2026-12-03 14:32:25 UTC  CROP  P15 P15_c01.jpg scan_box=471,552,774,633 size=700x187
2026-12-03 14:32:25 UTC  CROP  P16 P16_c01.jpg scan_box=336,648,724,728 size=700x144
2026-12-03 14:32:26 UTC  CROP  P17 P17_c01.jpg scan_box=652,736,1085,833 size=700x157
2026-12-03 14:32:26 UTC  CROP  P19 P19_c01.jpg scan_box=348,850,455,908 size=700x379
2026-12-03 14:32:26 UTC  CROP  P20 P20_c01.jpg scan_box=838,851,973,905 size=700x280
2026-12-03 14:32:26 UTC  CROP  P21 P21_c01.jpg scan_box=371,1143,897,1221 size=700x104
2026-12-03 14:32:26 UTC  CROP  P22 P22_c01.jpg scan_box=571,1235,659,1304 size=700x549
2026-12-03 14:32:26 UTC  CROP  P24 P24_c01.jpg scan_box=405,1347,572,1430 size=700x348
2026-12-03 14:32:27 UTC  CROP  P25 P25_c01.jpg scan_box=1068,1327,1474,1413 size=700x148
2026-12-03 14:32:27 UTC  CROP  P26 P26_c01.jpg scan_box=603,1425,1183,1505 size=700x97 on=G03
2026-12-03 14:32:27 UTC  CROP  P27 P27_c01.jpg scan_box=1397,1596,1585,1683 size=700x324
2026-12-03 14:32:27 UTC  CROP  P28 P28_c01.jpg scan_box=797,1732,1014,1811 size=700x255
2026-12-03 14:32:27 UTC  CROP  P29 P29_c01.jpg scan_box=420,1826,521,1909 size=700x575
2026-12-03 14:32:27 UTC  CROP  P31 P31_c01.jpg scan_box=19,369,458,846 size=644x700 on=page.jpg
2026-12-03 14:32:28 UTC  CROP  P32 P32_c01.jpg scan_box=141,1207,595,1657 size=700x694 on=page.jpg
2026-12-03 14:32:28 UTC  CROP  P32 P32_c02.jpg scan_box=15,1477,465,2019 size=581x700 on=page.jpg
2026-12-03 14:32:56 UTC  CROP  P19 P19_c02.jpg scan_box=333,867,473,956 size=700x445
2026-12-03 14:34:55 UTC  READINGS  places=20 letters=40 seen_sha256=521c9d8e9e33b46c2feb0d9f80a54ddd583f5b2693561e28f2d733cc8e195cd1
2026-12-03 14:39:27 UTC  APPLY  places=20 changed=10 page_sha256=80139d206c884f606772605cf396ee7c63faf71b6b880faaf054f03849c0e14c answers_sha256=e8dcf865e91b56b2e918549723c4c12ba1c04def34104d9656d9b5485b1a1754 unknown_commands=0
2026-12-03 14:39:27 UTC  DONE  all conditions hold
```
