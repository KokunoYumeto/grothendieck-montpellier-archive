# How the run worked: P78_03_78_013

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P78_03_78_013

Page: cote 78, scan 13. Written by tools/done.py from out/progress.log, 2026-12-01 18:44:39 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 5 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 1 |
| SENSE | 1 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 9 |
| low | 4 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 18:37:26 UTC  PLACES  places=18 pictures=8 his=0 placed_by_map=19
2026-12-01 18:38:37 UTC  CROP  P01 P01_c01.jpg scan_box=316,20,615,101 size=700x190
2026-12-01 18:38:38 UTC  CROP  P02 P02_c01.jpg scan_box=850,67,1089,107 size=700x117
2026-12-01 18:38:38 UTC  CROP  P03 P03_c01.jpg scan_box=830,116,1459,181 size=700x72
2026-12-01 18:38:38 UTC  CROP  P04 P04_c01.jpg scan_box=1112,230,1228,309 size=700x477
2026-12-01 18:38:39 UTC  CROP  P05 P05_c01.jpg scan_box=280,342,538,585 size=700x659
2026-12-01 18:38:39 UTC  CROP  P06 P06_c01.jpg scan_box=603,435,1206,530 size=700x110
2026-12-01 18:38:39 UTC  CROP  P07 P07_c01.jpg scan_box=964,543,1388,615 size=700x119
2026-12-01 18:38:40 UTC  CROP  P08 P08_c01.jpg scan_box=287,635,922,757 size=700x134
2026-12-01 18:38:40 UTC  CROP  P09 P09_c01.jpg scan_box=491,763,709,859 size=700x308
2026-12-01 18:38:40 UTC  CROP  P11 P11_c01.jpg scan_box=682,1171,980,1255 size=700x197
2026-12-01 18:38:41 UTC  CROP  P12 P12_c01.jpg scan_box=781,1375,910,1477 size=700x553
2026-12-01 18:38:41 UTC  CROP  P13 P13_c01.jpg scan_box=1477,1514,1568,1602 size=700x677
2026-12-01 18:38:42 UTC  CROP  P14 P14_c01.jpg scan_box=715,1806,939,1884 size=700x244
2026-12-01 18:38:42 UTC  CROP  P15 P15_c01.jpg scan_box=377,1934,573,2070 size=700x486
2026-12-01 18:38:42 UTC  CROP  P16 P16_c01.jpg scan_box=947,1918,1058,1998 size=700x505
2026-12-01 18:38:43 UTC  CROP  P17 P17_c01.jpg scan_box=1114,1989,1447,2103 size=700x240
2026-12-01 18:38:43 UTC  CROP  P19 P19_c01.jpg scan_box=829,2249,1090,2342 size=700x249
2026-12-01 18:38:44 UTC  CROP  P20 P20_c01.jpg scan_box=18,148,506,741 size=576x700
2026-12-01 18:38:44 UTC  CROP  P20 P20_c02.jpg scan_box=17,720,500,1329 size=555x700
2026-12-01 18:39:40 UTC  CROP  P03 P03_c02.jpg scan_box=1006,119,1443,178 size=700x95
2026-12-01 18:39:40 UTC  CROP  P11 P11_c02.jpg scan_box=1021,1105,1199,1175 size=700x275
2026-12-01 18:40:24 UTC  READINGS  places=18 letters=35 seen_sha256=cf51f57d5f81622e991483f23d9f7c9c847c38a42956cf9062ff2f14be24a046
2026-12-01 18:42:13 UTC  CROP  P11 P11_c03.jpg scan_box=281,950,373,1261 size=207x700 on=G03
2026-12-01 18:44:38 UTC  APPLY  places=18 changed=7 page_sha256=40023a35818d1633ae7de5c6e5364594125f9b1fea26ea4b73f55fa85f3ed728 answers_sha256=fb02883ccdf5c3445c430b4b51ed80b2af4429c584549c246fc297bf7193ddab unknown_commands=0
2026-12-01 18:44:39 UTC  DONE  all conditions hold
```
