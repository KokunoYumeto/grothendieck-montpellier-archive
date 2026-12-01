# How the run worked: FIXA66_83_089

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA66_83_089

Page: cote 83, scan 89. Written by tools/done.py from out/progress.log, 2026-12-01 15:43:53 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 1 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 14 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 15:06:38 UTC  PLACES  places=16 pictures=5 his=0 placed_by_map=16
2026-12-01 15:07:13 UTC  CROP  P01 P01_c01.jpg scan_box=225,74,320,165 size=700x671
2026-12-01 15:07:13 UTC  CROP  P02 P02_c01.jpg scan_box=412,64,514,151 size=700x597
2026-12-01 15:07:13 UTC  CROP  P04 P04_c01.jpg scan_box=945,93,1048,165 size=700x489
2026-12-01 15:07:13 UTC  CROP  P07 P07_c01.jpg scan_box=592,387,841,500 size=700x318
2026-12-01 15:07:13 UTC  CROP  P09 P09_c01.jpg scan_box=1114,534,1202,611 size=700x612
2026-12-01 15:07:14 UTC  CROP  P12 P12_c01.jpg scan_box=1191,756,1280,820 size=700x503
2026-12-01 15:07:14 UTC  CROP  P13 P13_c01.jpg scan_box=495,855,591,941 size=700x627
2026-12-01 15:07:14 UTC  CROP  P15 P15_c01.jpg scan_box=806,1038,917,1117 size=700x498
2026-12-01 15:07:14 UTC  CROP  P16 P16_c01.jpg scan_box=737,1117,799,1200 size=523x700
2026-12-01 15:07:14 UTC  CROP  P16 P16_c02.jpg scan_box=1048,1115,1125,1181 size=700x600
2026-12-01 15:07:14 UTC  CROP  P17 P17_c01.jpg scan_box=478,1250,568,1326 size=700x591
2026-12-01 15:07:15 UTC  CROP  P18 P18_c01.jpg scan_box=365,1544,484,1622 size=700x459
2026-12-01 15:07:15 UTC  CROP  P21 P21_c01.jpg scan_box=480,1769,757,1845 size=700x192
2026-12-01 15:07:16 UTC  CROP  P21 P21_c02.jpg scan_box=896,1757,1111,1832 size=700x244
2026-12-01 15:07:17 UTC  CROP  P21 P21_c03.jpg scan_box=1133,1751,1435,1875 size=700x287
2026-12-01 15:07:17 UTC  CROP  P22 P22_c01.jpg scan_box=437,1904,660,1969 size=700x204 on=G05
2026-12-01 15:07:18 UTC  CROP  P22 P22_c02.jpg scan_box=728,1891,1038,1976 size=700x192 on=G05
2026-12-01 15:07:18 UTC  CROP  P26 P26_c01.jpg scan_box=388,2072,501,2145 size=700x452
2026-12-01 15:07:18 UTC  CROP  P28 P28_c01.jpg scan_box=660,2143,944,2218 size=700x185
2026-12-01 15:07:19 UTC  CROP  P29 P29_c01.jpg scan_box=1133,2145,1309,2208 size=700x251
2026-12-01 15:07:52 UTC  READINGS  places=16 letters=21 seen_sha256=72e4839c6a6a1729b1cda30d4dd286c2f76c9b453e8b8111fdffb3a306c135dc
2026-12-01 15:08:11 UTC  CROP  P07 P07_c02.jpg scan_box=1240,402,1344,502 size=700x673
2026-12-01 15:08:11 UTC  CROP  P16 P16_c03.jpg scan_box=593,1130,700,1207 size=700x504
2026-12-01 15:08:11 UTC  CROP  P22 P22_c03.jpg scan_box=757,1892,915,1977 size=700x377 on=G05
2026-12-01 15:08:11 UTC  CROP  P29 P29_c02.jpg scan_box=1133,2143,1338,2272 size=700x440
2026-12-01 15:08:58 UTC  APPLY  places=16 changed=1 page_sha256=c0809efa1a3383605e2e3e83bb404624fc146eb33581ec86328221b8a8febbb2 answers_sha256=66a5948c9e14b9db3c5d282a88179667c5c5eb33ee49347de78082cb59f4106d unknown_commands=0
2026-12-01 15:08:59 UTC  DONE  all conditions hold
2026-12-01 15:43:53 UTC  DONE  all conditions hold
```
