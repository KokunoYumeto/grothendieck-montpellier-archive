# How the run worked: Q33_06_33_092

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q33_06_33_092

Page: cote 33, scan 92. Written by tools/done.py from out/progress.log, 2026-12-02 10:06:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 29 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 7 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| PLAIN | 1 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 13 |

| confidence | places |
|---|---|
| high | 19 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| changed, without a close-up | 1 |
| kept, on a close-up | 10 |
| kept, without a close-up | 1 |

Changed without a close-up: P22 (none (M01 x1.00)).

## The log

```
2026-12-02 09:47:15 UTC  PLACES  places=22 pictures=5 his=0 placed_by_map=13
2026-12-02 09:48:52 UTC  CROP  P01 P01_c01.jpg scan_box=1404,89,1496,169 size=700x609
2026-12-02 09:48:52 UTC  CROP  P02 P02_c01.jpg scan_box=1499,112,1634,181 size=700x358
2026-12-02 09:48:52 UTC  CROP  P03 P03_c01.jpg scan_box=227,238,341,348 size=700x675
2026-12-02 09:48:53 UTC  CROP  P04 P04_c01.jpg scan_box=361,232,735,345 size=700x211
2026-12-02 09:48:53 UTC  CROP  P05 P05_c01.jpg scan_box=746,235,1323,345 size=700x133
2026-12-02 09:48:53 UTC  CROP  P06 P06_c01.jpg scan_box=433,327,662,440 size=700x345 on=G01
2026-12-02 09:48:53 UTC  CROP  P07 P07_c01.jpg scan_box=1143,335,1263,433 size=700x572 on=G01
2026-12-02 09:48:53 UTC  CROP  P09 P09_c01.jpg scan_box=83,464,343,789 size=560x700 on=page.jpg
2026-12-02 09:48:53 UTC  CROP  P10 P10_c01.jpg scan_box=554,531,804,648 size=700x328 on=G01
2026-12-02 09:48:53 UTC  CROP  P10 P10_c02.jpg scan_box=886,530,1176,647 size=700x282 on=G01
2026-12-02 09:48:54 UTC  CROP  P11 P11_c01.jpg scan_box=540,703,788,803 size=700x282 on=G02
2026-12-02 09:48:54 UTC  CROP  P11 P11_c02.jpg scan_box=858,691,1111,797 size=700x293 on=G02
2026-12-02 09:48:54 UTC  CROP  P11 P11_c03.jpg scan_box=540,795,786,929 size=700x381
2026-12-02 09:48:54 UTC  CROP  P11 P11_c04.jpg scan_box=860,782,1112,916 size=700x372
2026-12-02 09:48:54 UTC  CROP  P12 P12_c01.jpg scan_box=170,983,456,1124 size=700x345
2026-12-02 09:48:54 UTC  CROP  P12 P12_c02.jpg scan_box=473,977,716,1128 size=700x435
2026-12-02 09:48:54 UTC  CROP  P13 P13_c01.jpg scan_box=182,1138,439,1280 size=700x387
2026-12-02 09:48:55 UTC  CROP  P13 P13_c02.jpg scan_box=484,1131,722,1273 size=700x418
2026-12-02 09:48:55 UTC  CROP  P14 P14_c01.jpg scan_box=898,1121,1455,1232 size=700x139
2026-12-02 09:48:55 UTC  CROP  P15 P15_c01.jpg scan_box=211,1531,321,1651 size=642x700
2026-12-02 09:48:55 UTC  CROP  P16 P16_c01.jpg scan_box=358,1638,850,1781 size=700x203
2026-12-02 09:48:55 UTC  CROP  P16 P16_c02.jpg scan_box=1110,1590,1566,1722 size=700x203
2026-12-02 09:48:55 UTC  CROP  P16 P16_c03.jpg scan_box=442,1782,810,1928 size=700x278
2026-12-02 09:48:55 UTC  CROP  P16 P16_c04.jpg scan_box=843,1774,1322,1910 size=700x199
2026-12-02 09:48:56 UTC  CROP  P17 P17_c01.jpg scan_box=82,1671,294,1896 size=660x700
2026-12-02 09:48:56 UTC  CROP  P18 P18_c01.jpg scan_box=1331,916,1647,1134 size=700x483 on=G03
2026-12-02 09:48:56 UTC  CROP  P19 P19_c01.jpg scan_box=18,894,166,1138 size=425x700 on=G03
2026-12-02 09:48:56 UTC  CROP  P20 P20_c01.jpg scan_box=1309,518,1652,663 size=700x296 on=G01
2026-12-02 09:48:56 UTC  CROP  P21 P21_c01.jpg scan_box=161,781,432,905 size=700x320 on=G03
2026-12-02 09:50:53 UTC  READINGS  places=22 letters=43 seen_sha256=37acc42e5301cb35d7d0d9f1b0ba543b2e257ca1954036c72324ee4200984626
2026-12-02 09:53:40 UTC  APPLY  places=22 changed=11 page_sha256=29a7f320ee9c73cfd367c67932ff3dd2b9e441c696281b86c6f0bb48d22d99c6 answers_sha256=c7dd2ab4eaa032af58a0d6d4d06a1a7791caf0a59418853764d22b78c846c883 unknown_commands=0
2026-12-02 09:53:40 UTC  DONE  all conditions hold
2026-12-02 09:56:36 UTC  APPLY  places=22 changed=11 page_sha256=159a770dbd708349551b1274fb9d713ca9759fee0703d5d9b6ad1a3e17e3a3f6 answers_sha256=479398db407945eb20758b099903255e1a63e85090328e483e4965fadbee0366 unknown_commands=0
2026-12-02 09:56:36 UTC  DONE  all conditions hold
2026-12-02 10:06:40 UTC  DONE  all conditions hold
```
