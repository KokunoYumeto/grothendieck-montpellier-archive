# How the run worked: FIXW01_34_029

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXW01_34_029

Page: cote 34, scan 29. Written by tools/done.py from out/progress.log, 2026-11-30 13:33:03 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 7 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 5 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 6 |
| SKELETON | 2 |
| STROKE | 13 |

| confidence | places |
|---|---|
| high | 14 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## The log

```
2026-11-30 13:06:55 UTC  PLACES  places=21 pictures=8 his=0 placed_by_map=19
2026-11-30 13:07:19 UTC  CROP  P01 P01_c01.jpg scan_box=213,37,338,116 size=700x442
2026-11-30 13:07:19 UTC  CROP  P01 P01_c02.jpg scan_box=995,43,1247,118 size=700x208
2026-11-30 13:07:20 UTC  CROP  P02 P02_c01.jpg scan_box=709,224,805,307 size=700x605
2026-11-30 13:07:20 UTC  CROP  P03 P03_c01.jpg scan_box=1118,409,1424,520 size=700x254
2026-11-30 13:07:20 UTC  CROP  P03 P03_c02.jpg scan_box=1415,404,1644,526 size=700x373
2026-11-30 13:07:20 UTC  CROP  P03 P03_c03.jpg scan_box=599,515,697,587 size=700x514
2026-11-30 13:07:20 UTC  CROP  P07 P07_c01.jpg scan_box=779,653,1490,748 size=700x94
2026-11-30 13:07:30 UTC  CROP  P08 P08_c01.jpg scan_box=278,698,1101,820 size=700x104
2026-11-30 13:07:30 UTC  CROP  P09 P09_c01.jpg scan_box=344,826,513,911 size=700x352
2026-11-30 13:07:31 UTC  CROP  P10 P10_c01.jpg scan_box=582,847,870,946 size=700x241
2026-11-30 13:07:31 UTC  CROP  P12 P12_c01.jpg scan_box=604,978,836,1072 size=700x284
2026-11-30 13:07:31 UTC  CROP  P13 P13_c01.jpg scan_box=275,1167,678,1267 size=700x174
2026-11-30 13:07:31 UTC  CROP  P14 P14_c01.jpg scan_box=684,1239,1026,1341 size=700x209
2026-11-30 13:07:31 UTC  CROP  P14 P14_c02.jpg scan_box=1231,1217,1478,1310 size=700x264
2026-11-30 13:07:31 UTC  CROP  P15 P15_c01.jpg scan_box=1031,1508,1403,1618 size=700x207
2026-11-30 13:07:41 UTC  CROP  P15 P15_c02.jpg scan_box=1183,1323,1275,1399 size=700x578
2026-11-30 13:07:41 UTC  CROP  P15 P15_c03.jpg scan_box=470,1544,669,1622 size=700x274
2026-11-30 13:07:42 UTC  CROP  P17 P17_c01.jpg scan_box=615,1756,1107,1843 size=700x124
2026-11-30 13:07:42 UTC  CROP  P18 P18_c01.jpg scan_box=1429,1827,1552,1898 size=700x404
2026-11-30 13:07:42 UTC  CROP  P18 P18_c02.jpg scan_box=738,1901,1585,1973 size=700x60
2026-11-30 13:07:42 UTC  CROP  P19 P19_c01.jpg scan_box=665,2022,1019,2124 size=700x202
2026-11-30 13:07:42 UTC  CROP  P20 P20_c01.jpg scan_box=44,809,270,1141 size=477x700
2026-11-30 13:07:42 UTC  CROP  P21 P21_c01.jpg scan_box=40,1086,274,1422 size=488x700
2026-11-30 13:07:53 UTC  CROP  P20 P20_c02.jpg scan_box=1107,662,1658,1067 size=700x515 on=G03
2026-11-30 13:07:53 UTC  CROP  P06 P06_c01.jpg scan_box=226,606,446,725 size=700x379
2026-11-30 13:07:54 UTC  CROP  P16 P16_c01.jpg scan_box=566,1628,1372,1773 size=700x126
2026-11-30 13:07:54 UTC  CROP  P11 P11_c01.jpg scan_box=323,939,696,1035 size=700x180
2026-11-30 13:08:26 UTC  READINGS  places=21 letters=39 seen_sha256=5e05ad7ad7cefccd3ecd2478a632c188b40b0134211cf84068d9b7c21433d2b5
2026-11-30 13:08:36 UTC  CROP  P02 P02_c02.jpg scan_box=279,264,394,333 size=700x420
2026-11-30 13:08:36 UTC  CROP  P07 P07_c02.jpg scan_box=1233,628,1496,702 size=700x197
2026-11-30 13:08:36 UTC  CROP  P17 P17_c02.jpg scan_box=699,1785,862,1830 size=700x193
2026-11-30 13:08:37 UTC  CROP  P18 P18_c03.jpg scan_box=1440,1827,1540,1887 size=700x420
2026-11-30 13:08:37 UTC  CROP  P20 P20_c03.jpg scan_box=1179,681,1648,867 size=700x278 on=G03
2026-11-30 13:08:37 UTC  CROP  P20 P20_c04.jpg scan_box=1192,845,1657,1054 size=700x315 on=G03
2026-11-30 13:08:37 UTC  CROP  P21 P21_c02.jpg scan_box=18,706,266,1535 size=209x700 on=page.jpg
2026-11-30 13:09:09 UTC  APPLY  places=21 changed=12 page_sha256=8ed6d5af4e912f868b0a4cb607e586781c79a2420f772775d5f9c2d6a51d35f3 answers_sha256=b787fbf8a8e22edbc32ab67a32b55694bb87e3753d32234347502c0dcfe5c88a unknown_commands=0
2026-11-30 13:09:09 UTC  DONE  all conditions hold
2026-11-30 13:33:03 UTC  DONE  all conditions hold
```
