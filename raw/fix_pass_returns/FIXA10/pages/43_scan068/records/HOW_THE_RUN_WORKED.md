# How the run worked: FIXA10_43_068

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA10_43_068

Page: cote 43, scan 68. Written by tools/done.py from out/progress.log, 2026-12-01 10:52:39 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 40 |
| steps 3 and 4, cut with crop.py | 11 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 8 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SKELETON | 6 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 7 |
| medium | 10 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 10:45:38 UTC  PLACES  places=17 pictures=7 his=0 placed_by_map=0
2026-12-01 10:46:03 UTC  CROP  P01 P01_c01.jpg scan_box=195,36,565,153 size=700x221
2026-12-01 10:46:03 UTC  CROP  P02 P02_c01.jpg scan_box=221,194,374,420 size=474x700 on=page.jpg
2026-12-01 10:46:03 UTC  CROP  P02 P02_c02.jpg scan_box=240,293,396,423 size=700x583 on=page.jpg
2026-12-01 10:46:03 UTC  CROP  P03 P03_c01.jpg scan_box=408,182,725,292 size=700x243 on=G01
2026-12-01 10:46:04 UTC  CROP  P03 P03_c02.jpg scan_box=407,186,820,465 size=700x473 on=page.jpg
2026-12-01 10:46:04 UTC  CROP  P03 P03_c03.jpg scan_box=568,385,949,477 size=700x169 on=page.jpg
2026-12-01 10:46:13 UTC  CROP  P03 P03_c04.jpg scan_box=937,179,1250,301 size=700x273 on=page.jpg
2026-12-01 10:46:13 UTC  CROP  P04 P04_c01.jpg scan_box=312,488,690,618 size=700x241 on=page.jpg
2026-12-01 10:46:13 UTC  CROP  P04 P04_c02.jpg scan_box=629,480,934,595 size=700x264 on=page.jpg
2026-12-01 10:46:13 UTC  CROP  P04 P04_c03.jpg scan_box=446,591,785,702 size=700x229 on=page.jpg
2026-12-01 10:46:13 UTC  CROP  P04 P04_c04.jpg scan_box=385,648,911,782 size=700x178 on=page.jpg
2026-12-01 10:46:13 UTC  CROP  P05 P05_c01.jpg scan_box=217,831,667,931 size=700x156 on=page.jpg
2026-12-01 10:46:28 UTC  CROP  P06 P06_c01.jpg scan_box=735,911,915,1041 size=700x506 on=page.jpg
2026-12-01 10:46:28 UTC  CROP  P06 P06_c02.jpg scan_box=674,1056,1041,1209 size=700x292 on=page.jpg
2026-12-01 10:46:28 UTC  CROP  P06 P06_c03.jpg scan_box=979,1033,1174,1137 size=700x373 on=page.jpg
2026-12-01 10:46:28 UTC  CROP  P06 P06_c04.jpg scan_box=1170,1048,1582,1262 size=700x364 on=page.jpg
2026-12-01 10:46:28 UTC  CROP  P07 P07_c01.jpg scan_box=423,1277,770,1365 size=700x178 on=page.jpg
2026-12-01 10:46:28 UTC  CROP  P08 P08_c01.jpg scan_box=263,1460,667,1579 size=700x206 on=page.jpg
2026-12-01 10:46:43 UTC  CROP  P08 P08_c02.jpg scan_box=339,1553,672,1684 size=700x275 on=G06
2026-12-01 10:46:43 UTC  CROP  P08 P08_c03.jpg scan_box=400,1488,659,1600 size=700x303 on=G06
2026-12-01 10:46:43 UTC  CROP  P09 P09_c01.jpg scan_box=152,1655,362,1781 size=700x420 on=page.jpg
2026-12-01 10:46:43 UTC  CROP  P09 P09_c02.jpg scan_box=822,1501,1063,1581 size=700x232 on=G06
2026-12-01 10:46:43 UTC  CROP  P10 P10_c01.jpg scan_box=896,1619,1163,1710 size=700x239 on=G06
2026-12-01 10:46:43 UTC  CROP  P11 P11_c01.jpg scan_box=560,1666,1071,1922 size=700x351 on=page.jpg
2026-12-01 10:47:01 UTC  CROP  P11 P11_c02.jpg scan_box=908,1690,1020,1779 size=700x556 on=G06
2026-12-01 10:47:01 UTC  CROP  P11 P11_c03.jpg scan_box=965,1753,1084,1821 size=700x400 on=G06
2026-12-01 10:47:01 UTC  CROP  P12 P12_c01.jpg scan_box=1162,1514,1479,1762 size=700x548 on=page.jpg
2026-12-01 10:47:01 UTC  CROP  P12 P12_c02.jpg scan_box=1158,1697,1487,1854 size=700x334 on=page.jpg
2026-12-01 10:47:01 UTC  CROP  P13 P13_c01.jpg scan_box=243,1823,377,1941 size=700x616 on=page.jpg
2026-12-01 10:47:01 UTC  CROP  P14 P14_c01.jpg scan_box=232,1891,393,1987 size=700x417 on=page.jpg
2026-12-01 10:47:13 UTC  CROP  P15 P15_c01.jpg scan_box=884,1952,1144,2098 size=700x393 on=page.jpg
2026-12-01 10:47:13 UTC  CROP  P16 P16_c01.jpg scan_box=1086,1979,1289,2102 size=700x424 on=page.jpg
2026-12-01 10:47:13 UTC  CROP  P17 P17_c01.jpg scan_box=937,179,1239,305 size=700x292 on=page.jpg
2026-12-01 10:47:13 UTC  CROP  P17 P17_c02.jpg scan_box=1265,1281,1582,1396 size=700x254 on=page.jpg
2026-12-01 10:47:13 UTC  CROP  P10 P10_c02.jpg scan_box=770,1586,1071,1716 size=700x302 on=page.jpg
2026-12-01 10:47:33 UTC  CROP  P13 P13_c02.jpg scan_box=266,1819,374,1907 size=700x570 on=page.jpg
2026-12-01 10:47:33 UTC  CROP  P14 P14_c02.jpg scan_box=263,1910,335,1987 size=655x700 on=page.jpg
2026-12-01 10:47:34 UTC  CROP  P15 P15_c02.jpg scan_box=941,2025,1045,2086 size=700x411 on=page.jpg
2026-12-01 10:47:34 UTC  CROP  P16 P16_c02.jpg scan_box=1086,1979,1193,2044 size=700x425 on=page.jpg
2026-12-01 10:47:34 UTC  CROP  P17 P17_c03.jpg scan_box=812,1392,1197,1480 size=700x160 on=page.jpg
2026-12-01 10:48:20 UTC  READINGS  places=17 letters=33 seen_sha256=72df0340f6786a60c2bd0f5b4943d5ef5d72f3a3a3a5dcf4d46c3c26fc8dfb2e
2026-12-01 10:49:07 UTC  CROP  P10 P10_c03.jpg scan_box=972,1628,1130,1675 size=700x208 on=G06
2026-12-01 10:49:07 UTC  CROP  P10 P10_c04.jpg scan_box=1024,1657,1165,1707 size=700x248 on=G06
2026-12-01 10:49:07 UTC  CROP  P08 P08_c04.jpg scan_box=288,1488,378,1551 size=700x490 on=G06
2026-12-01 10:49:07 UTC  CROP  P06 P06_c05.jpg scan_box=1004,1034,1153,1088 size=700x254 on=G04
2026-12-01 10:49:08 UTC  CROP  P11 P11_c04.jpg scan_box=965,1753,1025,1796 size=700x502 on=G06
2026-12-01 10:49:08 UTC  CROP  P17 P17_c04.jpg scan_box=1117,243,1210,287 size=700x331 on=G01
2026-12-01 10:49:27 UTC  CROP  P02 P02_c03.jpg scan_box=281,247,311,300 size=396x700 on=G01
2026-12-01 10:49:27 UTC  CROP  P02 P02_c04.jpg scan_box=282,316,335,381 size=571x700 on=page.jpg
2026-12-01 10:49:27 UTC  CROP  P04 P04_c05.jpg scan_box=465,595,545,648 size=700x464 on=page.jpg
2026-12-01 10:49:27 UTC  CROP  P11 P11_c05.jpg scan_box=947,1687,1000,1743 size=662x700 on=G06
2026-12-01 10:49:27 UTC  CROP  P16 P16_c03.jpg scan_box=1177,1990,1254,2060 size=700x636 on=page.jpg
2026-12-01 10:51:55 UTC  APPLY  places=17 changed=12 page_sha256=aefc3063111f761ddb358edfd777927624a697b490056a6665c39c92f6545f99 answers_sha256=41dfc7a7d2510010e9450ab7deb891f94101c0ec9ce33b04fe17299d0626969e unknown_commands=0
2026-12-01 10:52:29 UTC  DONE  all conditions hold
2026-12-01 10:52:39 UTC  DONE  all conditions hold
```
