# How the run worked: Q137_08_137_033

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q137_08_137_033

Page: cote 137, scan 33. Written by tools/done.py from out/progress.log, 2026-12-03 14:22:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 11 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 13 |

| confidence | places |
|---|---|
| high | 17 |
| medium | 5 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:16:51 UTC  PLACES  places=22 pictures=6 his=0 placed_by_map=27
2026-12-03 14:17:41 UTC  CROP  P01 P01_c01.jpg scan_box=1053,71,1388,159 size=700x184
2026-12-03 14:17:41 UTC  CROP  P02 P02_c01.jpg scan_box=513,255,822,454 size=700x451
2026-12-03 14:17:41 UTC  CROP  P02 P02_c02.jpg scan_box=692,277,1102,465 size=700x321
2026-12-03 14:17:41 UTC  CROP  P02 P02_c03.jpg scan_box=463,443,862,531 size=700x154
2026-12-03 14:17:42 UTC  CROP  P02 P02_c04.jpg scan_box=936,424,1452,526 size=700x138
2026-12-03 14:17:42 UTC  CROP  P03 P03_c01.jpg scan_box=865,530,1030,595 size=700x276
2026-12-03 14:17:42 UTC  CROP  P06 P06_c01.jpg scan_box=531,784,1039,895 size=700x153
2026-12-03 14:17:42 UTC  CROP  P07 P07_c01.jpg scan_box=453,991,1078,1069 size=700x87
2026-12-03 14:17:42 UTC  CROP  P08 P08_c01.jpg scan_box=489,1051,758,1137 size=700x224
2026-12-03 14:17:42 UTC  CROP  P11 P11_c01.jpg scan_box=1133,1166,1363,1254 size=700x268
2026-12-03 14:17:43 UTC  CROP  P12 P12_c01.jpg scan_box=305,1338,454,1431 size=700x437
2026-12-03 14:17:43 UTC  CROP  P13 P13_c01.jpg scan_box=727,1313,814,1394 size=700x652
2026-12-03 14:17:43 UTC  CROP  P14 P14_c01.jpg scan_box=895,1271,1313,1356 size=700x142
2026-12-03 14:17:43 UTC  CROP  P15 P15_c01.jpg scan_box=1332,1308,1427,1386 size=700x575
2026-12-03 14:17:43 UTC  CROP  P17 P17_c01.jpg scan_box=1010,1435,1109,1496 size=700x431
2026-12-03 14:17:44 UTC  CROP  P18 P18_c01.jpg scan_box=459,1489,746,1572 size=700x202
2026-12-03 14:17:44 UTC  CROP  P19 P19_c01.jpg scan_box=737,1529,809,1589 size=700x583
2026-12-03 14:17:44 UTC  CROP  P20 P20_c01.jpg scan_box=618,1578,917,1665 size=700x204
2026-12-03 14:17:44 UTC  CROP  P21 P21_c01.jpg scan_box=836,1620,911,1700 size=656x700
2026-12-03 14:17:44 UTC  CROP  P22 P22_c01.jpg scan_box=620,1744,823,1835 size=700x314
2026-12-03 14:17:44 UTC  CROP  P23 P23_c01.jpg scan_box=1283,1682,1414,1796 size=700x609
2026-12-03 14:17:45 UTC  CROP  P24 P24_c01.jpg scan_box=323,1943,519,2032 size=700x318
2026-12-03 14:17:45 UTC  CROP  P25 P25_c01.jpg scan_box=512,1961,621,2014 size=700x340
2026-12-03 14:17:45 UTC  CROP  P26 P26_c01.jpg scan_box=515,2097,776,2170 size=700x196
2026-12-03 14:17:45 UTC  CROP  P27 P27_c01.jpg scan_box=1224,2089,1340,2181 size=700x555
2026-12-03 14:18:54 UTC  READINGS  places=22 letters=39 seen_sha256=74b4823b41bc6c212954e4c0f7fe929b42053e1658ba3a1d2e184a0c7bee74b8
2026-12-03 14:19:57 UTC  CROP  P02 P02_c05.jpg scan_box=650,333,775,414 size=700x454
2026-12-03 14:22:13 UTC  APPLY  places=22 changed=13 page_sha256=b3426f6cecd39a967492a9198e71457f5a053fedec92c3b94b7c46194aaece8c answers_sha256=68ef83b13bb5feb0ce1a74ce63a219afa17d2bc2d97a65bf9240f54c29baf546 unknown_commands=0
2026-12-03 14:22:13 UTC  DONE  all conditions hold
```
