# How the run worked: Q156x1_01_156-1_004

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x1_01_156-1_004

Page: cote 156-1, scan 4. Written by tools/done.py from out/progress.log, 2026-12-03 19:30:11 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 9 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 15 |
| low | 3 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 17 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 19:09:53 UTC  PLACES  places=20 pictures=6 his=0 placed_by_map=23
2026-12-03 19:11:06 UTC  CROP  P01 P01_c01.jpg scan_box=687,31,961,143 size=700x286
2026-12-03 19:11:06 UTC  CROP  P03 P03_c01.jpg scan_box=1056,147,1169,224 size=700x477
2026-12-03 19:11:06 UTC  CROP  P04 P04_c01.jpg scan_box=851,398,965,472 size=700x454
2026-12-03 19:11:06 UTC  CROP  P05 P05_c01.jpg scan_box=1386,387,1610,475 size=700x275
2026-12-03 19:11:07 UTC  CROP  P06 P06_c01.jpg scan_box=794,503,1121,578 size=700x161
2026-12-03 19:11:07 UTC  CROP  P07 P07_c01.jpg scan_box=939,687,1313,789 size=700x191
2026-12-03 19:11:07 UTC  CROP  P08 P08_c01.jpg scan_box=1433,618,1633,683 size=700x228
2026-12-03 19:11:07 UTC  CROP  P09 P09_c01.jpg scan_box=448,790,694,877 size=700x248
2026-12-03 19:11:07 UTC  CROP  P10 P10_c01.jpg scan_box=276,957,317,1019 size=463x700
2026-12-03 19:11:07 UTC  CROP  P13 P13_c01.jpg scan_box=1409,1130,1510,1196 size=700x457
2026-12-03 19:11:08 UTC  CROP  P15 P15_c01.jpg scan_box=1480,1416,1583,1482 size=700x449
2026-12-03 19:11:08 UTC  CROP  P16 P16_c01.jpg scan_box=552,1536,848,1611 size=700x177
2026-12-03 19:11:08 UTC  CROP  P17 P17_c01.jpg scan_box=383,1611,591,1697 size=700x289
2026-12-03 19:11:08 UTC  CROP  P18 P18_c01.jpg scan_box=602,1559,786,1637 size=700x297
2026-12-03 19:11:08 UTC  CROP  P19 P19_c01.jpg scan_box=229,1836,637,1940 size=700x178
2026-12-03 19:11:08 UTC  CROP  P20 P20_c01.jpg scan_box=1192,1840,1310,1941 size=700x599
2026-12-03 19:11:08 UTC  CROP  P21 P21_c01.jpg scan_box=236,1962,575,2031 size=700x142
2026-12-03 19:11:09 UTC  CROP  P22 P22_c01.jpg scan_box=423,2003,975,2156 size=700x194
2026-12-03 19:11:09 UTC  CROP  P23 P23_c01.jpg scan_box=620,2248,1037,2335 size=700x146
2026-12-03 19:11:09 UTC  CROP  P24 P24_c01.jpg scan_box=11,1143,518,1685 size=655x700 on=page.jpg
2026-12-03 19:11:32 UTC  CROP  P22 P22_c02.jpg scan_box=1111,2005,1436,2098 size=700x200
2026-12-03 19:11:32 UTC  CROP  P24 P24_c02.jpg scan_box=0,1406,434,1784 size=700x610 on=page.jpg
2026-12-03 19:11:33 UTC  CROP  X01 X01_c01.jpg scan_box=1207,1201,1624,1308 size=700x180 on=G03
2026-12-03 19:12:27 UTC  READINGS  places=20 letters=37 seen_sha256=de5edfbc0ddaabe8502c7cca9d87e55ec171f4bb45f169f4ef58b1393568a0ab
2026-12-03 19:13:30 UTC  CROP  P14 P14_c01.jpg scan_box=1029,1218,1229,1301 size=700x290 on=G03
2026-12-03 19:15:04 UTC  APPLY  places=20 changed=17 page_sha256=6ffa5bfd97a47801e0125414ab64faf7fa08c29b1815922d2d83ed1e8589cf8d answers_sha256=0fd86da60a3b13aad8afd709f3d2c146d4954ed4ffe393cc468cc8562a69ea9c unknown_commands=0
2026-12-03 19:15:04 UTC  DONE  all conditions hold
2026-12-03 19:30:11 UTC  DONE  all conditions hold
```
