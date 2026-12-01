# How the run worked: FIXA09_43_052

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA09_43_052

Page: cote 43, scan 52. Written by tools/done.py from out/progress.log, 2026-12-01 10:44:09 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 32 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 5 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 1 |
| SKELETON | 3 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 7 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 10:27:12 UTC  PLACES  places=11 pictures=5 his=0 placed_by_map=0
2026-12-01 10:27:32 UTC  CROP  P01 P01_c01.jpg scan_box=232,19,600,172 size=700x291 on=page
2026-12-01 10:27:32 UTC  CROP  P01 P01_c02.jpg scan_box=339,156,619,340 size=700x460 on=page
2026-12-01 10:27:32 UTC  CROP  P02 P02_c01.jpg scan_box=740,313,936,405 size=700x329 on=page
2026-12-01 10:27:32 UTC  CROP  P03 P03_c01.jpg scan_box=935,286,1107,405 size=700x484 on=page
2026-12-01 10:27:32 UTC  CROP  P04 P04_c01.jpg scan_box=733,377,1035,576 size=700x461 on=page
2026-12-01 10:27:32 UTC  CROP  P05 P05_c01.jpg scan_box=267,523,535,680 size=700x410 on=page
2026-12-01 10:27:33 UTC  CROP  P06 P06_c01.jpg scan_box=328,660,588,809 size=700x401 on=page
2026-12-01 10:27:43 UTC  CROP  P06 P06_c02.jpg scan_box=477,771,955,939 size=700x246 on=page
2026-12-01 10:27:44 UTC  CROP  P07 P07_c01.jpg scan_box=247,960,468,1074 size=700x361 on=G02
2026-12-01 10:27:44 UTC  CROP  P07 P07_c02.jpg scan_box=471,984,668,1084 size=700x355 on=G02
2026-12-01 10:27:44 UTC  CROP  P08 P08_c01.jpg scan_box=213,1080,607,1214 size=700x238 on=page
2026-12-01 10:27:44 UTC  CROP  P08 P08_c02.jpg scan_box=591,1068,1046,1237 size=700x260 on=page
2026-12-01 10:27:44 UTC  CROP  P08 P08_c03.jpg scan_box=664,1312,885,1443 size=700x415 on=G03
2026-12-01 10:27:44 UTC  CROP  P08 P08_c04.jpg scan_box=880,1303,1100,1437 size=700x426 on=G03
2026-12-01 10:29:35 UTC  CROP  P08 P08_c05.jpg scan_box=708,1436,1007,1579 size=700x335
2026-12-01 10:29:35 UTC  CROP  P08 P08_c06.jpg scan_box=976,1449,1301,1610 size=700x347
2026-12-01 10:29:36 UTC  CROP  P08 P08_c07.jpg scan_box=758,1611,964,1727 size=700x394 on=G05
2026-12-01 10:29:36 UTC  CROP  P08 P08_c08.jpg scan_box=771,1705,1057,1798 size=700x228 on=G05
2026-12-01 10:29:49 UTC  CROP  P08 P08_c09.jpg scan_box=1040,1678,1243,1803 size=700x431 on=G05
2026-12-01 10:29:49 UTC  CROP  P08 P08_c10.jpg scan_box=820,1813,1077,1974 size=700x439 on=page
2026-12-01 10:29:49 UTC  CROP  P08 P08_c11.jpg scan_box=1046,1840,1249,1989 size=700x514 on=page
2026-12-01 10:29:49 UTC  CROP  P09 P09_c01.jpg scan_box=206,1935,443,2119 size=700x543 on=page
2026-12-01 10:30:01 UTC  CROP  P09 P09_c02.jpg scan_box=439,1947,722,2123 size=700x435 on=page
2026-12-01 10:30:01 UTC  CROP  P09 P09_c03.jpg scan_box=817,1962,1199,2130 size=700x308 on=page
2026-12-01 10:30:01 UTC  CROP  P10 P10_c01.jpg scan_box=263,1572,642,1672 size=700x185 on=page
2026-12-01 10:30:02 UTC  CROP  P10 P10_c02.jpg scan_box=301,1641,584,1726 size=700x210 on=page
2026-12-01 10:30:10 UTC  CROP  P11 P11_c01.jpg scan_box=1340,1382,1661,1485 size=700x225 on=page
2026-12-01 10:30:11 UTC  CROP  P11 P11_c02.jpg scan_box=1363,1469,1669,1565 size=700x220 on=page
2026-12-01 10:30:11 UTC  CROP  P11 P11_c03.jpg scan_box=1351,1530,1669,1638 size=700x238 on=page
2026-12-01 10:30:11 UTC  CROP  P11 P11_c04.jpg scan_box=1351,1618,1653,1718 size=700x232 on=page
2026-12-01 10:30:22 UTC  CROP  P11 P11_c05.jpg scan_box=1405,1691,1562,1802 size=700x495 on=page
2026-12-01 10:30:22 UTC  CROP  P11 P11_c06.jpg scan_box=1550,1672,1669,1810 size=604x700 on=page
2026-12-01 10:32:03 UTC  READINGS  places=11 letters=20 seen_sha256=68d5ad88a760436377197d61f30b9b7e7ce59a6dbfd8ab7fa3c4cae34b57f6f9
2026-12-01 10:33:26 UTC  CROP  P08 P08_c12.jpg scan_box=863,1989,1031,2123 size=700x558 on=page
2026-12-01 10:34:21 UTC  APPLY  places=11 changed=9 page_sha256=b7b5ab0bbadd0e9053209a9a97cd8551ba14aeb225da393356a22c1857c426c4 answers_sha256=a2f1f03b4386ae61fdf948a272754f87ec8eb8bd271a71408a65bc1ac93a318b unknown_commands=0
2026-12-01 10:34:52 UTC  DONE  all conditions hold
2026-12-01 10:44:09 UTC  DONE  all conditions hold
```
