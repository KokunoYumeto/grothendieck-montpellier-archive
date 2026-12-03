# How the run worked: Q157x4_70_157-4_353

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_70_157-4_353

Page: cote 157-4, scan 353. Written by tools/done.py from out/progress.log, 2026-12-03 16:34:53 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 8 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 6 |
| low | 3 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:25:06 UTC  PLACES  places=10 pictures=4 his=0 placed_by_map=21
2026-12-03 16:26:21 UTC  CROP  P02 P02_c01.jpg scan_box=306,96,439,177 size=700x426
2026-12-03 16:26:21 UTC  CROP  P03 P03_c01.jpg scan_box=1358,179,1442,251 size=700x600
2026-12-03 16:26:21 UTC  CROP  P06 P06_c01.jpg scan_box=1125,259,1296,374 size=700x471
2026-12-03 16:26:21 UTC  CROP  P08 P08_c01.jpg scan_box=1158,409,1242,492 size=700x692
2026-12-03 16:26:22 UTC  CROP  P09 P09_c01.jpg scan_box=1228,404,1294,522 size=392x700
2026-12-03 16:26:22 UTC  CROP  P11 P11_c01.jpg scan_box=1367,566,1647,668 size=700x255
2026-12-03 16:26:22 UTC  CROP  P13 P13_c01.jpg scan_box=431,750,612,862 size=700x433
2026-12-03 16:26:22 UTC  CROP  P15 P15_c01.jpg scan_box=587,1076,759,1215 size=700x566
2026-12-03 16:26:22 UTC  CROP  P19 P19_c01.jpg scan_box=1290,1547,1544,1662 size=700x317 on=G04
2026-12-03 16:26:22 UTC  CROP  P19 P19_c02.jpg scan_box=261,1713,618,1873 size=700x314 on=G04
2026-12-03 16:26:23 UTC  CROP  P21 P21_c01.jpg scan_box=445,2072,538,2226 size=423x700
2026-12-03 16:28:45 UTC  READINGS  places=10 letters=10 seen_sha256=3fa3be2fbc506560ca71bab94294487c166eecf4fe58b55c2a6aa5def84307a3
2026-12-03 16:31:00 UTC  CROP  P09 P09_c02.jpg scan_box=1323,406,1429,494 size=700x581 on=G01
2026-12-03 16:31:00 UTC  CROP  P13 P13_c02.jpg scan_box=539,777,620,843 size=700x570 on=G02
2026-12-03 16:31:00 UTC  CROP  X01 X01_c01.jpg scan_box=925,527,1014,605 size=700x613 on=G01
2026-12-03 16:31:00 UTC  CROP  X02 X02_c01.jpg scan_box=366,1001,438,1089 size=573x700 on=G02
2026-12-03 16:31:00 UTC  CROP  X03 X03_c01.jpg scan_box=975,1043,1052,1140 size=556x700 on=G02
2026-12-03 16:31:01 UTC  CROP  X04 X04_c01.jpg scan_box=1146,1131,1261,1217 size=700x523 on=G02
2026-12-03 16:31:01 UTC  CROP  X05 X05_c01.jpg scan_box=1258,1358,1515,1498 size=700x381 on=G03
2026-12-03 16:31:01 UTC  CROP  X06 X06_c01.jpg scan_box=1299,1932,1387,2019 size=700x692 on=G04
2026-12-03 16:34:07 UTC  APPLY  places=10 changed=15 page_sha256=1b20dc1928358cce3bbebbac8a09db8c939176ecd69a663fd2759328fb518eb5 answers_sha256=b07ad07fa7d68cbda054890b98b03ff4c93316a3c9c069e1a41dc8031088e383 unknown_commands=0
2026-12-03 16:34:07 UTC  DONE  all conditions hold
2026-12-03 16:34:53 UTC  DONE  all conditions hold
```
