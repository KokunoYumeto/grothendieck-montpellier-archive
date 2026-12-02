# How the run worked: Q55_01_55_004

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q55_01_55_004

Page: cote 55, scan 4. Written by tools/done.py from out/progress.log, 2026-12-02 09:31:26 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 8 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| PLAIN | 1 |
| SENSE | 5 |
| SKELETON | 5 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 14 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 6 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:49:05 UTC  PLACES  places=17 pictures=5 his=0 placed_by_map=18
2026-12-02 08:50:28 UTC  CROP  P01 P01_c01.jpg scan_box=347,184,491,244 size=700x292
2026-12-02 08:50:28 UTC  CROP  P02 P02_c01.jpg scan_box=570,176,923,270 size=700x186
2026-12-02 08:50:28 UTC  CROP  P03 P03_c01.jpg scan_box=434,238,937,414 size=700x245
2026-12-02 08:50:28 UTC  CROP  P03 P03_c02.jpg scan_box=936,227,1264,414 size=700x399
2026-12-02 08:50:29 UTC  CROP  P04 P04_c01.jpg scan_box=471,634,546,672 size=700x355
2026-12-02 08:50:29 UTC  CROP  P05 P05_c01.jpg scan_box=595,616,865,688 size=700x187
2026-12-02 08:50:29 UTC  CROP  P06 P06_c01.jpg scan_box=1307,538,1495,610 size=700x268
2026-12-02 08:50:29 UTC  CROP  P08 P08_c01.jpg scan_box=340,999,446,1079 size=700x528
2026-12-02 08:50:29 UTC  CROP  P09 P09_c01.jpg scan_box=1020,1085,1465,1181 size=700x151
2026-12-02 08:50:29 UTC  CROP  P10 P10_c01.jpg scan_box=1518,1080,1720,1196 size=700x402
2026-12-02 08:50:29 UTC  CROP  P11 P11_c01.jpg scan_box=475,1356,561,1414 size=700x472
2026-12-02 08:50:30 UTC  CROP  P12 P12_c01.jpg scan_box=668,1326,989,1433 size=700x233
2026-12-02 08:50:30 UTC  CROP  P13 P13_c01.jpg scan_box=632,1511,1054,1609 size=700x163
2026-12-02 08:50:30 UTC  CROP  P14 P14_c01.jpg scan_box=729,1622,1300,1702 size=700x98
2026-12-02 08:50:30 UTC  CROP  P15 P15_c01.jpg scan_box=800,1710,1019,1801 size=700x291
2026-12-02 08:50:30 UTC  CROP  P16 P16_c01.jpg scan_box=695,1807,875,1877 size=700x272
2026-12-02 08:50:30 UTC  CROP  P17 P17_c01.jpg scan_box=369,1905,647,1977 size=700x181
2026-12-02 08:57:22 UTC  READINGS  places=17 letters=34 seen_sha256=e26eb27fac0688fb25e7327242e4d33f3bfa542ceeff0b1017f38c791d99e64b
2026-12-02 09:03:43 UTC  CROP  P03 P03_c03.jpg scan_box=349,356,409,418 size=677x700
2026-12-02 09:03:43 UTC  CROP  P09 P09_c02.jpg scan_box=1182,1076,1260,1151 size=700x673
2026-12-02 09:05:13 UTC  APPLY  places=17 changed=10 page_sha256=03a0de0acc1b0d2c988c0e6f97ea69f56cc84ba044870ffca6de21b13d635af8 answers_sha256=11f7fd53f8189267da9e315a5f9f17dba4706af078ac4af03dfac1e5957e2b80 unknown_commands=0
2026-12-02 09:05:14 UTC  DONE  all conditions hold
2026-12-02 09:31:26 UTC  DONE  all conditions hold
```
