# How the run worked: FIXA60_83_022

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA60_83_022

Page: cote 83, scan 22. Written by tools/done.py from out/progress.log, 2026-12-01 15:43:17 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 5 |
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
| PAGE | 2 |
| SENSE | 1 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 8 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 15:10:33 UTC  PLACES  places=14 pictures=4 his=0 placed_by_map=8
2026-12-01 15:11:07 UTC  CROP  P01 P01_c01.jpg scan_box=287,62,482,209 size=700x528
2026-12-01 15:11:07 UTC  CROP  P01 P01_c02.jpg scan_box=694,60,906,191 size=700x433
2026-12-01 15:11:08 UTC  CROP  P01 P01_c03.jpg scan_box=990,71,1236,220 size=700x424
2026-12-01 15:11:09 UTC  CROP  P02 P02_c01.jpg scan_box=606,465,911,596 size=700x301
2026-12-01 15:11:10 UTC  CROP  P03 P03_c01.jpg scan_box=836,694,1267,886 size=700x312
2026-12-01 15:11:12 UTC  CROP  P04 P04_c01.jpg scan_box=372,926,579,1022 size=700x325
2026-12-01 15:11:14 UTC  CROP  P04 P04_c02.jpg scan_box=611,915,1111,1016 size=700x141
2026-12-01 15:11:15 UTC  CROP  P05 P05_c01.jpg scan_box=754,1028,908,1141 size=700x514
2026-12-01 15:11:16 UTC  CROP  P05 P05_c02.jpg scan_box=1311,1001,1496,1101 size=700x378
2026-12-01 15:11:16 UTC  CROP  P06 P06_c01.jpg scan_box=650,1184,1081,1314 size=700x211
2026-12-01 15:11:17 UTC  CROP  P07 P07_c01.jpg scan_box=1389,1382,1650,1559 size=700x475
2026-12-01 15:11:18 UTC  CROP  P08 P08_c01.jpg scan_box=767,1749,1110,1858 size=700x222
2026-12-01 15:11:20 UTC  CROP  P08 P08_c02.jpg scan_box=1082,1741,1336,1838 size=700x267
2026-12-01 15:11:23 UTC  CROP  P09 P09_c01.jpg scan_box=1423,64,1632,212 size=700x496 on=page.jpg
2026-12-01 15:11:25 UTC  CROP  P10 P10_c01.jpg scan_box=1258,448,1500,605 size=700x454 on=page.jpg
2026-12-01 15:11:26 UTC  CROP  P11 P11_c01.jpg scan_box=1363,897,1544,990 size=700x360 on=page.jpg
2026-12-01 15:11:26 UTC  CROP  P12 P12_c01.jpg scan_box=28,985,196,2084 size=107x700 on=page.jpg
2026-12-01 15:11:27 UTC  CROP  P13 P13_c01.jpg scan_box=204,1302,393,2160 size=154x700 on=page.jpg
2026-12-01 15:11:28 UTC  CROP  P14 P14_c01.jpg scan_box=420,1190,605,2176 size=131x700 on=page.jpg
2026-12-01 15:12:23 UTC  READINGS  places=14 letters=23 seen_sha256=a0d557561ceae93f07d88305d30cadc7fee4a64546ff670b7df299e91e1624fc
2026-12-01 15:12:37 UTC  CROP  P02 P02_c02.jpg scan_box=335,466,494,581 size=700x506 on=G01
2026-12-01 15:12:37 UTC  CROP  P03 P03_c02.jpg scan_box=555,603,679,714 size=700x627
2026-12-01 15:12:40 UTC  CROP  P05 P05_c03.jpg scan_box=1300,995,1514,1109 size=700x373
2026-12-01 15:12:43 UTC  CROP  P12 P12_c02.jpg scan_box=40,969,180,1202 size=421x700 on=page.jpg
2026-12-01 15:12:46 UTC  CROP  P14 P14_c02.jpg scan_box=433,1214,589,1454 size=455x700 on=page.jpg
2026-12-01 15:14:01 UTC  APPLY  places=14 changed=5 page_sha256=5e888ef4b6a5cc0cc36afbf47a14eee5485231a68b1a648a2e935c5023db5d91 answers_sha256=940224dff19a3b4b7d53780ef0f7e077bc8ffdce9af385d6d730e6a29bdf8918 unknown_commands=0
2026-12-01 15:14:02 UTC  DONE  all conditions hold
2026-12-01 15:41:08 UTC  DONE  all conditions hold
2026-12-01 15:43:17 UTC  DONE  all conditions hold
```
