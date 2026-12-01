# How the run worked: FIXA10_43_067

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA10_43_067

Page: cote 43, scan 67. Written by tools/done.py from out/progress.log, 2026-12-01 10:52:39 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 50 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 7 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 4 |
| SKELETON | 4 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 13 |
| low | 2 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 10:37:34 UTC  PLACES  places=21 pictures=5 his=0 placed_by_map=0
2026-12-01 10:38:05 UTC  CROP  P01 P01_c01.jpg scan_box=267,48,365,105 size=700x407
2026-12-01 10:38:05 UTC  CROP  P02 P02_c01.jpg scan_box=273,104,464,181 size=700x282 on=G01
2026-12-01 10:38:06 UTC  CROP  P02 P02_c02.jpg scan_box=468,112,580,186 size=700x462 on=G01
2026-12-01 10:38:06 UTC  CROP  P03 P03_c01.jpg scan_box=358,175,622,286 size=700x294 on=page.jpg
2026-12-01 10:38:06 UTC  CROP  P03 P03_c02.jpg scan_box=630,186,1012,301 size=700x211 on=page.jpg
2026-12-01 10:38:06 UTC  CROP  P03 P03_c03.jpg scan_box=989,183,1321,309 size=700x266 on=page.jpg
2026-12-01 10:38:06 UTC  CROP  P03 P03_c04.jpg scan_box=1309,194,1673,332 size=700x265 on=page.jpg
2026-12-01 10:38:06 UTC  CROP  P03 P03_c05.jpg scan_box=370,270,840,408 size=700x206 on=page.jpg
2026-12-01 10:38:20 UTC  CROP  P04 P04_c01.jpg scan_box=778,393,1232,500 size=700x165
2026-12-01 10:38:20 UTC  CROP  P04 P04_c02.jpg scan_box=1418,353,1681,460 size=700x285
2026-12-01 10:38:20 UTC  CROP  P05 P05_c01.jpg scan_box=802,527,893,634 size=595x700
2026-12-01 10:38:20 UTC  CROP  P05 P05_c02.jpg scan_box=292,593,528,657 size=700x190
2026-12-01 10:38:20 UTC  CROP  P06 P06_c01.jpg scan_box=329,666,622,748 size=700x196 on=G03
2026-12-01 10:38:20 UTC  CROP  P06 P06_c02.jpg scan_box=631,657,817,767 size=700x414 on=G03
2026-12-01 10:38:20 UTC  CROP  P06 P06_c03.jpg scan_box=966,639,1356,755 size=700x208 on=G03
2026-12-01 10:38:20 UTC  CROP  P07 P07_c01.jpg scan_box=97,769,352,905 size=700x373 on=G03
2026-12-01 10:38:20 UTC  CROP  P07 P07_c02.jpg scan_box=370,752,644,841 size=700x227 on=G03
2026-12-01 10:38:37 UTC  CROP  P07 P07_c03.jpg scan_box=636,766,920,873 size=700x264 on=G03
2026-12-01 10:38:37 UTC  CROP  P07 P07_c04.jpg scan_box=962,770,1221,891 size=700x327 on=G03
2026-12-01 10:38:37 UTC  CROP  P07 P07_c05.jpg scan_box=1291,761,1542,922 size=700x449 on=G03
2026-12-01 10:38:37 UTC  CROP  P08 P08_c01.jpg scan_box=683,909,809,977 size=700x378
2026-12-01 10:38:37 UTC  CROP  P08 P08_c02.jpg scan_box=825,907,1038,985 size=700x256
2026-12-01 10:38:37 UTC  CROP  P08 P08_c03.jpg scan_box=1190,898,1381,988 size=700x330
2026-12-01 10:38:37 UTC  CROP  P09 P09_c01.jpg scan_box=885,979,1050,1098 size=700x505 on=page.jpg
2026-12-01 10:38:38 UTC  CROP  P10 P10_c01.jpg scan_box=215,1094,290,1163 size=700x644 on=G04
2026-12-01 10:38:38 UTC  CROP  P10 P10_c02.jpg scan_box=307,1092,435,1160 size=700x372 on=G04
2026-12-01 10:38:38 UTC  CROP  P10 P10_c03.jpg scan_box=232,1154,457,1264 size=700x342 on=G04
2026-12-01 10:41:14 UTC  CROP  P11 P11_c01.jpg scan_box=1091,1201,1353,1294 size=700x248
2026-12-01 10:41:14 UTC  CROP  P11 P11_c02.jpg scan_box=1192,1272,1346,1338 size=700x300
2026-12-01 10:41:14 UTC  CROP  P11 P11_c03.jpg scan_box=1090,1359,1158,1412 size=700x546
2026-12-01 10:41:14 UTC  CROP  P12 P12_c01.jpg scan_box=203,1314,441,1409 size=700x279 on=G04
2026-12-01 10:41:14 UTC  CROP  P12 P12_c02.jpg scan_box=682,1332,806,1433 size=700x570 on=G04
2026-12-01 10:41:14 UTC  CROP  P12 P12_c03.jpg scan_box=790,1345,927,1440 size=700x485 on=G04
2026-12-01 10:41:23 UTC  CROP  P13 P13_c01.jpg scan_box=129,1422,386,1540 size=700x321 on=page.jpg
2026-12-01 10:41:23 UTC  CROP  P13 P13_c02.jpg scan_box=313,1423,548,1518 size=700x283 on=G04
2026-12-01 10:41:24 UTC  CROP  P13 P13_c03.jpg scan_box=693,1444,871,1553 size=700x429 on=G04
2026-12-01 10:41:24 UTC  CROP  P13 P13_c04.jpg scan_box=935,1427,1033,1533 size=647x700 on=G04
2026-12-01 10:41:24 UTC  CROP  P14 P14_c01.jpg scan_box=188,1580,332,1651 size=700x345 on=G05
2026-12-01 10:41:24 UTC  CROP  P14 P14_c02.jpg scan_box=683,1586,825,1679 size=700x458 on=G05
2026-12-01 10:41:35 UTC  CROP  P15 P15_c01.jpg scan_box=211,1690,277,1764 size=624x700 on=G05
2026-12-01 10:41:35 UTC  CROP  P16 P16_c01.jpg scan_box=216,1792,367,1866 size=700x343 on=G05
2026-12-01 10:41:35 UTC  CROP  P16 P16_c02.jpg scan_box=404,1780,719,1851 size=700x158 on=G05
2026-12-01 10:41:36 UTC  CROP  P16 P16_c03.jpg scan_box=717,1783,817,1849 size=700x462 on=G05
2026-12-01 10:41:36 UTC  CROP  P16 P16_c04.jpg scan_box=934,1757,1281,1836 size=700x159 on=G05
2026-12-01 10:41:36 UTC  CROP  P17 P17_c01.jpg scan_box=413,1886,492,1954 size=700x603 on=G05
2026-12-01 10:41:44 UTC  CROP  P18 P18_c01.jpg scan_box=746,1876,808,1930 size=700x610 on=G05
2026-12-01 10:41:44 UTC  CROP  P19 P19_c01.jpg scan_box=876,1873,1088,1923 size=700x165 on=G05
2026-12-01 10:41:44 UTC  CROP  P19 P19_c02.jpg scan_box=1146,1845,1335,1909 size=700x237 on=G05
2026-12-01 10:41:44 UTC  CROP  P20 P20_c01.jpg scan_box=378,282,829,416 size=700x208 on=page.jpg
2026-12-01 10:41:44 UTC  CROP  P21 P21_c01.jpg scan_box=76,812,367,888 size=700x183 on=page.jpg
2026-12-01 10:42:39 UTC  READINGS  places=21 letters=39 seen_sha256=bc113779feaf5ef811970e9093fa83f3c831958a867f8f747366518711ef20ea
2026-12-01 10:43:14 UTC  CROP  P20 P20_c02.jpg scan_box=1429,366,1671,457 size=700x263 on=G02
2026-12-01 10:43:14 UTC  CROP  P19 P19_c03.jpg scan_box=1199,1859,1299,1910 size=700x357 on=G05
2026-12-01 10:43:14 UTC  CROP  P07 P07_c06.jpg scan_box=1229,783,1298,847 size=700x649 on=G03
2026-12-01 10:43:14 UTC  CROP  P07 P07_c07.jpg scan_box=1310,842,1433,940 size=700x558 on=G03
2026-12-01 10:43:15 UTC  CROP  P06 P06_c04.jpg scan_box=962,692,1211,742 size=700x141 on=G03
2026-12-01 10:45:14 UTC  APPLY  places=21 changed=12 page_sha256=325d6a94fe35e325d5b840701686b52178adf3bc013d016ca48dbda7f6ae1db8 answers_sha256=9e893522440c7934fcbc03b40d956a6fd09d5bbfdabebfa75d0ff78d62f5ecf2 unknown_commands=0
2026-12-01 10:45:33 UTC  DONE  all conditions hold
2026-12-01 10:52:39 UTC  DONE  all conditions hold
```
