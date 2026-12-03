# How the run worked: Q57_07_57_054

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_07_57_054

Page: cote 57, scan 54. Written by tools/done.py from out/progress.log, 2026-12-03 14:16:29 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 1 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 7 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:09:58 UTC  PLACES  places=13 pictures=7 his=0 placed_by_map=23
2026-12-03 14:11:18 UTC  CROP  P05 P05_c01.jpg scan_box=578,310,1033,416 size=700x163
2026-12-03 14:11:18 UTC  CROP  P06 P06_c01.jpg scan_box=1347,300,1500,370 size=700x320
2026-12-03 14:11:18 UTC  CROP  P07 P07_c01.jpg scan_box=364,569,537,632 size=700x255
2026-12-03 14:11:18 UTC  CROP  P08 P08_c01.jpg scan_box=1351,928,1472,990 size=700x359
2026-12-03 14:11:18 UTC  CROP  P09 P09_c01.jpg scan_box=438,1034,619,1150 size=700x449
2026-12-03 14:11:18 UTC  CROP  P10 P10_c01.jpg scan_box=948,1035,1093,1105 size=700x338
2026-12-03 14:11:19 UTC  CROP  P12 P12_c01.jpg scan_box=420,1196,764,1275 size=700x161
2026-12-03 14:11:19 UTC  CROP  P13 P13_c01.jpg scan_box=937,1196,1029,1263 size=700x510
2026-12-03 14:11:19 UTC  CROP  P14 P14_c01.jpg scan_box=420,1296,842,1371 size=700x124
2026-12-03 14:11:19 UTC  CROP  P17 P17_c01.jpg scan_box=1113,1505,1199,1566 size=700x497
2026-12-03 14:11:19 UTC  CROP  P21 P21_c01.jpg scan_box=1518,1708,1600,1753 size=700x384
2026-12-03 14:11:19 UTC  CROP  P23 P23_c01.jpg scan_box=1441,2055,1532,2113 size=700x446
2026-12-03 14:11:20 UTC  CROP  P25 P25_c01.jpg scan_box=30,666,488,1234 size=564x700 on=page.jpg
2026-12-03 14:11:20 UTC  CROP  P25 P25_c02.jpg scan_box=15,1112,495,1592 size=700x700 on=page.jpg
2026-12-03 14:11:38 UTC  CROP  P07 P07_c02.jpg scan_box=471,569,591,624 size=700x321
2026-12-03 14:13:22 UTC  READINGS  places=13 letters=26 seen_sha256=23d48b67d2099b463c9228b7104c24f68c7a8c60c2cdc1ae80fceb6d1ef08702
2026-12-03 14:16:29 UTC  APPLY  places=13 changed=8 page_sha256=7a22e7f025734ea5754449d0ae3bd749f89c49ce423aec9447c622eb76e847d5 answers_sha256=c7ce995210a56cb7fabdb2555fdc64dda10152ed649180978fe9b958e23342b5 unknown_commands=0
2026-12-03 14:16:29 UTC  DONE  all conditions hold
```
