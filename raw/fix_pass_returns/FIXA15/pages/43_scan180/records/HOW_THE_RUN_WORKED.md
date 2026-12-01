# How the run worked: FIXA15_43_180

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA15_43_180

Page: cote 43, scan 180. Written by tools/done.py from out/progress.log, 2026-12-01 11:20:11 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 12 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 6 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 10 |
| low | 2 |
| medium | 9 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 10:39:56 UTC  PLACES  places=21 pictures=5 his=0 placed_by_map=21
2026-12-01 10:40:56 UTC  CROP  P01 P01_c01.jpg scan_box=222,48,488,131 size=700x218
2026-12-01 10:40:56 UTC  CROP  P01 P01_c02.jpg scan_box=1099,64,1412,162 size=700x219
2026-12-01 10:40:56 UTC  CROP  P02 P02_c01.jpg scan_box=416,139,579,216 size=700x331
2026-12-01 10:40:56 UTC  CROP  P03 P03_c01.jpg scan_box=289,291,460,379 size=700x360
2026-12-01 10:40:56 UTC  CROP  P04 P04_c01.jpg scan_box=108,444,169,551 size=399x700
2026-12-01 10:40:56 UTC  CROP  P07 P07_c01.jpg scan_box=422,702,493,756 size=700x532
2026-12-01 10:40:56 UTC  CROP  P07 P07_c02.jpg scan_box=358,854,487,905 size=700x277
2026-12-01 10:40:57 UTC  CROP  P07 P07_c03.jpg scan_box=447,967,559,1029 size=700x388
2026-12-01 10:40:57 UTC  CROP  P08 P08_c01.jpg scan_box=1070,831,1268,883 size=700x184
2026-12-01 10:40:57 UTC  CROP  P09 P09_c01.jpg scan_box=146,1113,276,1177 size=700x345 on=G03
2026-12-01 10:40:57 UTC  CROP  P11 P11_c01.jpg scan_box=155,1292,260,1358 size=700x440
2026-12-01 10:40:57 UTC  CROP  P12 P12_c01.jpg scan_box=641,1253,739,1349 size=700x686
2026-12-01 10:40:57 UTC  CROP  P13 P13_c01.jpg scan_box=714,1237,1120,1333 size=700x166
2026-12-01 10:40:57 UTC  CROP  P14 P14_c01.jpg scan_box=359,1330,1112,1482 size=700x141
2026-12-01 10:40:57 UTC  CROP  P14 P14_c02.jpg scan_box=599,1375,1110,1478 size=700x141
2026-12-01 10:40:57 UTC  CROP  P16 P16_c01.jpg scan_box=421,1575,777,1648 size=700x144
2026-12-01 10:40:58 UTC  CROP  P18 P18_c01.jpg scan_box=147,1708,302,1776 size=700x307 on=G05
2026-12-01 10:40:58 UTC  CROP  P19 P19_c01.jpg scan_box=324,1747,614,1857 size=700x266 on=G05
2026-12-01 10:40:58 UTC  CROP  P20 P20_c01.jpg scan_box=441,1947,547,2019 size=700x475
2026-12-01 10:40:58 UTC  CROP  P21 P21_c01.jpg scan_box=855,1877,989,1965 size=700x460
2026-12-01 10:40:58 UTC  CROP  P21 P21_c02.jpg scan_box=957,1838,1073,1912 size=700x447
2026-12-01 10:40:58 UTC  CROP  P21 P21_c03.jpg scan_box=1108,1945,1187,2011 size=700x585
2026-12-01 10:44:24 UTC  READINGS  places=21 letters=37 seen_sha256=3101489226c4defbcb58beb58d26b3fc5e3f1d9fe26e4a7e7a152e7a5f07c6de
2026-12-01 10:44:40 UTC  CROP  P14 P14_c03.jpg scan_box=593,1336,1110,1415 size=700x107
2026-12-01 10:44:40 UTC  CROP  P14 P14_c04.jpg scan_box=629,1391,1106,1491 size=700x147
2026-12-01 10:44:40 UTC  CROP  P17 P17_c01.jpg scan_box=880,1516,1125,1579 size=700x180
2026-12-01 10:44:40 UTC  CROP  P04 P04_c02.jpg scan_box=219,446,341,524 size=700x448
2026-12-01 10:44:41 UTC  CROP  P19 P19_c02.jpg scan_box=631,1758,802,1852 size=700x385 on=G05
2026-12-01 10:44:41 UTC  CROP  P07 P07_c04.jpg scan_box=303,764,429,811 size=700x261
2026-12-01 10:45:46 UTC  APPLY  places=21 changed=16 page_sha256=9a1e71e22c7a55994a4d0f818caa2f7c34cff79b787bfd1b164e6320436664ca answers_sha256=f9aa724c3632c9191b92ceccb9a47aeeed856066ae50f5416eeb148432c9aa44 unknown_commands=0
2026-12-01 10:45:55 UTC  DONE  all conditions hold
2026-12-01 11:20:11 UTC  DONE  all conditions hold
```
