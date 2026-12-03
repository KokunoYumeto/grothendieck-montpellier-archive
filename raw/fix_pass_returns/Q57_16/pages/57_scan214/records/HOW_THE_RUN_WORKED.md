# How the run worked: Q57_16_57_214

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_16_57_214

Page: cote 57, scan 214. Written by tools/done.py from out/progress.log, 2026-12-03 15:09:09 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 29 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 5 |
| open | 11 |

| decided by | places |
|---|---|
| INK | 14 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 12 |
| low | 5 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 12 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:58:11 UTC  PLACES  places=23 pictures=6 his=0 placed_by_map=35
2026-12-03 14:59:37 UTC  CROP  P02 P02_c01.jpg scan_box=263,179,893,303 size=700x138
2026-12-03 14:59:37 UTC  CROP  P02 P02_c02.jpg scan_box=1446,242,1672,342 size=700x310
2026-12-03 14:59:37 UTC  CROP  P03 P03_c01.jpg scan_box=175,362,332,442 size=700x357
2026-12-03 14:59:38 UTC  CROP  P06 P06_c01.jpg scan_box=905,515,1178,600 size=700x218
2026-12-03 14:59:38 UTC  CROP  P09 P09_c01.jpg scan_box=604,644,727,701 size=700x324
2026-12-03 14:59:38 UTC  CROP  P10 P10_c01.jpg scan_box=151,762,338,896 size=700x502
2026-12-03 14:59:38 UTC  CROP  P11 P11_c01.jpg scan_box=1136,718,1629,874 size=700x222
2026-12-03 14:59:39 UTC  CROP  P13 P13_c01.jpg scan_box=1265,860,1419,959 size=700x450
2026-12-03 14:59:39 UTC  CROP  P14 P14_c01.jpg scan_box=799,959,1054,1055 size=700x264
2026-12-03 14:59:39 UTC  CROP  P15 P15_c01.jpg scan_box=1022,934,1220,1025 size=700x322
2026-12-03 14:59:39 UTC  CROP  P15 P15_c02.jpg scan_box=1048,1077,1490,1157 size=700x127
2026-12-03 14:59:39 UTC  CROP  P17 P17_c01.jpg scan_box=1058,1193,1327,1263 size=700x182
2026-12-03 14:59:40 UTC  CROP  P18 P18_c01.jpg scan_box=1383,1169,1627,1261 size=700x264
2026-12-03 15:00:36 UTC  CROP  P19 P19_c01.jpg scan_box=748,1267,1110,1334 size=700x130
2026-12-03 15:00:36 UTC  CROP  P19 P19_c02.jpg scan_box=1099,1254,1346,1340 size=700x244
2026-12-03 15:00:37 UTC  CROP  P22 P22_c01.jpg scan_box=686,1414,1079,1503 size=700x159
2026-12-03 15:00:37 UTC  CROP  P22 P22_c02.jpg scan_box=986,1394,1399,1472 size=700x132
2026-12-03 15:00:37 UTC  CROP  P24 P24_c01.jpg scan_box=817,1595,1142,1678 size=700x179
2026-12-03 15:00:37 UTC  CROP  P24 P24_c02.jpg scan_box=1153,1577,1487,1671 size=700x197
2026-12-03 15:00:37 UTC  CROP  P28 P28_c01.jpg scan_box=406,1758,1466,1838 size=700x53
2026-12-03 15:00:38 UTC  CROP  P30 P30_c01.jpg scan_box=1070,1864,1197,1933 size=700x380
2026-12-03 15:00:38 UTC  CROP  P31 P31_c01.jpg scan_box=1603,1847,1728,1900 size=700x297
2026-12-03 15:00:38 UTC  CROP  P32 P32_c01.jpg scan_box=1041,1958,1188,2027 size=700x329
2026-12-03 15:00:38 UTC  CROP  P35 P35_c01.jpg scan_box=1029,2044,1153,2105 size=700x344
2026-12-03 15:00:38 UTC  CROP  P36 P36_c01.jpg scan_box=286,1258,346,1332 size=568x700 on=G03
2026-12-03 15:00:39 UTC  CROP  P37 P37_c01.jpg scan_box=155,2068,330,2200 size=700x528 on=page.jpg
2026-12-03 15:01:27 UTC  CROP  P28 P28_c02.jpg scan_box=1527,1627,1744,1746 size=700x384
2026-12-03 15:01:27 UTC  CROP  P28 P28_c03.jpg scan_box=569,1760,1092,1841 size=700x108
2026-12-03 15:01:28 UTC  CROP  P31 P31_c02.jpg scan_box=1596,1872,1716,1939 size=700x391 on=G06
2026-12-03 15:02:25 UTC  READINGS  places=23 letters=44 seen_sha256=a678837a81b456c273ded7a292f4a8bc6ddd6707d6de9eeca9a2182011157cb8
2026-12-03 15:08:37 UTC  APPLY  places=23 changed=9 page_sha256=ff6e6c33119608f64b882195ad7cc37a463f9130a78b133ce711485424ea8c74 answers_sha256=c82f48c96a6d783dae149eb8ffffc857c8a97e0664792c90726abd488b98bac2 unknown_commands=0
2026-12-03 15:08:37 UTC  DONE  all conditions hold
2026-12-03 15:09:09 UTC  DONE  all conditions hold
```
