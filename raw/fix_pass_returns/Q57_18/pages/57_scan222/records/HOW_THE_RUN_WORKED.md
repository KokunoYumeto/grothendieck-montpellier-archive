# How the run worked: Q57_18_57_222

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_18_57_222

Page: cote 57, scan 222. Written by tools/done.py from out/progress.log, 2026-12-03 14:37:52 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 5 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 3 |
| SENSE | 1 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 11 |
| low | 5 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 14 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:22:24 UTC  PLACES  places=21 pictures=5 his=0 placed_by_map=26
2026-12-03 14:23:16 UTC  CROP  P01 P01_c01.jpg scan_box=218,63,299,160 size=585x700
2026-12-03 14:23:16 UTC  CROP  P02 P02_c01.jpg scan_box=217,158,322,232 size=700x493
2026-12-03 14:23:16 UTC  CROP  P02 P02_c02.jpg scan_box=49,341,422,447 size=700x199
2026-12-03 14:23:16 UTC  CROP  P03 P03_c01.jpg scan_box=1186,274,1432,374 size=700x285
2026-12-03 14:23:16 UTC  CROP  P05 P05_c01.jpg scan_box=864,630,1425,825 size=700x243
2026-12-03 14:23:17 UTC  CROP  P07 P07_c01.jpg scan_box=749,1042,862,1132 size=700x558
2026-12-03 14:23:17 UTC  CROP  P08 P08_c01.jpg scan_box=1143,1042,1272,1129 size=700x472
2026-12-03 14:23:17 UTC  CROP  P09 P09_c01.jpg scan_box=627,1130,917,1212 size=700x198
2026-12-03 14:23:17 UTC  CROP  P10 P10_c01.jpg scan_box=985,1134,1066,1228 size=603x700
2026-12-03 14:23:17 UTC  CROP  P11 P11_c01.jpg scan_box=992,1253,1103,1303 size=700x315
2026-12-03 14:23:17 UTC  CROP  P14 P14_c01.jpg scan_box=1346,1607,1648,1683 size=700x176
2026-12-03 14:23:18 UTC  CROP  P15 P15_c01.jpg scan_box=437,1638,605,1720 size=700x342
2026-12-03 14:23:18 UTC  CROP  P16 P16_c01.jpg scan_box=667,1639,859,1720 size=700x295
2026-12-03 14:23:18 UTC  CROP  P17 P17_c01.jpg scan_box=917,1638,1240,1734 size=700x208
2026-12-03 14:23:18 UTC  CROP  P21 P21_c01.jpg scan_box=832,1842,1263,1929 size=700x141
2026-12-03 14:23:18 UTC  CROP  P22 P22_c01.jpg scan_box=1422,1853,1493,1915 size=700x611
2026-12-03 14:23:18 UTC  CROP  P23 P23_c01.jpg scan_box=1491,1848,1632,1925 size=700x382
2026-12-03 14:23:19 UTC  CROP  P24 P24_c01.jpg scan_box=472,1925,1167,2005 size=700x81
2026-12-03 14:23:19 UTC  CROP  P26 P26_c01.jpg scan_box=1388,2036,1680,2127 size=700x218
2026-12-03 14:23:19 UTC  CROP  P27 P27_c01.jpg scan_box=93,1760,350,1843 size=700x226 on=G05
2026-12-03 14:23:19 UTC  CROP  P28 P28_c01.jpg scan_box=94,1840,343,1919 size=700x222 on=G05
2026-12-03 14:23:19 UTC  CROP  P29 P29_c01.jpg scan_box=116,2020,368,2115 size=700x264 on=G05
2026-12-03 14:24:27 UTC  READINGS  places=21 letters=41 seen_sha256=d311aa3940c955b185c669f61cb9aca0962676465cb1ac7edd91771b2a442ce9
2026-12-03 14:25:06 UTC  CROP  P03 P03_c02.jpg scan_box=971,287,1193,363 size=700x240
2026-12-03 14:25:06 UTC  CROP  P24 P24_c02.jpg scan_box=123,2013,364,2116 size=700x299
2026-12-03 14:27:06 UTC  APPLY  places=21 changed=7 page_sha256=4c9051f362dcc95d7fbdca7846d1c0ac27be8f0956fe1a36697630c7f2886d83 answers_sha256=d386f5dd6fcd19f38519004d51db9e58b6b70032ee59570abef502b74b4e1e0f unknown_commands=0
2026-12-03 14:27:06 UTC  DONE  all conditions hold
2026-12-03 14:37:52 UTC  DONE  all conditions hold
```
