# How the run worked: Q156x9_16_156-9_078

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x9_16_156-9_078

Page: cote 156-9, scan 78. Written by tools/done.py from out/progress.log, 2026-12-03 11:59:54 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 8 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| SENSE | 3 |
| SKELETON | 2 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 13 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-03 11:55:47 UTC  PLACES  places=20 pictures=4 his=0 placed_by_map=20
2026-12-03 11:56:53 UTC  CROP  P01 P01_c01.jpg scan_box=1046,235,1153,313 size=700x510
2026-12-03 11:56:53 UTC  CROP  P02 P02_c01.jpg scan_box=243,356,375,446 size=700x477
2026-12-03 11:56:54 UTC  CROP  P04 P04_c01.jpg scan_box=425,450,713,532 size=700x199
2026-12-03 11:56:54 UTC  CROP  P04 P04_c02.jpg scan_box=748,439,1002,513 size=700x204
2026-12-03 11:56:54 UTC  CROP  P05 P05_c01.jpg scan_box=1132,416,1226,506 size=700x670
2026-12-03 11:56:54 UTC  CROP  P06 P06_c01.jpg scan_box=788,499,844,589 size=436x700
2026-12-03 11:56:54 UTC  CROP  P07 P07_c01.jpg scan_box=1181,772,1350,892 size=700x497
2026-12-03 11:56:54 UTC  CROP  P08 P08_c01.jpg scan_box=901,860,1085,976 size=700x441
2026-12-03 11:56:54 UTC  CROP  P09 P09_c01.jpg scan_box=527,1026,606,1095 size=700x611
2026-12-03 11:56:55 UTC  CROP  P10 P10_c01.jpg scan_box=1241,970,1374,1055 size=700x447
2026-12-03 11:56:55 UTC  CROP  P11 P11_c01.jpg scan_box=289,1131,384,1214 size=700x612
2026-12-03 11:56:55 UTC  CROP  P12 P12_c01.jpg scan_box=588,1170,690,1263 size=700x638
2026-12-03 11:56:55 UTC  CROP  P13 P13_c01.jpg scan_box=296,1265,666,1357 size=700x174
2026-12-03 11:56:55 UTC  CROP  P14 P14_c01.jpg scan_box=456,1331,809,1432 size=700x200
2026-12-03 11:56:55 UTC  CROP  P14 P14_c02.jpg scan_box=1115,1300,1669,1423 size=700x155
2026-12-03 11:56:56 UTC  CROP  P15 P15_c01.jpg scan_box=299,1441,701,1605 size=700x286
2026-12-03 11:56:56 UTC  CROP  P16 P16_c01.jpg scan_box=547,1600,1107,1727 size=700x159
2026-12-03 11:56:56 UTC  CROP  P17 P17_c01.jpg scan_box=833,1870,952,1949 size=700x465
2026-12-03 11:56:56 UTC  CROP  P18 P18_c01.jpg scan_box=305,1975,406,2037 size=700x430
2026-12-03 11:56:56 UTC  CROP  P19 P19_c01.jpg scan_box=552,1960,719,2055 size=700x398
2026-12-03 11:56:56 UTC  CROP  P20 P20_c01.jpg scan_box=1287,1925,1397,1989 size=700x407
2026-12-03 11:56:56 UTC  CROP  P21 P21_c01.jpg scan_box=687,2030,833,2094 size=700x307
2026-12-03 11:57:54 UTC  READINGS  places=20 letters=39 seen_sha256=c2d567faf10db0461b40948b75a2ceba97c9387e0ca878e044244406c0f4425d
2026-12-03 11:59:53 UTC  APPLY  places=20 changed=12 page_sha256=321d0961d464bc48686bcaa4fdefa8b0276a976259a1eea45e13d5b1a2a713f6 answers_sha256=c24072893ed8b5f397f249be3856bd64825dc586f98343d247ff132d2f542f92 unknown_commands=0
2026-12-03 11:59:54 UTC  DONE  all conditions hold
```
