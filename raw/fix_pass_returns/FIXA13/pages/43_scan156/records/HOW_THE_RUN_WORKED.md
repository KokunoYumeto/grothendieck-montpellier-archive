# How the run worked: FIXA13_43_156

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA13_43_156

Page: cote 43, scan 156. Written by tools/done.py from out/progress.log, 2026-12-01 11:25:41 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 14 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 10:59:32 UTC  PLACES  places=16 pictures=2 his=0 placed_by_map=16
2026-12-01 10:59:53 UTC  CROP  P01 P01_c01.jpg scan_box=719,95,806,198 size=591x700
2026-12-01 10:59:54 UTC  CROP  P01 P01_c02.jpg scan_box=840,102,1035,197 size=700x341
2026-12-01 10:59:54 UTC  CROP  P02 P02_c01.jpg scan_box=1337,130,1659,197 size=700x146
2026-12-01 10:59:54 UTC  CROP  P03 P03_c01.jpg scan_box=544,190,646,281 size=700x625
2026-12-01 10:59:55 UTC  CROP  P04 P04_c01.jpg scan_box=1000,162,1080,242 size=700x700
2026-12-01 10:59:55 UTC  CROP  P04 P04_c02.jpg scan_box=1512,191,1647,257 size=700x342
2026-12-01 10:59:56 UTC  CROP  P05 P05_c01.jpg scan_box=1267,240,1658,311 size=700x127
2026-12-01 10:59:56 UTC  CROP  P06 P06_c01.jpg scan_box=771,291,1419,390 size=700x107
2026-12-01 11:00:29 UTC  CROP  P02 P02_c02.jpg scan_box=251,167,396,289 size=700x589 on=page.jpg
2026-12-01 11:00:30 UTC  CROP  P04 P04_c03.jpg scan_box=1174,188,1517,242 size=700x110
2026-12-01 11:00:30 UTC  CROP  P05 P05_c02.jpg scan_box=228,346,514,434 size=700x215 on=page.jpg
2026-12-01 11:00:31 UTC  CROP  P06 P06_c02.jpg scan_box=827,297,1356,354 size=700x75
2026-12-01 11:00:31 UTC  CROP  P07 P07_c01.jpg scan_box=736,471,823,560 size=684x700
2026-12-01 11:00:31 UTC  CROP  P08 P08_c01.jpg scan_box=1209,486,1345,573 size=700x448
2026-12-01 11:00:32 UTC  CROP  P09 P09_c01.jpg scan_box=1379,442,1592,581 size=700x457
2026-12-01 11:00:32 UTC  CROP  P10 P10_c01.jpg scan_box=1295,608,1381,676 size=700x553
2026-12-01 11:00:33 UTC  CROP  P11 P11_c01.jpg scan_box=429,701,554,789 size=700x493
2026-12-01 11:00:33 UTC  CROP  P12 P12_c01.jpg scan_box=687,732,1436,801 size=700x64
2026-12-01 11:00:33 UTC  CROP  P13 P13_c01.jpg scan_box=1146,703,1277,768 size=700x347
2026-12-01 11:00:54 UTC  CROP  P12 P12_c02.jpg scan_box=683,689,1079,776 size=700x154
2026-12-01 11:00:54 UTC  CROP  P12 P12_c03.jpg scan_box=1123,732,1438,786 size=700x120
2026-12-01 11:00:55 UTC  CROP  P14 P14_c01.jpg scan_box=1294,675,1441,749 size=700x352
2026-12-01 11:00:55 UTC  CROP  P15 P15_c01.jpg scan_box=313,940,656,1017 size=700x157
2026-12-01 11:00:55 UTC  CROP  P16 P16_c01.jpg scan_box=786,949,972,1026 size=700x290
2026-12-01 11:00:56 UTC  CROP  P04 P04_c04.jpg scan_box=1543,201,1604,251 size=700x574
2026-12-01 11:00:56 UTC  CROP  P04 P04_c05.jpg scan_box=700,171,994,237 size=700x157
2026-12-01 11:00:57 UTC  CROP  P04 P04_c06.jpg scan_box=1154,185,1536,238 size=700x97
2026-12-01 11:01:18 UTC  READINGS  places=16 letters=24 seen_sha256=ab7df259fee25d61369eba9ba7d673207f5b9aac0edf7eefa1d9042d14527bae
2026-12-01 11:01:33 UTC  CROP  P04 P04_c07.jpg scan_box=1430,191,1658,263 size=700x221
2026-12-01 11:01:34 UTC  CROP  P12 P12_c04.jpg scan_box=776,690,919,747 size=700x279
2026-12-01 11:01:34 UTC  CROP  P16 P16_c02.jpg scan_box=792,962,953,1005 size=700x187
2026-12-01 11:02:07 UTC  APPLY  places=16 changed=4 page_sha256=1b615cf5324bf713b6166a5accba0020e5f27a012753fd1cfefa7eea04ca0b77 answers_sha256=4f056967bc74f788cd15918f420a62c15c1bdb618f6a09ad4d48863f192198f0 unknown_commands=0
2026-12-01 11:02:21 UTC  DONE  all conditions hold
2026-12-01 11:25:41 UTC  DONE  all conditions hold
```
