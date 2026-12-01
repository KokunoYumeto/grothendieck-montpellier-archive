# How the run worked: P79_10_79_169

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_10_79_169

Page: cote 79, scan 169. Written by tools/done.py from out/progress.log, 2026-12-01 18:43:50 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 6 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 4 |
| SENSE | 2 |
| SKELETON | 5 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 14 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 18:38:53 UTC  PLACES  places=21 pictures=6 his=0 placed_by_map=34
2026-12-01 18:39:45 UTC  CROP  P01 P01_c01.jpg scan_box=335,71,465,131 size=700x323
2026-12-01 18:39:45 UTC  CROP  P02 P02_c01.jpg scan_box=335,419,606,493 size=700x191
2026-12-01 18:39:45 UTC  CROP  P07 P07_c01.jpg scan_box=430,625,507,689 size=700x582
2026-12-01 18:39:46 UTC  CROP  P13 P13_c01.jpg scan_box=413,813,617,877 size=700x220
2026-12-01 18:39:46 UTC  CROP  P15 P15_c01.jpg scan_box=705,877,958,994 size=700x324
2026-12-01 18:39:47 UTC  CROP  P15 P15_c02.jpg scan_box=768,829,1422,943 size=700x122
2026-12-01 18:39:47 UTC  CROP  P16 P16_c01.jpg scan_box=1061,883,1147,944 size=700x497
2026-12-01 18:39:47 UTC  CROP  P18 P18_c01.jpg scan_box=1472,861,1661,972 size=700x411
2026-12-01 18:39:48 UTC  CROP  P19 P19_c01.jpg scan_box=549,1095,626,1156 size=700x555
2026-12-01 18:39:48 UTC  CROP  P20 P20_c01.jpg scan_box=1048,1137,1195,1226 size=700x424
2026-12-01 18:39:49 UTC  CROP  P21 P21_c01.jpg scan_box=1421,1057,1665,1171 size=700x327
2026-12-01 18:39:50 UTC  CROP  P22 P22_c01.jpg scan_box=544,1263,698,1334 size=700x323
2026-12-01 18:39:50 UTC  CROP  P23 P23_c01.jpg scan_box=1278,1191,1412,1296 size=700x549
2026-12-01 18:39:50 UTC  CROP  P24 P24_c01.jpg scan_box=1225,1400,1348,1479 size=700x450
2026-12-01 18:39:51 UTC  CROP  P25 P25_c01.jpg scan_box=1220,1574,1395,1653 size=700x316
2026-12-01 18:39:51 UTC  CROP  P26 P26_c01.jpg scan_box=390,1960,680,2061 size=700x244
2026-12-01 18:39:52 UTC  CROP  P27 P27_c01.jpg scan_box=1002,1894,1224,2005 size=700x350
2026-12-01 18:39:52 UTC  CROP  P29 P29_c01.jpg scan_box=664,2066,879,2177 size=700x361
2026-12-01 18:39:53 UTC  CROP  P30 P30_c01.jpg scan_box=565,2088,1014,2201 size=700x176
2026-12-01 18:39:53 UTC  CROP  P30 P30_c02.jpg scan_box=950,2098,1366,2245 size=700x247
2026-12-01 18:39:53 UTC  CROP  P31 P31_c01.jpg scan_box=766,2212,896,2281 size=700x372
2026-12-01 18:39:54 UTC  CROP  P32 P32_c01.jpg scan_box=1251,2208,1605,2282 size=700x146
2026-12-01 18:39:54 UTC  CROP  P33 P33_c01.jpg scan_box=842,2253,996,2347 size=700x427
2026-12-01 18:41:17 UTC  READINGS  places=21 letters=41 seen_sha256=922ddbc714ce4bbb5cc2b1eb1fbfe4260c9fa63b54e2fb81893daa9a4e89a3f9
2026-12-01 18:42:15 UTC  CROP  P33 P33_c02.jpg scan_box=835,2218,1108,2342 size=700x318
2026-12-01 18:43:49 UTC  APPLY  places=21 changed=9 page_sha256=8bfb4d3c6ebdb807e78bcc04721ec0db75270f2e3316d4b8b120948b06dcbc11 answers_sha256=2397a41f8171291b87f5d2d47078fe107c1bc819032aa3a6e5b68e80de50882b unknown_commands=0
2026-12-01 18:43:50 UTC  DONE  all conditions hold
```
