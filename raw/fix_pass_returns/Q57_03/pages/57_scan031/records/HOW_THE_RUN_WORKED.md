# How the run worked: Q57_03_57_031

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_03_57_031

Page: cote 57, scan 31. Written by tools/done.py from out/progress.log, 2026-12-03 14:20:06 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 27 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

27 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 5 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 9 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 4 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 18 |
| low | 3 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 19 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:11:49 UTC  PLACES  places=27 pictures=5 his=0 placed_by_map=34
2026-12-03 14:13:22 UTC  CROP  P01 P01_c01.jpg scan_box=193,125,275,206 size=700x691
2026-12-03 14:13:22 UTC  CROP  P03 P03_c01.jpg scan_box=518,189,860,297 size=700x221
2026-12-03 14:13:22 UTC  CROP  P04 P04_c01.jpg scan_box=472,349,562,399 size=700x389
2026-12-03 14:13:22 UTC  CROP  P05 P05_c01.jpg scan_box=571,344,662,395 size=700x392
2026-12-03 14:13:22 UTC  CROP  P06 P06_c01.jpg scan_box=636,340,1496,398 size=700x47
2026-12-03 14:13:22 UTC  CROP  P07 P07_c01.jpg scan_box=640,381,950,461 size=700x181
2026-12-03 14:13:22 UTC  CROP  P08 P08_c01.jpg scan_box=1388,409,1633,492 size=700x237
2026-12-03 14:13:23 UTC  CROP  P09 P09_c01.jpg scan_box=490,466,569,525 size=700x523
2026-12-03 14:13:23 UTC  CROP  P10 P10_c01.jpg scan_box=1022,458,1147,537 size=700x442
2026-12-03 14:13:23 UTC  CROP  P11 P11_c01.jpg scan_box=1162,449,1587,532 size=700x137
2026-12-03 14:13:23 UTC  CROP  P12 P12_c01.jpg scan_box=192,556,270,624 size=700x610
2026-12-03 14:13:23 UTC  CROP  P16 P16_c01.jpg scan_box=1332,796,1666,948 size=700x319 on=G02
2026-12-03 14:13:23 UTC  CROP  P18 P18_c01.jpg scan_box=1406,952,1585,1023 size=700x278
2026-12-03 14:13:23 UTC  CROP  P19 P19_c01.jpg scan_box=595,1027,708,1103 size=700x471
2026-12-03 14:13:24 UTC  CROP  P20 P20_c01.jpg scan_box=1419,1029,1550,1092 size=700x337
2026-12-03 14:13:24 UTC  CROP  P22 P22_c01.jpg scan_box=589,1621,848,1703 size=700x222
2026-12-03 14:13:24 UTC  CROP  P24 P24_c01.jpg scan_box=380,1834,516,1901 size=700x345
2026-12-03 14:13:24 UTC  CROP  P25 P25_c01.jpg scan_box=756,1830,920,1884 size=700x230
2026-12-03 14:13:24 UTC  CROP  P26 P26_c01.jpg scan_box=1377,1784,1608,1871 size=700x264
2026-12-03 14:13:25 UTC  CROP  P27 P27_c01.jpg scan_box=994,1878,1215,1949 size=700x225
2026-12-03 14:13:25 UTC  CROP  P28 P28_c01.jpg scan_box=282,1990,439,2055 size=700x290
2026-12-03 14:13:25 UTC  CROP  P29 P29_c01.jpg scan_box=417,1946,659,2040 size=700x272
2026-12-03 14:13:25 UTC  CROP  P31 P31_c01.jpg scan_box=293,2055,644,2123 size=700x136
2026-12-03 14:13:25 UTC  CROP  P32 P32_c01.jpg scan_box=1201,2027,1360,2111 size=700x370
2026-12-03 14:13:25 UTC  CROP  P33 P33_c01.jpg scan_box=1427,2052,1498,2107 size=700x542
2026-12-03 14:13:25 UTC  CROP  P35 P35_c01.jpg scan_box=17,358,302,634 size=700x678 on=G01
2026-12-03 14:13:26 UTC  CROP  P36 P36_c01.jpg scan_box=1257,167,1696,386 size=700x349 on=G01
2026-12-03 14:15:05 UTC  READINGS  places=27 letters=52 seen_sha256=ce7edce5c0f77799a96229626d77002e2d5fe43f900963ad58c1ae122bb1059c
2026-12-03 14:17:58 UTC  CROP  P36 P36_c02.jpg scan_box=1469,216,1584,293 size=700x469 on=G01
2026-12-03 14:20:06 UTC  APPLY  places=27 changed=8 page_sha256=4b8075c395f77e0f294312c9b9a3786075db8b4f9bb1495b13bef73de572ebe4 answers_sha256=5ce7c2560eb83255d63e02857d5a75298c57ecc0b00aa9639afd60d5484d28a7 unknown_commands=0
2026-12-03 14:20:06 UTC  DONE  all conditions hold
```
