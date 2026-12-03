# How the run worked: Q156x7_18_156-7_096

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x7_18_156-7_096

Page: cote 156-7, scan 96. Written by tools/done.py from out/progress.log, 2026-12-03 14:19:19 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 9 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| PLAIN | 1 |
| SENSE | 2 |
| SKELETON | 4 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 14 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:14:08 UTC  PLACES  places=20 pictures=4 his=0 placed_by_map=29
2026-12-03 14:15:11 UTC  CROP  P01 P01_c01.jpg scan_box=1320,168,1556,296 size=700x380
2026-12-03 14:15:11 UTC  CROP  P02 P02_c01.jpg scan_box=724,452,964,570 size=700x344
2026-12-03 14:15:11 UTC  CROP  P03 P03_c01.jpg scan_box=1187,635,1407,731 size=700x305
2026-12-03 14:15:11 UTC  CROP  P09 P09_c01.jpg scan_box=1092,973,1252,1069 size=700x420
2026-12-03 14:15:11 UTC  CROP  P11 P11_c01.jpg scan_box=1418,1055,1618,1158 size=700x360
2026-12-03 14:15:11 UTC  CROP  P12 P12_c01.jpg scan_box=327,1196,692,1325 size=700x247
2026-12-03 14:15:12 UTC  CROP  P13 P13_c01.jpg scan_box=571,1230,901,1308 size=700x165
2026-12-03 14:15:12 UTC  CROP  P14 P14_c01.jpg scan_box=1000,1178,1326,1296 size=700x253
2026-12-03 14:15:12 UTC  CROP  P14 P14_c02.jpg scan_box=1346,1151,1644,1273 size=700x287
2026-12-03 14:15:12 UTC  CROP  P16 P16_c01.jpg scan_box=1222,1279,1465,1390 size=700x320
2026-12-03 14:15:12 UTC  CROP  P17 P17_c01.jpg scan_box=600,1406,752,1498 size=700x424
2026-12-03 14:15:13 UTC  CROP  P18 P18_c01.jpg scan_box=387,1489,662,1611 size=700x311
2026-12-03 14:15:13 UTC  CROP  P19 P19_c01.jpg scan_box=841,1495,1044,1566 size=700x245
2026-12-03 14:15:13 UTC  CROP  P21 P21_c01.jpg scan_box=1279,1452,1450,1541 size=700x364
2026-12-03 14:15:13 UTC  CROP  P23 P23_c01.jpg scan_box=984,1642,1363,1751 size=700x201
2026-12-03 14:15:13 UTC  CROP  P24 P24_c01.jpg scan_box=348,1781,483,1921 size=675x700
2026-12-03 14:15:13 UTC  CROP  P25 P25_c01.jpg scan_box=645,1776,902,1862 size=700x234
2026-12-03 14:15:13 UTC  CROP  P26 P26_c01.jpg scan_box=1071,1810,1286,1902 size=700x300
2026-12-03 14:15:14 UTC  CROP  P27 P27_c01.jpg scan_box=357,1967,434,2068 size=534x700
2026-12-03 14:15:14 UTC  CROP  P28 P28_c01.jpg scan_box=761,1906,1276,2001 size=700x129
2026-12-03 14:15:14 UTC  CROP  P29 P29_c01.jpg scan_box=1310,1895,1565,1981 size=700x236
2026-12-03 14:16:41 UTC  READINGS  places=20 letters=38 seen_sha256=dd41cb77ed47a92110917bd2c028cd25a09c53777ef167735c11eea7d8ee9d18
2026-12-03 14:17:49 UTC  CROP  X01 X01_c01.jpg scan_box=952,1371,1125,1469 size=700x397 on=G03
2026-12-03 14:17:49 UTC  CROP  P30 P30_c01.jpg scan_box=243,693,319,913 size=242x700 on=page.jpg
2026-12-03 14:17:49 UTC  CROP  P01 P01_c02.jpg scan_box=943,207,1191,354 size=700x415
2026-12-03 14:17:49 UTC  CROP  P02 P02_c02.jpg scan_box=1487,419,1650,527 size=700x464
2026-12-03 14:19:19 UTC  APPLY  places=20 changed=12 page_sha256=d4703da346ea3bf32effd94a1b6128647a3eee4fb3200947680dc87d3c31df8f answers_sha256=46d4c05c9d2a696b631f3613e87bf22d80c7788c607e06cda0eba6289f1a5514 unknown_commands=0
2026-12-03 14:19:19 UTC  DONE  all conditions hold
```
