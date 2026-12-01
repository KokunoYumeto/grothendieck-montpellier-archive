# How the run worked: FIXA06_43_013

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA06_43_013

Page: cote 43, scan 13. Written by tools/done.py from out/progress.log, 2026-12-01 10:39:51 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 2 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 1 |
| SKELETON | 6 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 10 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## The log

```
2026-12-01 10:30:19 UTC  PLACES  places=14 pictures=4 his=0 placed_by_map=0
2026-12-01 10:30:42 UTC  CROP  P01 P01_c01.jpg scan_box=538,83,856,218 size=700x297 on=page.jpg
2026-12-01 10:30:43 UTC  CROP  P01 P01_c02.jpg scan_box=847,95,1042,254 size=700x571 on=page.jpg
2026-12-01 10:30:43 UTC  CROP  P02 P02_c01.jpg scan_box=499,341,812,496 size=700x347 on=page.jpg
2026-12-01 10:30:43 UTC  CROP  P02 P02_c02.jpg scan_box=812,325,1113,492 size=700x388 on=page.jpg
2026-12-01 10:30:43 UTC  CROP  P06 P06_c01.jpg scan_box=671,1089,863,1192 size=700x376
2026-12-01 10:30:43 UTC  CROP  P08 P08_c01.jpg scan_box=889,1152,1328,1274 size=700x195
2026-12-01 10:30:55 UTC  CROP  P10 P10_c01.jpg scan_box=538,1475,982,1682 size=700x326 on=page.jpg
2026-12-01 10:30:55 UTC  CROP  P10 P10_c02.jpg scan_box=934,1479,1248,1634 size=700x346 on=page.jpg
2026-12-01 10:30:55 UTC  CROP  P10 P10_c03.jpg scan_box=1370,1475,1727,1642 size=700x327 on=page.jpg
2026-12-01 10:30:56 UTC  CROP  P11 P11_c01.jpg scan_box=674,1720,1125,1803 size=700x129
2026-12-01 10:30:56 UTC  CROP  P13 P13_c01.jpg scan_box=1324,1825,1604,1895 size=700x175
2026-12-01 10:30:56 UTC  CROP  P14 P14_c01.jpg scan_box=1457,1933,1599,2010 size=700x380
2026-12-01 10:31:07 UTC  CROP  P02 P02_c03.jpg scan_box=146,503,721,627 size=700x151 on=page.jpg
2026-12-01 10:31:07 UTC  CROP  P02 P02_c04.jpg scan_box=713,495,1232,631 size=700x183 on=page.jpg
2026-12-01 10:31:08 UTC  CROP  P02 P02_c05.jpg scan_box=1212,491,1700,615 size=700x178 on=page.jpg
2026-12-01 10:31:08 UTC  CROP  P02 P02_c06.jpg scan_box=293,602,923,730 size=700x142 on=page.jpg
2026-12-01 10:31:08 UTC  CROP  P02 P02_c07.jpg scan_box=930,598,1545,730 size=700x150 on=page.jpg
2026-12-01 10:31:08 UTC  CROP  P02 P02_c08.jpg scan_box=1457,587,1743,730 size=700x350 on=page.jpg
2026-12-01 10:31:29 UTC  READINGS  places=14 letters=23 seen_sha256=b8d7ff51dd39689e278a23da94bea5f669056022ba0e4686139b96a9ab3bd712
2026-12-01 10:31:45 UTC  CROP  P01 P01_c03.jpg scan_box=891,59,1141,218 size=700x445 on=page.jpg
2026-12-01 10:31:46 UTC  CROP  P08 P08_c02.jpg scan_box=1211,1167,1333,1272 size=700x602
2026-12-01 10:31:46 UTC  CROP  P11 P11_c02.jpg scan_box=904,1713,1022,1770 size=700x338
2026-12-01 10:32:13 UTC  APPLY  places=14 changed=4 page_sha256=3a0ff6666c4890f0a3bbfc4b43b8bc8c7658f095de9c6755d95009ac06bb9476 answers_sha256=c57715b60a41985e616f928a7a5c1aba5eebb5cce23f5631627e106c12c64ec3 unknown_commands=0
2026-12-01 10:32:26 UTC  DONE  all conditions hold
2026-12-01 10:39:51 UTC  DONE  all conditions hold
```
