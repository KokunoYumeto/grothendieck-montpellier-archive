# How the run worked: FIXA40_79_110

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA40_79_110

Page: cote 79, scan 110. Written by tools/done.py from out/progress.log, 2026-12-01 15:46:27 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 30 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 1 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PLAIN | 5 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 11 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 15:26:11 UTC  PLACES  places=16 pictures=4 his=0 placed_by_map=14
2026-12-01 15:26:38 UTC  CROP  P01 P01_c01.jpg scan_box=456,175,558,247 size=700x494
2026-12-01 15:26:39 UTC  CROP  P02 P02_c01.jpg scan_box=628,278,764,384 size=700x546
2026-12-01 15:26:39 UTC  CROP  P02 P02_c02.jpg scan_box=851,273,1041,383 size=700x405
2026-12-01 15:26:39 UTC  CROP  P02 P02_c03.jpg scan_box=1037,290,1112,363 size=700x681
2026-12-01 15:26:40 UTC  CROP  P02 P02_c04.jpg scan_box=1472,286,1658,371 size=700x320
2026-12-01 15:26:40 UTC  CROP  P03 P03_c01.jpg scan_box=1256,441,1408,528 size=700x401
2026-12-01 15:26:41 UTC  CROP  P04 P04_c01.jpg scan_box=310,580,452,672 size=700x454
2026-12-01 15:26:41 UTC  CROP  P05 P05_c01.jpg scan_box=568,556,762,663 size=700x386
2026-12-01 15:26:42 UTC  CROP  P07 P07_c01.jpg scan_box=562,794,719,897 size=700x459
2026-12-01 15:26:42 UTC  CROP  P07 P07_c02.jpg scan_box=746,754,921,865 size=700x444
2026-12-01 15:26:43 UTC  CROP  P07 P07_c03.jpg scan_box=911,769,1059,883 size=700x539
2026-12-01 15:26:44 UTC  CROP  P09 P09_c01.jpg scan_box=286,1064,410,1169 size=700x593
2026-12-01 15:26:45 UTC  CROP  P10 P10_c01.jpg scan_box=515,1047,650,1161 size=700x591
2026-12-01 15:26:46 UTC  CROP  P12 P12_c01.jpg scan_box=1490,1007,1627,1130 size=700x628
2026-12-01 15:26:47 UTC  CROP  P14 P14_c01.jpg scan_box=471,1244,903,1354 size=700x178
2026-12-01 15:26:48 UTC  CROP  P15 P15_c01.jpg scan_box=425,1390,529,1480 size=700x606
2026-12-01 15:26:48 UTC  CROP  P16 P16_c01.jpg scan_box=601,1452,819,1566 size=700x366
2026-12-01 15:26:49 UTC  CROP  P16 P16_c02.jpg scan_box=904,1421,1032,1526 size=700x574
2026-12-01 15:26:50 UTC  CROP  P16 P16_c03.jpg scan_box=1306,1393,1551,1518 size=700x357
2026-12-01 15:26:50 UTC  CROP  P17 P17_c01.jpg scan_box=656,1907,1086,2013 size=700x173
2026-12-01 15:26:51 UTC  CROP  P19 P19_c01.jpg scan_box=375,2125,566,2245 size=700x440
2026-12-01 15:26:52 UTC  CROP  P19 P19_c02.jpg scan_box=621,2104,843,2204 size=700x315
2026-12-01 15:26:54 UTC  CROP  P19 P19_c03.jpg scan_box=856,2096,1055,2181 size=700x299
2026-12-01 15:26:55 UTC  CROP  P19 P19_c04.jpg scan_box=568,2198,870,2293 size=700x220
2026-12-01 15:26:56 UTC  CROP  P19 P19_c05.jpg scan_box=960,2182,1309,2292 size=700x221
2026-12-01 15:26:57 UTC  CROP  P19 P19_c06.jpg scan_box=1339,2155,1628,2281 size=700x305
2026-12-01 15:26:57 UTC  CROP  P20 P20_c01.jpg scan_box=19,1389,343,1660 size=700x585 on=page.jpg
2026-12-01 15:26:57 UTC  CROP  P21 P21_c01.jpg scan_box=19,1544,251,1712 size=700x507 on=page.jpg
2026-12-01 15:29:35 UTC  CROP  P20 P20_c02.jpg scan_box=1282,246,1649,362 size=700x221 on=page.jpg
2026-12-01 15:29:35 UTC  CROP  P20 P20_c03.jpg scan_box=1322,338,1645,462 size=700x269 on=page.jpg
2026-12-01 15:29:56 UTC  READINGS  places=16 letters=22 seen_sha256=6d92ea90f8b57c8e8032a5938ce72e7eb0fd1abd90f36a4bff26af0346bc2579
2026-12-01 15:31:12 UTC  APPLY  places=16 changed=5 page_sha256=8d56560bc64243876d67f2ba6fd0d66d02f8a0edd82059213a36284798246019 answers_sha256=3af40e7227ca18f80494dcfaf12f680f1ecb6ab218574a721c31cba56fab657f unknown_commands=0
2026-12-01 15:31:41 UTC  APPLY  places=16 changed=6 page_sha256=810123fda0cdecc01d4c212d15499b9ab3dc50119d682bd7165837dbd80ab6f7 answers_sha256=5c299282b7abf7806bdbdbe3c75ca5bb42514cd336f8c24b5dcd9d6b85a94e3f unknown_commands=0
2026-12-01 15:31:58 UTC  DONE  all conditions hold
2026-12-01 15:46:27 UTC  DONE  all conditions hold
```
