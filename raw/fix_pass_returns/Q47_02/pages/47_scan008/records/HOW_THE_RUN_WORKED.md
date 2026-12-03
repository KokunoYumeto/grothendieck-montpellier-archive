# How the run worked: Q47_02_47_008

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q47_02_47_008

Page: cote 47, scan 8. Written by tools/done.py from out/progress.log, 2026-12-03 15:00:38 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 7 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 13 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:53:42 UTC  PLACES  places=18 pictures=6 his=0 placed_by_map=36
2026-12-03 14:55:09 UTC  CROP  P02 P02_c01.jpg scan_box=1330,403,1540,469 size=700x220
2026-12-03 14:55:10 UTC  CROP  P03 P03_c01.jpg scan_box=740,491,890,556 size=700x303
2026-12-03 14:55:10 UTC  CROP  P04 P04_c01.jpg scan_box=1124,481,1246,553 size=700x413
2026-12-03 14:55:10 UTC  CROP  P05 P05_c01.jpg scan_box=941,588,1165,657 size=700x216
2026-12-03 14:55:10 UTC  CROP  P06 P06_c01.jpg scan_box=771,664,972,749 size=700x296
2026-12-03 14:55:10 UTC  CROP  P07 P07_c01.jpg scan_box=1090,741,1211,803 size=700x359
2026-12-03 14:55:11 UTC  CROP  P08 P08_c01.jpg scan_box=1296,731,1576,801 size=700x175
2026-12-03 14:55:11 UTC  CROP  P09 P09_c01.jpg scan_box=288,861,385,928 size=700x484
2026-12-03 14:55:11 UTC  CROP  P16 P16_c01.jpg scan_box=1518,1245,1609,1319 size=700x569
2026-12-03 14:55:11 UTC  CROP  P17 P17_c01.jpg scan_box=699,1340,811,1415 size=700x469
2026-12-03 14:55:11 UTC  CROP  P21 P21_c01.jpg scan_box=823,1437,1368,1533 size=700x123 on=G04
2026-12-03 14:55:11 UTC  CROP  P22 P22_c01.jpg scan_box=262,1550,351,1668 size=528x700
2026-12-03 14:55:12 UTC  CROP  P27 P27_c01.jpg scan_box=918,1627,1156,1701 size=700x218
2026-12-03 14:55:12 UTC  CROP  P28 P28_c01.jpg scan_box=1222,1606,1617,1709 size=700x183
2026-12-03 14:55:12 UTC  CROP  P32 P32_c01.jpg scan_box=738,1767,1264,1856 size=700x118
2026-12-03 14:55:12 UTC  CROP  P34 P34_c01.jpg scan_box=895,1954,947,2016 size=587x700
2026-12-03 14:55:12 UTC  CROP  P36 P36_c01.jpg scan_box=865,2018,1036,2123 size=700x430
2026-12-03 14:55:54 UTC  CROP  P37 P37_c01.jpg scan_box=26,1714,358,1893 size=700x377 on=page.jpg
2026-12-03 14:55:54 UTC  CROP  X01 X01_c01.jpg scan_box=1202,2090,1449,2152 size=700x176 on=G05
2026-12-03 14:56:35 UTC  READINGS  places=18 letters=35 seen_sha256=bb12b16a9e6705bddcaa27ea678392997c9f1b0e04e9e628e17dde6c52c3cf3d
2026-12-03 14:58:22 UTC  CROP  X02 X02_c01.jpg scan_box=517,224,607,307 size=700x646 on=G01
2026-12-03 15:00:00 UTC  APPLY  places=18 changed=9 page_sha256=c4a58f66eb12376119f4b1a26866dcf820552477d4d61fba860a4aa306e7a7e6 answers_sha256=b614f722524f275bb07a9183460a988ade4bcfe44a16f64b57190a644939d723 unknown_commands=0
2026-12-03 15:00:00 UTC  DONE-NOT-YET  1 missing
2026-12-03 15:00:21 UTC  CROP  P38 P38_c01.jpg scan_box=1202,2090,1449,2152 size=700x176 on=G05
2026-12-03 15:00:37 UTC  APPLY  places=18 changed=9 page_sha256=c4a58f66eb12376119f4b1a26866dcf820552477d4d61fba860a4aa306e7a7e6 answers_sha256=b614f722524f275bb07a9183460a988ade4bcfe44a16f64b57190a644939d723 unknown_commands=0
2026-12-03 15:00:38 UTC  DONE  all conditions hold
```
