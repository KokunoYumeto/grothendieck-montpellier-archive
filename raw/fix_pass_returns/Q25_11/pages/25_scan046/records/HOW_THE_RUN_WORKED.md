# How the run worked: Q25_11_25_046

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q25_11_25_046

Page: cote 25, scan 46. Written by tools/done.py from out/progress.log, 2026-12-03 16:15:00 UTC.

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
| mine | 8 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 8 |
| low | 2 |
| medium | 7 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 21 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:30:36 UTC  PLACES  places=17 pictures=7 his=0 placed_by_map=44
2026-12-03 15:31:54 UTC  CROP  P01 P01_c01.jpg scan_box=1586,22,1667,99 size=700x665 on=page.jpg
2026-12-03 15:31:54 UTC  CROP  P05 P05_c01.jpg scan_box=1326,187,1501,254 size=700x268
2026-12-03 15:31:55 UTC  CROP  P19 P19_c01.jpg scan_box=887,980,976,1038 size=700x456
2026-12-03 15:31:55 UTC  CROP  P20 P20_c01.jpg scan_box=1046,991,1384,1047 size=700x116
2026-12-03 15:31:55 UTC  CROP  P21 P21_c01.jpg scan_box=900,1044,991,1105 size=700x469
2026-12-03 15:31:55 UTC  CROP  P23 P23_c01.jpg scan_box=1325,1062,1399,1108 size=700x435
2026-12-03 15:31:55 UTC  CROP  P24 P24_c01.jpg scan_box=1186,1128,1278,1173 size=700x342
2026-12-03 15:31:56 UTC  CROP  P25 P25_c01.jpg scan_box=1278,1129,1334,1175 size=700x575
2026-12-03 15:31:56 UTC  CROP  P26 P26_c01.jpg scan_box=1332,1119,1682,1177 size=700x116
2026-12-03 15:31:56 UTC  CROP  P27 P27_c01.jpg scan_box=245,1260,335,1324 size=700x498
2026-12-03 15:31:56 UTC  CROP  P29 P29_c01.jpg scan_box=332,1233,505,1317 size=700x340
2026-12-03 15:31:57 UTC  CROP  P33 P33_c01.jpg scan_box=431,1431,528,1485 size=700x390
2026-12-03 15:31:57 UTC  CROP  P34 P34_c01.jpg scan_box=779,1426,933,1494 size=700x309
2026-12-03 15:31:57 UTC  CROP  P35 P35_c01.jpg scan_box=1060,1429,1150,1481 size=700x404
2026-12-03 15:31:57 UTC  CROP  P42 P42_c01.jpg scan_box=515,1836,583,1905 size=690x700
2026-12-03 15:31:57 UTC  CROP  P43 P43_c01.jpg scan_box=227,1902,438,1941 size=700x129
2026-12-03 15:31:58 UTC  CROP  P45 P45_c01.jpg scan_box=19,2043,122,2120 size=700x523 on=page.jpg
2026-12-03 15:31:58 UTC  CROP  X01 X01_c01.jpg scan_box=995,197,1074,252 size=700x487 on=G01
2026-12-03 15:33:01 UTC  READINGS  places=17 letters=17 seen_sha256=790215ac36e4cc443f84d58b6c26badd2424b13d928c784e37074085be04d369
2026-12-03 15:34:23 UTC  CROP  P45 P45_c02.jpg scan_box=212,1676,249,1723 size=551x700 on=G06
2026-12-03 15:36:12 UTC  CROP  X02 X02_c01.jpg scan_box=991,964,1394,1113 size=700x259 on=G04
2026-12-03 15:36:13 UTC  CROP  X03 X03_c01.jpg scan_box=1230,1166,1486,1241 size=700x205 on=G04
2026-12-03 15:36:13 UTC  CROP  X04 X04_c01.jpg scan_box=502,1241,937,1315 size=700x119 on=G05
2026-12-03 15:36:13 UTC  CROP  X05 X05_c01.jpg scan_box=321,1239,485,1323 size=700x359 on=G05
2026-12-03 15:38:16 UTC  APPLY  places=17 changed=21 page_sha256=46bf21bedb6a8a58a0e3df94dd7771188d0fa91ab28f2494ac83a66ff0c93a5d answers_sha256=ed1d401b7ffffd00eb5d3f3091c97cfa520b840be229a1c721dbddd6da2b124b unknown_commands=0
2026-12-03 15:38:17 UTC  DONE  all conditions hold
2026-12-03 16:10:40 UTC  APPLY  places=17 changed=21 page_sha256=bf00d93e1d2150da50f45aa852b28d97a8705a99ec897445981d97597abe119d answers_sha256=ed1d401b7ffffd00eb5d3f3091c97cfa520b840be229a1c721dbddd6da2b124b unknown_commands=0
2026-12-03 16:10:40 UTC  DONE  all conditions hold
2026-12-03 16:15:00 UTC  DONE  all conditions hold
```
