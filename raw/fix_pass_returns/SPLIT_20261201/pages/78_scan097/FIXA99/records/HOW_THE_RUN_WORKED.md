# How the run worked: FIXA99_78_097

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA99_78_097

Page: cote 78, scan 97. Written by tools/done.py from out/progress.log, 2026-12-01 15:39:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 6 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 5 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 9 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 15:12:16 UTC  PLACES  places=13 pictures=5 his=0 placed_by_map=13
2026-12-01 15:12:38 UTC  CROP  P01 P01_c01.jpg scan_box=279,68,452,155 size=700x352
2026-12-01 15:12:40 UTC  CROP  P02 P02_c01.jpg scan_box=241,264,387,407 size=700x686
2026-12-01 15:12:43 UTC  CROP  P02 P02_c02.jpg scan_box=425,297,740,397 size=700x222
2026-12-01 15:12:47 UTC  CROP  P04 P04_c01.jpg scan_box=269,596,374,687 size=700x607
2026-12-01 15:12:49 UTC  CROP  P05 P05_c01.jpg scan_box=957,726,1110,798 size=700x329
2026-12-01 15:12:52 UTC  CROP  P06 P06_c01.jpg scan_box=861,882,1269,1017 size=700x232
2026-12-01 15:12:55 UTC  CROP  P07 P07_c01.jpg scan_box=387,1014,515,1125 size=700x607
2026-12-01 15:12:59 UTC  CROP  P07 P07_c02.jpg scan_box=564,1020,928,1110 size=700x173
2026-12-01 15:13:01 UTC  CROP  P08 P08_c01.jpg scan_box=1311,1141,1412,1219 size=700x541
2026-12-01 15:13:03 UTC  CROP  P09 P09_c01.jpg scan_box=298,1413,436,1546 size=700x675
2026-12-01 15:13:05 UTC  CROP  P09 P09_c02.jpg scan_box=520,1426,712,1508 size=700x299
2026-12-01 15:13:07 UTC  CROP  P09 P09_c03.jpg scan_box=870,1428,1089,1530 size=700x326
2026-12-01 15:13:08 UTC  CROP  P10 P10_c01.jpg scan_box=1447,1561,1540,1657 size=678x700
2026-12-01 15:13:09 UTC  CROP  P11 P11_c01.jpg scan_box=421,1732,689,1821 size=700x232 on=G04
2026-12-01 15:13:10 UTC  CROP  P12 P12_c01.jpg scan_box=318,1871,410,2003 size=488x700
2026-12-01 15:13:10 UTC  CROP  P12 P12_c02.jpg scan_box=541,1880,906,2010 size=700x249
2026-12-01 15:13:11 UTC  CROP  P14 P14_c01.jpg scan_box=772,2033,1223,2155 size=700x189
2026-12-01 15:13:12 UTC  CROP  P16 P16_c01.jpg scan_box=1158,2184,1283,2302 size=700x661
2026-12-01 15:13:51 UTC  READINGS  places=13 letters=21 seen_sha256=0c361ab14c6bc6f5e8f75520fdfc8d9506814b7b31b930f04bc7c4f16c2cee2c
2026-12-01 15:14:11 UTC  CROP  P01 P01_c02.jpg scan_box=741,74,1070,151 size=700x164
2026-12-01 15:14:15 UTC  CROP  P09 P09_c04.jpg scan_box=866,1452,1071,1503 size=700x174
2026-12-01 15:14:16 UTC  CROP  P14 P14_c02.jpg scan_box=780,2043,938,2099 size=700x248
2026-12-01 15:14:16 UTC  CROP  P11 P11_c02.jpg scan_box=592,1732,741,1852 size=700x564 on=page.jpg
2026-12-01 15:15:24 UTC  APPLY  places=13 changed=8 page_sha256=b71489299d69a1e106e30659dfec0a759f3613983836c587352d6f1c3d134854 answers_sha256=187ccd68a8b881c013c43bb4590f5df3e418583e531a4b15cb8bc9cf677323fe unknown_commands=0
2026-12-01 15:15:32 UTC  DONE  all conditions hold
2026-12-01 15:39:08 UTC  DONE  all conditions hold
```
