# How the run worked: Q83_09_83_017

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q83_09_83_017

Page: cote 83, scan 17. Written by tools/done.py from out/progress.log, 2026-12-03 15:56:01 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 29 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 31 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

29 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 18 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 3 |
| SENSE | 2 |
| SKELETON | 9 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 17 |
| low | 5 |
| medium | 7 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 24 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:43:32 UTC  PLACES  places=29 pictures=10 his=0 placed_by_map=81
2026-12-03 15:45:00 UTC  CROP  P01 P01_c01.jpg scan_box=752,56,887,100 size=700x228 on=G01
2026-12-03 15:45:00 UTC  CROP  P03 P03_c01.jpg scan_box=1555,152,1672,209 size=700x341 on=G01
2026-12-03 15:45:00 UTC  CROP  P05 P05_c01.jpg scan_box=992,263,1667,312 size=700x51 on=G01
2026-12-03 15:45:01 UTC  CROP  P05 P05_c02.jpg scan_box=175,310,409,363 size=700x159 on=G01
2026-12-03 15:45:01 UTC  CROP  P08 P08_c01.jpg scan_box=1175,314,1646,366 size=700x77 on=G01
2026-12-03 15:45:01 UTC  CROP  P09 P09_c01.jpg scan_box=181,365,351,414 size=700x202 on=G02
2026-12-03 15:45:02 UTC  CROP  P11 P11_c01.jpg scan_box=663,357,865,420 size=700x218 on=G01
2026-12-03 15:45:02 UTC  CROP  P19 P19_c01.jpg scan_box=1292,459,1362,520 size=700x610 on=G02
2026-12-03 15:45:02 UTC  CROP  P20 P20_c01.jpg scan_box=356,514,415,568 size=700x641 on=G02
2026-12-03 15:45:02 UTC  CROP  P22 P22_c01.jpg scan_box=1155,514,1224,573 size=700x599 on=G02
2026-12-03 15:45:03 UTC  CROP  P24 P24_c01.jpg scan_box=1352,634,1429,690 size=700x509 on=G02
2026-12-03 15:45:03 UTC  CROP  P25 P25_c01.jpg scan_box=1233,674,1318,731 size=700x469 on=G02
2026-12-03 15:45:03 UTC  CROP  P34 P34_c01.jpg scan_box=1021,819,1670,889 size=700x76 on=G03
2026-12-03 15:45:03 UTC  CROP  P34 P34_c02.jpg scan_box=176,890,458,943 size=700x132 on=G03
2026-12-03 15:45:04 UTC  CROP  P36 P36_c01.jpg scan_box=935,886,987,941 size=662x700 on=G03
2026-12-03 15:45:04 UTC  CROP  P41 P41_c01.jpg scan_box=264,998,336,1047 size=700x476 on=G04
2026-12-03 15:45:04 UTC  CROP  P43 P43_c01.jpg scan_box=985,976,1261,1048 size=700x183 on=G04
2026-12-03 15:45:04 UTC  CROP  P48 P48_c01.jpg scan_box=566,1168,828,1222 size=700x144 on=G04
2026-12-03 15:45:04 UTC  CROP  P49 P49_c01.jpg scan_box=1117,1161,1457,1227 size=700x136 on=G05
2026-12-03 15:45:05 UTC  CROP  P50 P50_c01.jpg scan_box=272,1227,511,1278 size=700x149 on=G05
2026-12-03 15:45:05 UTC  CROP  P52 P52_c01.jpg scan_box=222,1271,382,1343 size=700x315 on=G05
2026-12-03 15:45:05 UTC  CROP  P53 P53_c01.jpg scan_box=553,1258,894,1336 size=700x160 on=G05
2026-12-03 15:45:06 UTC  CROP  P64 P64_c01.jpg scan_box=1266,1601,1412,1658 size=700x273 on=G07
2026-12-03 15:45:06 UTC  CROP  P66 P66_c01.jpg scan_box=1120,1651,1210,1704 size=700x412 on=G07
2026-12-03 15:45:06 UTC  CROP  P68 P68_c01.jpg scan_box=242,1746,333,1802 size=700x431 on=G07
2026-12-03 15:45:06 UTC  CROP  P73 P73_c01.jpg scan_box=1144,1857,1215,1910 size=700x523 on=G08
2026-12-03 15:45:07 UTC  CROP  P75 P75_c01.jpg scan_box=433,2058,541,2131 size=700x473 on=G09
2026-12-03 15:45:07 UTC  CROP  P76 P76_c01.jpg scan_box=854,2189,1011,2245 size=700x250 on=G10
2026-12-03 15:45:07 UTC  CROP  P77 P77_c01.jpg scan_box=1044,2186,1123,2247 size=700x541 on=G10
2026-12-03 15:45:07 UTC  CROP  P78 P78_c01.jpg scan_box=1607,2189,1666,2286 size=426x700 on=G10
2026-12-03 15:45:08 UTC  CROP  P82 P82_c01.jpg scan_box=11,1882,199,2058 size=700x655 on=page.jpg
2026-12-03 15:47:49 UTC  READINGS  places=29 letters=29 seen_sha256=47d46b907e5b31ca6467d2ff9f3fbb576acc23646c65aac49dcb0d5423e221cc
2026-12-03 15:48:30 UTC  CROP  X01 X01_c01.jpg scan_box=1275,1484,1359,1542 size=700x483 on=G06
2026-12-03 15:51:58 UTC  APPLY  places=29 changed=24 page_sha256=0d662243432334d186ff4c6671369b574c836bf29c7ae2e4eda701283753b933 answers_sha256=78c59cdabaf02f4dcded3e301d866773135c7bbb4b7130b6b096b250812ac1a7 unknown_commands=0
2026-12-03 15:51:58 UTC  DONE  all conditions hold
2026-12-03 15:56:01 UTC  DONE  all conditions hold
```
