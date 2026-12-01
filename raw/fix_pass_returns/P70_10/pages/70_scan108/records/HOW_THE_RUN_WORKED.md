# How the run worked: P70_10_70_108

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P70_10_70_108

Page: cote 70, scan 108. Written by tools/done.py from out/progress.log, 2026-12-01 18:44:16 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 5 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| SENSE | 2 |
| SKELETON | 4 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 10 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 18:39:23 UTC  PLACES  places=17 pictures=5 his=0 placed_by_map=24
2026-12-01 18:40:23 UTC  CROP  P02 P02_c01.jpg scan_box=343,121,603,216 size=700x256
2026-12-01 18:40:24 UTC  CROP  P03 P03_c01.jpg scan_box=936,371,1266,439 size=700x144
2026-12-01 18:40:25 UTC  CROP  P03 P03_c02.jpg scan_box=1239,344,1658,443 size=700x165
2026-12-01 18:40:26 UTC  CROP  P04 P04_c01.jpg scan_box=669,533,976,620 size=700x198
2026-12-01 18:40:26 UTC  CROP  P05 P05_c01.jpg scan_box=253,689,404,783 size=700x436
2026-12-01 18:40:26 UTC  CROP  P06 P06_c01.jpg scan_box=936,601,1151,715 size=700x371
2026-12-01 18:40:27 UTC  CROP  P08 P08_c01.jpg scan_box=1206,609,1494,697 size=700x214
2026-12-01 18:40:27 UTC  CROP  P09 P09_c01.jpg scan_box=1144,754,1632,873 size=700x171
2026-12-01 18:40:27 UTC  CROP  P10 P10_c01.jpg scan_box=576,905,1056,993 size=700x128
2026-12-01 18:40:28 UTC  CROP  P11 P11_c01.jpg scan_box=739,988,946,1114 size=700x426
2026-12-01 18:40:47 UTC  CROP  P12 P12_c01.jpg scan_box=1350,1020,1617,1114 size=700x246
2026-12-01 18:40:47 UTC  CROP  P13 P13_c01.jpg scan_box=261,1145,486,1248 size=700x320
2026-12-01 18:40:48 UTC  CROP  P14 P14_c01.jpg scan_box=630,1102,879,1211 size=700x306
2026-12-01 18:40:48 UTC  CROP  P15 P15_c01.jpg scan_box=243,1225,484,1361 size=700x395
2026-12-01 18:40:48 UTC  CROP  P16 P16_c01.jpg scan_box=826,1228,1200,1327 size=700x185
2026-12-01 18:40:48 UTC  CROP  P19 P19_c01.jpg scan_box=834,1350,1057,1479 size=700x405
2026-12-01 18:40:49 UTC  CROP  P22 P22_c01.jpg scan_box=1382,1646,1557,1744 size=700x392
2026-12-01 18:40:49 UTC  CROP  P24 P24_c01.jpg scan_box=852,2124,979,2198 size=700x408
2026-12-01 18:40:49 UTC  CROP  P24 P24_c02.jpg scan_box=436,2062,847,2289 size=700x387
2026-12-01 18:40:50 UTC  CROP  P03 P03_c03.jpg scan_box=1538,350,1651,428 size=700x483
2026-12-01 18:41:38 UTC  READINGS  places=17 letters=30 seen_sha256=daa710ac06737403c6ea1d4aa85068f0a7dee57d001769fda3d76a7e605062ea
2026-12-01 18:44:14 UTC  APPLY  places=17 changed=13 page_sha256=0dd0f4a23f74b87bdab4a8a4163ad34544ac4d72c87f509fd3f9e09db387e5eb answers_sha256=31f6fdb71159decbba0fc0a609758cbe276cb6362a4c05ebe9cde1b2707c524e unknown_commands=0
2026-12-01 18:44:16 UTC  DONE  all conditions hold
```
