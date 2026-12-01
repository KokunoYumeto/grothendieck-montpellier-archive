# How the run worked: FIXA61_83_034

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA61_83_034

Page: cote 83, scan 34. Written by tools/done.py from out/progress.log, 2026-12-01 15:44:07 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 1 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| SKELETON | 1 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 9 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 15:14:19 UTC  PLACES  places=14 pictures=3 his=0 placed_by_map=12
2026-12-01 15:14:45 UTC  CROP  P01 P01_c01.jpg scan_box=493,161,861,273 size=700x213 on=G01
2026-12-01 15:14:45 UTC  CROP  P01 P01_c02.jpg scan_box=905,150,1222,267 size=700x258 on=G01
2026-12-01 15:14:45 UTC  CROP  P01 P01_c03.jpg scan_box=1222,152,1459,263 size=700x328 on=G01
2026-12-01 15:14:45 UTC  CROP  P02 P02_c01.jpg scan_box=496,356,761,435 size=700x209 on=G01
2026-12-01 15:14:45 UTC  CROP  P02 P02_c02.jpg scan_box=945,347,1276,475 size=700x271 on=G01
2026-12-01 15:14:45 UTC  CROP  P03 P03_c01.jpg scan_box=541,493,713,563 size=700x285 on=G01
2026-12-01 15:14:45 UTC  CROP  P04 P04_c01.jpg scan_box=517,652,1433,781 size=700x99
2026-12-01 15:14:45 UTC  CROP  P05 P05_c01.jpg scan_box=481,784,1250,973 size=700x172
2026-12-01 15:14:45 UTC  CROP  P06 P06_c01.jpg scan_box=652,987,944,1101 size=700x273
2026-12-01 15:14:45 UTC  CROP  P07 P07_c01.jpg scan_box=985,991,1091,1070 size=700x522
2026-12-01 15:14:45 UTC  CROP  P08 P08_c01.jpg scan_box=542,1091,1245,1188 size=700x97
2026-12-01 15:14:45 UTC  CROP  P08 P08_c02.jpg scan_box=552,1211,1044,1410 size=700x283
2026-12-01 15:14:45 UTC  CROP  P09 P09_c01.jpg scan_box=418,1423,818,1628 size=700x359
2026-12-01 15:14:46 UTC  CROP  P09 P09_c02.jpg scan_box=811,1396,1449,1621 size=700x247
2026-12-01 15:14:46 UTC  CROP  P11 P11_c01.jpg scan_box=266,1895,812,2027 size=700x169
2026-12-01 15:14:46 UTC  CROP  P11 P11_c02.jpg scan_box=844,1880,1190,2040 size=700x324
2026-12-01 15:14:46 UTC  CROP  P12 P12_c01.jpg scan_box=402,2155,478,2229 size=700x682
2026-12-01 15:14:46 UTC  CROP  P14 P14_c01.jpg scan_box=415,2211,657,2293 size=700x237
2026-12-01 15:14:46 UTC  CROP  P15 P15_c01.jpg scan_box=27,206,221,479 size=497x700 on=G01
2026-12-01 15:14:46 UTC  CROP  P15 P15_c02.jpg scan_box=102,36,291,248 size=624x700 on=G01
2026-12-01 15:14:46 UTC  CROP  P16 P16_c01.jpg scan_box=11,1529,260,1768 size=700x672 on=G03
2026-12-01 15:14:46 UTC  CROP  P16 P16_c02.jpg scan_box=12,1651,355,1931 size=700x571 on=G03
2026-12-01 15:15:37 UTC  READINGS  places=14 letters=24 seen_sha256=b9488cfbd66e10b049841ffce62e50711634b3d7dad493c720d19c0bb7340365
2026-12-01 15:16:05 UTC  CROP  P16 P16_c03.jpg scan_box=20,1573,476,1917 size=700x528 on=page.jpg
2026-12-01 15:16:05 UTC  CROP  P07 P07_c02.jpg scan_box=996,1004,1072,1064 size=700x553 on=G02
2026-12-01 15:17:18 UTC  APPLY-STOPPED  rows P01 and P15 cover the same stretch of the page; decide them as one: give both the same reading of the whole stretch.
2026-12-01 15:17:41 UTC  APPLY  places=14 changed=4 page_sha256=468ce9f66b99d21fa3a3eb050ff8e5d6254b2e8a38d24a71eaf381cf1b2f7fb0 answers_sha256=98b5bf7591eafe4f77d32ba1015eac7d500b04bc1bd70d3dace3e9b4cf2516fc unknown_commands=0
2026-12-01 15:17:54 UTC  DONE  all conditions hold
2026-12-01 15:44:07 UTC  DONE  all conditions hold
```
