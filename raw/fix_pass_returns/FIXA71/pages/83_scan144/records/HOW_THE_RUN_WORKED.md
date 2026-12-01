# How the run worked: FIXA71_83_144

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA71_83_144

Page: cote 83, scan 144. Written by tools/done.py from out/progress.log, 2026-12-01 15:31:37 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 35 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 1 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 2 |
| SKELETON | 2 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 10 |
| low | 5 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 10:56:17 UTC  PLACES  places=18 pictures=5 his=0 placed_by_map=0
2026-12-01 10:56:54 UTC  CROP  P01 P01_c01.jpg scan_box=444,108,843,187 size=700x139
2026-12-01 10:56:54 UTC  CROP  P01 P01_c02.jpg scan_box=750,175,1061,260 size=700x191
2026-12-01 10:56:55 UTC  CROP  P01 P01_c03.jpg scan_box=1060,177,1293,260 size=700x249
2026-12-01 10:56:55 UTC  CROP  P02 P02_c01.jpg scan_box=143,330,419,450 size=700x304 on=page.jpg
2026-12-01 10:56:56 UTC  CROP  P03 P03_c01.jpg scan_box=972,282,1163,357 size=700x275
2026-12-01 10:56:56 UTC  CROP  P04 P04_c01.jpg scan_box=135,442,295,542 size=700x438 on=page.jpg
2026-12-01 10:56:56 UTC  CROP  P05 P05_c01.jpg scan_box=494,342,655,457 size=700x500
2026-12-01 10:56:57 UTC  CROP  P06 P06_c01.jpg scan_box=515,472,876,590 size=700x229
2026-12-01 10:56:57 UTC  CROP  P06 P06_c02.jpg scan_box=928,485,1319,580 size=700x170
2026-12-01 10:56:57 UTC  CROP  P07 P07_c01.jpg scan_box=641,912,1164,1032 size=700x161 on=page.jpg
2026-12-01 10:56:58 UTC  CROP  P07 P07_c02.jpg scan_box=569,992,909,1195 size=700x418 on=page.jpg
2026-12-01 10:57:04 UTC  CROP  P07 P07_c03.jpg scan_box=653,1191,1000,1311 size=700x242 on=page.jpg
2026-12-01 10:57:04 UTC  CROP  P08 P08_c01.jpg scan_box=91,1338,243,1439 size=700x465 on=page.jpg
2026-12-01 10:57:04 UTC  CROP  P09 P09_c01.jpg scan_box=343,1522,452,1588 size=700x424
2026-12-01 10:57:05 UTC  CROP  P10 P10_c01.jpg scan_box=589,1491,809,1574 size=700x264
2026-12-01 10:57:05 UTC  CROP  P11 P11_c01.jpg scan_box=1348,1459,1531,1538 size=700x302
2026-12-01 10:57:06 UTC  CROP  P12 P12_c01.jpg scan_box=789,1659,1079,1800 size=700x340
2026-12-01 10:57:09 UTC  CROP  P13 P13_c01.jpg scan_box=245,1817,491,1912 size=700x270
2026-12-01 10:57:09 UTC  CROP  P14 P14_c01.jpg scan_box=1338,1842,1447,1956 size=669x700
2026-12-01 10:57:10 UTC  CROP  P15 P15_c01.jpg scan_box=366,1999,477,2105 size=700x668
2026-12-01 10:57:10 UTC  CROP  P15 P15_c02.jpg scan_box=535,1984,756,2084 size=700x317
2026-12-01 10:57:10 UTC  CROP  P16 P16_c01.jpg scan_box=1153,2062,1309,2144 size=700x368
2026-12-01 10:57:41 UTC  CROP  P01 P01_c04.jpg scan_box=933,182,1142,257 size=700x251
2026-12-01 10:57:44 UTC  CROP  P02 P02_c02.jpg scan_box=294,262,546,367 size=700x292 on=page.jpg
2026-12-01 10:57:45 UTC  CROP  P04 P04_c02.jpg scan_box=51,366,518,462 size=700x144 on=page.jpg
2026-12-01 10:57:46 UTC  CROP  P17 P17_c01.jpg scan_box=1251,47,1638,223 size=700x318 on=page.jpg
2026-12-01 10:57:47 UTC  CROP  P17 P17_c02.jpg scan_box=1255,187,1650,359 size=700x305 on=page.jpg
2026-12-01 10:57:49 UTC  CROP  P18 P18_c01.jpg scan_box=3,15,478,359 size=700x507 on=page.jpg
2026-12-01 10:57:51 UTC  CROP  P18 P18_c02.jpg scan_box=7,318,454,650 size=700x520 on=page.jpg
2026-12-01 10:57:52 UTC  CROP  P18 P18_c03.jpg scan_box=11,613,446,988 size=700x603 on=page.jpg
2026-12-01 10:58:27 UTC  CROP  P01 P01_c05.jpg scan_box=411,158,694,245 size=700x215
2026-12-01 10:58:28 UTC  CROP  P04 P04_c03.jpg scan_box=300,342,510,441 size=700x330 on=G01
2026-12-01 10:58:28 UTC  CROP  P18 P18_c04.jpg scan_box=243,15,542,387 size=563x700 on=page.jpg
2026-12-01 10:58:29 UTC  CROP  P18 P18_c05.jpg scan_box=151,314,530,562 size=700x458 on=page.jpg
2026-12-01 10:58:29 UTC  CROP  P17 P17_c03.jpg scan_box=1466,251,1634,351 size=700x417 on=page.jpg
2026-12-01 10:59:29 UTC  READINGS  places=18 letters=27 seen_sha256=918c3cd8915d1503262989b665b8b0ad8834bd7c34fa622364e95947d8672c24
2026-12-01 11:00:21 UTC  CROP  P01 P01_c06.jpg scan_box=474,107,540,167 size=700x636
2026-12-01 11:00:24 UTC  CROP  P07 P07_c04.jpg scan_box=729,1095,905,1191 size=700x382 on=page.jpg
2026-12-01 11:00:29 UTC  CROP  P16 P16_c02.jpg scan_box=1151,2052,1351,2154 size=700x357
2026-12-01 11:00:35 UTC  CROP  P04 P04_c04.jpg scan_box=1338,295,1517,363 size=700x266
2026-12-01 11:00:40 UTC  CROP  P04 P04_c05.jpg scan_box=199,370,522,442 size=700x156 on=page.jpg
2026-12-01 11:02:27 UTC  APPLY  places=18 changed=6 page_sha256=34cd0e23a3603ed4f9814bd5f3530d8a8cfd42d7d8e03518dadfda4fc2822506 answers_sha256=859ce718466e3895ba727ed49592a9dcde848ada0646c4490c9f6d6bc61945bd unknown_commands=0
2026-12-01 11:04:21 UTC  DONE  all conditions hold
2026-12-01 15:31:37 UTC  DONE  all conditions hold
```
