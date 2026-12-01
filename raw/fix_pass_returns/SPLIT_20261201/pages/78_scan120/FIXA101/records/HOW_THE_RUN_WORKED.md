# How the run worked: FIXA101_78_120

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA101_78_120

Page: cote 78, scan 120. Written by tools/done.py from out/progress.log, 2026-12-01 15:43:57 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 7 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 15:16:49 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=11
2026-12-01 15:17:15 UTC  CROP  P01 P01_c01.jpg scan_box=275,56,518,150 size=700x271
2026-12-01 15:17:15 UTC  CROP  P01 P01_c02.jpg scan_box=780,47,1169,145 size=700x176
2026-12-01 15:17:15 UTC  CROP  P01 P01_c03.jpg scan_box=1387,66,1596,150 size=700x281
2026-12-01 15:17:15 UTC  CROP  P01 P01_c04.jpg scan_box=511,156,873,248 size=700x178
2026-12-01 15:17:15 UTC  CROP  P02 P02_c01.jpg scan_box=1158,289,1410,418 size=700x358
2026-12-01 15:17:15 UTC  CROP  P03 P03_c01.jpg scan_box=1523,298,1616,433 size=482x700
2026-12-01 15:17:15 UTC  CROP  P05 P05_c01.jpg scan_box=530,538,835,625 size=700x200
2026-12-01 15:17:15 UTC  CROP  P06 P06_c01.jpg scan_box=1204,520,1545,638 size=700x242
2026-12-01 15:17:15 UTC  CROP  P07 P07_c01.jpg scan_box=862,765,1151,884 size=700x288
2026-12-01 15:17:15 UTC  CROP  P08 P08_c01.jpg scan_box=1239,732,1607,886 size=700x293
2026-12-01 15:17:15 UTC  CROP  P08 P08_c02.jpg scan_box=295,888,763,1030 size=700x212
2026-12-01 15:17:15 UTC  CROP  P08 P08_c03.jpg scan_box=750,871,1224,1019 size=700x219
2026-12-01 15:17:15 UTC  CROP  P08 P08_c04.jpg scan_box=1223,885,1593,1040 size=700x293
2026-12-01 15:17:15 UTC  CROP  P09 P09_c01.jpg scan_box=302,1044,469,1129 size=700x356
2026-12-01 15:17:15 UTC  CROP  P12 P12_c01.jpg scan_box=1176,1253,1285,1335 size=700x527
2026-12-01 15:17:15 UTC  CROP  P13 P13_c01.jpg scan_box=1480,1243,1639,1333 size=700x396
2026-12-01 15:17:16 UTC  CROP  P14 P14_c01.jpg scan_box=1174,1362,1315,1439 size=700x382
2026-12-01 15:17:35 UTC  READINGS  places=11 letters=17 seen_sha256=e9c7967533692cf86307c2b3636f22bdaa7476cf412a88d49226f97ae17bcf5f
2026-12-01 15:17:53 UTC  CROP  P08 P08_c05.jpg scan_box=1338,770,1541,861 size=700x314
2026-12-01 15:17:53 UTC  CROP  P02 P02_c02.jpg scan_box=1227,300,1390,417 size=700x502
2026-12-01 15:17:53 UTC  CROP  P01 P01_c05.jpg scan_box=258,46,345,257 size=289x700
2026-12-01 15:18:28 UTC  APPLY  places=11 changed=1 page_sha256=cce9185505de14f54ae89208f6a83e392a26b10019d3709d9c52dadee78ee223 answers_sha256=be41b57a3d0b675fe1a86b02b03b0388c35902fba6a60ae006541346dee12357 unknown_commands=0
2026-12-01 15:18:28 UTC  DONE  all conditions hold
2026-12-01 15:43:57 UTC  DONE  all conditions hold
```
