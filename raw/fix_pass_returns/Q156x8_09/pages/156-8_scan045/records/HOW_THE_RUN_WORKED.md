# How the run worked: Q156x8_09_156-8_045

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x8_09_156-8_045

Page: cote 156-8, scan 45. Written by tools/done.py from out/progress.log, 2026-12-03 11:54:49 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 4 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 1 |
| SKELETON | 4 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 10 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| changed, without a close-up | 1 |
| kept, on a close-up | 9 |

Changed without a close-up: P01 (none (G01 x0.86)).

## The log

```
2026-12-03 11:46:59 UTC  PLACES  places=17 pictures=4 his=0 placed_by_map=25
2026-12-03 11:48:47 UTC  CROP  P04 P04_c01.jpg scan_box=981,185,1592,272 size=700x100
2026-12-03 11:48:47 UTC  CROP  P09 P09_c01.jpg scan_box=305,587,724,688 size=700x169
2026-12-03 11:48:47 UTC  CROP  P11 P11_c01.jpg scan_box=1384,619,1581,705 size=700x306
2026-12-03 11:48:48 UTC  CROP  P12 P12_c01.jpg scan_box=684,722,1181,831 size=700x154
2026-12-03 11:48:48 UTC  CROP  P13 P13_c01.jpg scan_box=312,863,384,939 size=663x700
2026-12-03 11:48:48 UTC  CROP  P14 P14_c01.jpg scan_box=472,804,1214,931 size=700x120
2026-12-03 11:48:48 UTC  CROP  P16 P16_c01.jpg scan_box=573,1015,936,1103 size=700x170
2026-12-03 11:48:48 UTC  CROP  P16 P16_c02.jpg scan_box=1085,961,1434,1047 size=700x172
2026-12-03 11:49:15 UTC  CROP  P17 P17_c01.jpg scan_box=749,1087,1289,1177 size=700x117
2026-12-03 11:49:16 UTC  CROP  P18 P18_c01.jpg scan_box=1313,1076,1619,1168 size=700x210
2026-12-03 11:49:16 UTC  CROP  P19 P19_c01.jpg scan_box=751,1150,1132,1225 size=700x138
2026-12-03 11:49:16 UTC  CROP  P20 P20_c01.jpg scan_box=425,1196,675,1321 size=700x350
2026-12-03 11:49:16 UTC  CROP  P21 P21_c01.jpg scan_box=777,1190,1179,1285 size=700x165
2026-12-03 11:49:16 UTC  CROP  P22 P22_c01.jpg scan_box=867,1244,1470,1389 size=700x168
2026-12-03 11:49:16 UTC  CROP  P23 P23_c01.jpg scan_box=303,1387,998,1522 size=700x136
2026-12-03 11:49:16 UTC  CROP  P23 P23_c02.jpg scan_box=717,1518,1187,1613 size=700x141
2026-12-03 11:49:17 UTC  CROP  P24 P24_c01.jpg scan_box=1322,1535,1631,1655 size=700x272
2026-12-03 11:49:17 UTC  CROP  P25 P25_c01.jpg scan_box=583,1680,1160,1798 size=700x143
2026-12-03 11:50:40 UTC  READINGS  places=17 letters=33 seen_sha256=d09ea0405a12ca4a09392dad055a449080c4ac026364ed53e2bcb6ffc97d369c
2026-12-03 11:52:05 UTC  CROP  P17 P17_c02.jpg scan_box=305,1148,840,1234 size=700x113
2026-12-03 11:52:05 UTC  CROP  P23 P23_c03.jpg scan_box=942,1552,1606,1683 size=700x138 on=G04
2026-12-03 11:52:06 UTC  CROP  P24 P24_c02.jpg scan_box=577,1693,741,1790 size=700x414 on=G04
2026-12-03 11:52:06 UTC  CROP  P25 P25_c02.jpg scan_box=940,1818,1161,1914 size=700x304
2026-12-03 11:52:06 UTC  CROP  X01 X01_c01.jpg scan_box=993,491,1076,551 size=700x506 on=G02
2026-12-03 11:54:48 UTC  APPLY  places=17 changed=9 page_sha256=2c4843a895935d3a2ff5e5427a1bd0560371fa15024404bdde75ae89edb39f90 answers_sha256=c5e29187e958045640b8d57c0befd18e80742cf972cfad3a9217ac21118e9de9 unknown_commands=0
2026-12-03 11:54:49 UTC  DONE  all conditions hold
```
