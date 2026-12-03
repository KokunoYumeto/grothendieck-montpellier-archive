# How the run worked: Q157x5_89_157-5_448

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_89_157-5_448

Page: cote 157-5, scan 448. Written by tools/done.py from out/progress.log, 2026-12-03 17:18:36 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:12:07 UTC  PLACES  places=9 pictures=4 his=0 placed_by_map=15
2026-12-03 17:12:54 UTC  CROP  P01 P01_c01.jpg scan_box=936,371,1048,465 size=700x588
2026-12-03 17:12:54 UTC  CROP  P02 P02_c01.jpg scan_box=420,921,705,1007 size=700x211
2026-12-03 17:12:54 UTC  CROP  P03 P03_c01.jpg scan_box=285,1036,385,1136 size=700x700
2026-12-03 17:12:54 UTC  CROP  P06 P06_c01.jpg scan_box=1199,1404,1641,1543 size=700x220
2026-12-03 17:12:54 UTC  CROP  P07 P07_c01.jpg scan_box=246,1548,476,1635 size=700x265
2026-12-03 17:12:54 UTC  CROP  P08 P08_c01.jpg scan_box=448,1695,681,1768 size=700x219 on=G04
2026-12-03 17:12:54 UTC  CROP  P09 P09_c01.jpg scan_box=850,1564,1165,1683 size=700x264
2026-12-03 17:12:55 UTC  CROP  P10 P10_c01.jpg scan_box=265,1741,697,1909 size=700x272
2026-12-03 17:12:55 UTC  CROP  P12 P12_c01.jpg scan_box=529,1913,686,2015 size=700x455
2026-12-03 17:14:22 UTC  CROP  P01 P01_c02.jpg scan_box=760,381,938,550 size=700x665
2026-12-03 17:14:22 UTC  CROP  P06 P06_c02.jpg scan_box=1217,1293,1634,1515 size=700x373
2026-12-03 17:14:22 UTC  CROP  P08 P08_c02.jpg scan_box=516,1684,708,1764 size=700x292 on=G04
2026-12-03 17:15:21 UTC  READINGS  places=9 letters=9 seen_sha256=b013b43170d121ee638483de23ddc7b5390314df3b3f6dfd5d276152af4fbfa5
2026-12-03 17:18:35 UTC  APPLY  places=9 changed=7 page_sha256=fd5e7939730c21f1414cec96a2f8d92586a422d17b2915830366fccb7a7c7ad0 answers_sha256=4cdb30f880443061118c305347823cac90c599f78fc5db69a5c87f3d06d9e52d unknown_commands=0
2026-12-03 17:18:36 UTC  DONE  all conditions hold
```
