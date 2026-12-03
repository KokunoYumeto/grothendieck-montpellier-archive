# How the run worked: Q117_04_117_025

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q117_04_117_025

Page: cote 117, scan 25. Written by tools/done.py from out/progress.log, 2026-12-03 08:28:27 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 4 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

4 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 2 |
| low | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:08:11 UTC  PLACES  places=4 pictures=3 his=0 placed_by_map=4
2026-12-03 08:09:59 UTC  CROP  P01 P01_c01.jpg scan_box=1090,410,1265,506 size=700x384
2026-12-03 08:09:59 UTC  CROP  P01 P01_c02.jpg scan_box=883,528,962,599 size=700x629
2026-12-03 08:09:59 UTC  CROP  P01 P01_c03.jpg scan_box=637,753,716,820 size=700x594
2026-12-03 08:09:59 UTC  CROP  P02 P02_c01.jpg scan_box=1162,1186,1253,1251 size=700x500
2026-12-03 08:10:00 UTC  CROP  P03 P03_c01.jpg scan_box=1371,1861,1623,1941 size=700x222
2026-12-03 08:10:00 UTC  CROP  P04 P04_c01.jpg scan_box=217,1986,392,2090 size=700x416
2026-12-03 08:12:10 UTC  CROP  P02 P02_c02.jpg scan_box=1133,825,1306,989 size=700x664 on=page.jpg
2026-12-03 08:14:30 UTC  READINGS  places=4 letters=8 seen_sha256=8201347cd0c6836aad1d61431d717f34fa2537f52dcde2f6b4fa8f55fd3fafb1
2026-12-03 08:16:54 UTC  CROP  P02 P02_c03.jpg scan_box=1255,836,1295,895 size=475x700 on=G01
2026-12-03 08:16:55 UTC  CROP  X01 X01_c01.jpg scan_box=299,1183,727,1662 size=625x700 on=page.jpg
2026-12-03 08:21:13 UTC  CROP  X02 X02_c01.jpg scan_box=872,1433,1150,1585 size=700x383 on=G03
2026-12-03 08:24:39 UTC  CROP  X03 X03_c01.jpg scan_box=1088,1435,1150,1595 size=271x700 on=G03
2026-12-03 08:27:37 UTC  APPLY  places=4 changed=5 page_sha256=0438e66b9cf5ad26ccf21a2b47826fad9a0857c7a08000d473a1113f87a6107f answers_sha256=6c864be374da1352fc39ca3592ae4af3434518b448f2e5ca69b8fb1219f36bdc unknown_commands=0
2026-12-03 08:27:37 UTC  DONE  all conditions hold
2026-12-03 08:28:27 UTC  DONE  all conditions hold
```
