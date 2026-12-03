# How the run worked: Q47_01_47_007

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q47_01_47_007

Page: cote 47, scan 7. Written by tools/done.py from out/progress.log, 2026-12-03 12:29:07 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 5 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 2 |
| SENSE | 3 |
| SKELETON | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 12 |
| low | 3 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| changed, without a close-up | 1 |
| kept, on a close-up | 12 |

Changed without a close-up: P01 (none (G01 x1.00)).

## The log

```
2026-12-03 12:14:39 UTC  PLACES  places=21 pictures=5 his=0 placed_by_map=28
2026-12-03 12:16:04 UTC  CROP  P02 P02_c01.jpg scan_box=192,130,686,245 size=700x163
2026-12-03 12:16:04 UTC  CROP  P03 P03_c01.jpg scan_box=1504,232,1612,309 size=700x499
2026-12-03 12:16:05 UTC  CROP  P05 P05_c01.jpg scan_box=381,344,725,417 size=700x149
2026-12-03 12:16:05 UTC  CROP  P05 P05_c02.jpg scan_box=877,335,1184,421 size=700x196
2026-12-03 12:16:05 UTC  CROP  P06 P06_c01.jpg scan_box=372,372,969,499 size=700x149
2026-12-03 12:16:06 UTC  CROP  P07 P07_c01.jpg scan_box=780,570,1296,672 size=700x138
2026-12-03 12:16:06 UTC  CROP  P08 P08_c01.jpg scan_box=1274,633,1602,721 size=700x188
2026-12-03 12:16:07 UTC  CROP  P09 P09_c01.jpg scan_box=589,722,804,815 size=700x303
2026-12-03 12:16:07 UTC  CROP  P10 P10_c01.jpg scan_box=321,825,479,907 size=700x363
2026-12-03 12:16:07 UTC  CROP  P13 P13_c01.jpg scan_box=983,972,1124,1035 size=700x313
2026-12-03 12:16:08 UTC  CROP  P14 P14_c01.jpg scan_box=1122,974,1230,1043 size=700x447
2026-12-03 12:16:08 UTC  CROP  P16 P16_c01.jpg scan_box=795,1034,1236,1131 size=700x154
2026-12-03 12:16:09 UTC  CROP  P16 P16_c02.jpg scan_box=1219,1025,1572,1102 size=700x153
2026-12-03 12:16:09 UTC  CROP  P17 P17_c01.jpg scan_box=869,1148,968,1215 size=700x474
2026-12-03 12:16:09 UTC  CROP  P17 P17_c02.jpg scan_box=1083,1081,1613,1157 size=700x100
2026-12-03 12:16:59 UTC  CROP  P18 P18_c01.jpg scan_box=836,1268,1373,1368 size=700x130
2026-12-03 12:16:59 UTC  CROP  P19 P19_c01.jpg scan_box=578,1431,753,1517 size=700x344
2026-12-03 12:17:00 UTC  CROP  P19 P19_c02.jpg scan_box=1069,1414,1242,1487 size=700x295
2026-12-03 12:17:00 UTC  CROP  P20 P20_c01.jpg scan_box=96,1519,326,1724 size=700x624
2026-12-03 12:17:00 UTC  CROP  P21 P21_c01.jpg scan_box=1019,1474,1331,1542 size=700x153
2026-12-03 12:17:01 UTC  CROP  P22 P22_c01.jpg scan_box=498,1565,933,1646 size=700x130
2026-12-03 12:17:01 UTC  CROP  P23 P23_c01.jpg scan_box=795,1653,1083,1736 size=700x202
2026-12-03 12:17:02 UTC  CROP  P24 P24_c01.jpg scan_box=846,1810,1091,1889 size=700x226
2026-12-03 12:17:02 UTC  CROP  P24 P24_c02.jpg scan_box=1153,1792,1338,1880 size=700x333
2026-12-03 12:17:02 UTC  CROP  P27 P27_c01.jpg scan_box=375,1967,774,2059 size=700x161
2026-12-03 12:17:03 UTC  CROP  P28 P28_c01.jpg scan_box=1303,1953,1587,2040 size=700x214
2026-12-03 12:18:26 UTC  READINGS  places=21 letters=41 seen_sha256=8d3ff0c871c7f9579571836b9fbf3141ac4541dfada66ca403d583f8f7fb3c76
2026-12-03 12:20:34 UTC  CROP  P20 P20_c02.jpg scan_box=228,1492,361,1692 size=466x700
2026-12-03 12:20:34 UTC  CROP  X02 X02_c01.jpg scan_box=873,1154,971,1213 size=700x421 on=G03
2026-12-03 12:20:35 UTC  CROP  X03 X03_c01.jpg scan_box=369,1916,456,2006 size=677x700 on=G05
2026-12-03 12:25:45 UTC  APPLY  places=21 changed=11 page_sha256=4c065353d1ba2ebd41b6c1eebc3fe64c7265ecef322bac1d3348c5da332e6f39 answers_sha256=c5932b6b09c28b3e958911f28df901cac20ec85f9540a897805efb6e37940517 unknown_commands=0
2026-12-03 12:25:45 UTC  DONE  all conditions hold
2026-12-03 12:29:07 UTC  DONE  all conditions hold
```
