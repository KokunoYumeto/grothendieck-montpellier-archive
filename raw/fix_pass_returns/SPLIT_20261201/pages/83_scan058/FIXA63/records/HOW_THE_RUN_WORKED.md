# How the run worked: FIXA63_83_058

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA63_83_058

Page: cote 83, scan 58. Written by tools/done.py from out/progress.log, 2026-12-01 15:42:53 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 1 |
| open | 2 |

| decided by | places |
|---|---|
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 8 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 15:17:12 UTC  PLACES  places=10 pictures=4 his=0 placed_by_map=10
2026-12-01 15:17:25 UTC  CROP  P01 P01_c01.jpg scan_box=648,363,837,454 size=700x337
2026-12-01 15:17:25 UTC  CROP  P01 P01_c02.jpg scan_box=928,360,1208,487 size=700x318
2026-12-01 15:17:25 UTC  CROP  P01 P01_c03.jpg scan_box=490,499,952,584 size=700x129
2026-12-01 15:17:25 UTC  CROP  P01 P01_c04.jpg scan_box=974,500,1240,582 size=700x216
2026-12-01 15:17:25 UTC  CROP  P01 P01_c05.jpg scan_box=1211,367,1501,434 size=700x162
2026-12-01 15:17:25 UTC  CROP  P01 P01_c06.jpg scan_box=1242,500,1533,576 size=700x183
2026-12-01 15:17:25 UTC  CROP  P06 P06_c01.jpg scan_box=417,815,641,908 size=700x291
2026-12-01 15:17:25 UTC  CROP  P09 P09_c01.jpg scan_box=414,975,662,1074 size=700x279
2026-12-01 15:17:25 UTC  CROP  P12 P12_c01.jpg scan_box=932,1274,1262,1349 size=700x159
2026-12-01 15:17:25 UTC  CROP  P15 P15_c01.jpg scan_box=701,1366,1013,1448 size=700x184
2026-12-01 15:17:26 UTC  CROP  P16 P16_c01.jpg scan_box=1172,1546,1463,1639 size=700x224
2026-12-01 15:17:26 UTC  CROP  P17 P17_c01.jpg scan_box=1479,1526,1604,1636 size=700x616
2026-12-01 15:17:26 UTC  CROP  P19 P19_c01.jpg scan_box=1256,1644,1568,1741 size=700x218
2026-12-01 15:17:26 UTC  CROP  P20 P20_c01.jpg scan_box=1257,1981,1364,2035 size=700x353
2026-12-01 15:17:51 UTC  READINGS  places=10 letters=16 seen_sha256=3dbfd8ddf9e4917ff110bab338bc255271db8a4b7e7403e8ee893145f9714174
2026-12-01 15:18:04 UTC  CROP  P01 P01_c07.jpg scan_box=878,530,963,565 size=700x288
2026-12-01 15:18:04 UTC  CROP  P15 P15_c02.jpg scan_box=911,1366,1012,1437 size=700x492
2026-12-01 15:18:04 UTC  CROP  P16 P16_c02.jpg scan_box=1347,1551,1432,1633 size=700x675
2026-12-01 15:18:04 UTC  CROP  P20 P20_c02.jpg scan_box=995,1956,1252,2034 size=700x212
2026-12-01 15:18:43 UTC  APPLY  places=10 changed=4 page_sha256=81003ddea62a8d16aadd57b65522dc0d3750ac636b44d5e07b3de8737f0b0998 answers_sha256=d89d97659ae0b4f79a98225917a0ea2cb3657434a7b8045d9d7bd84aa70d5ce1 unknown_commands=0
2026-12-01 15:18:44 UTC  DONE  all conditions hold
2026-12-01 15:42:53 UTC  DONE  all conditions hold
```
