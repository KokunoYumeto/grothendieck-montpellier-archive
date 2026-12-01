# How the run worked: N34_08_34_094

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run N34_08_34_094

Page: cote 34, scan 94. Written by tools/done.py from out/progress.log, 2026-12-01 18:06:58 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 5 |
| open | 2 |

| decided by | places |
|---|---|
| PAGE | 4 |
| PLAIN | 1 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 14 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 17:57:41 UTC  PLACES  places=17 pictures=4 his=0 placed_by_map=23
2026-12-01 17:59:05 UTC  CROP  P01 P01_c01.jpg scan_box=562,55,786,141 size=700x269
2026-12-01 17:59:05 UTC  CROP  P01 P01_c02.jpg scan_box=918,43,1333,157 size=700x192
2026-12-01 17:59:05 UTC  CROP  P03 P03_c01.jpg scan_box=592,219,914,341 size=700x265
2026-12-01 17:59:05 UTC  CROP  P03 P03_c02.jpg scan_box=902,217,1219,341 size=700x274
2026-12-01 17:59:06 UTC  CROP  P03 P03_c03.jpg scan_box=1223,218,1666,345 size=700x201
2026-12-01 17:59:06 UTC  CROP  P04 P04_c01.jpg scan_box=727,318,1003,417 size=700x251
2026-12-01 17:59:06 UTC  CROP  P05 P05_c01.jpg scan_box=1008,319,1101,385 size=700x497
2026-12-01 17:59:06 UTC  CROP  P06 P06_c01.jpg scan_box=1545,317,1666,388 size=700x411
2026-12-01 17:59:06 UTC  CROP  P09 P09_c01.jpg scan_box=446,408,581,467 size=700x306
2026-12-01 17:59:07 UTC  CROP  P12 P12_c01.jpg scan_box=1284,397,1620,496 size=700x206
2026-12-01 17:59:07 UTC  CROP  P17 P17_c01.jpg scan_box=599,674,904,775 size=700x232
2026-12-01 17:59:07 UTC  CROP  P19 P19_c01.jpg scan_box=718,782,1046,895 size=700x241
2026-12-01 17:59:08 UTC  CROP  P19 P19_c02.jpg scan_box=695,886,1091,989 size=700x182
2026-12-01 17:59:08 UTC  CROP  P19 P19_c03.jpg scan_box=1068,879,1570,987 size=700x151
2026-12-01 17:59:09 UTC  CROP  P21 P21_c01.jpg scan_box=309,1158,425,1255 size=700x585
2026-12-01 17:59:09 UTC  CROP  P24 P24_c01.jpg scan_box=975,1170,1313,1294 size=700x257
2026-12-01 17:59:09 UTC  CROP  P27 P27_c01.jpg scan_box=991,1446,1136,1516 size=700x338
2026-12-01 17:59:10 UTC  CROP  P28 P28_c01.jpg scan_box=706,1538,974,1621 size=700x217
2026-12-01 17:59:10 UTC  CROP  P30 P30_c01.jpg scan_box=1491,1600,1586,1687 size=700x641
2026-12-01 17:59:10 UTC  CROP  P38 P38_c01.jpg scan_box=319,2021,928,2147 size=700x145 on=page.jpg
2026-12-01 17:59:11 UTC  CROP  P38 P38_c02.jpg scan_box=916,1976,1586,2147 size=700x179 on=page.jpg
2026-12-01 18:00:10 UTC  READINGS  places=17 letters=31 seen_sha256=eba8a67eed861df4e0f23764dc61b5858ece428178231a93d4e87dbf0721a41c
2026-12-01 18:01:25 UTC  CROP  P28 P28_c02.jpg scan_box=856,1554,961,1592 size=700x253
2026-12-01 18:02:34 UTC  APPLY  places=17 changed=9 page_sha256=6c8a17a036d8d6660dca36b5358c4a1f418ae5857e78fc2b0f1f0b3e664d0e2f answers_sha256=83fc124acd5bb008f8f2bbd8e35a2e18e5684e90895b5746c1b5d8f0de3f1a4f unknown_commands=0
2026-12-01 18:02:34 UTC  DONE  all conditions hold
2026-12-01 18:06:58 UTC  DONE  all conditions hold
```
