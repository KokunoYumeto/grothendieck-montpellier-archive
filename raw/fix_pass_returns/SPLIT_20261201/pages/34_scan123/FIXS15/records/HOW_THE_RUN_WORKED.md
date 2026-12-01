# How the run worked: FIXS15_34_123

Model and effort: GPT-6.2 Sol at reasoning effort max (ChatGPT Work), run FIXS15_34_123

Page: cote 34, scan 123. Written by tools/done.py from out/progress.log, 2026-12-01 15:20:38 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 10 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 5 |
| PLAIN | 1 |
| SKELETON | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 9 |
| low | 3 |
| medium | 10 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 10:52:32 UTC  PLACES  places=22 pictures=5 his=0 placed_by_map=22
2026-12-01 10:53:37 UTC  CROP  P01 P01_c01.jpg scan_box=654,261,1129,350 size=700x131
2026-12-01 10:53:38 UTC  CROP  P02 P02_c01.jpg scan_box=289,385,983,447 size=700x63
2026-12-01 10:53:39 UTC  CROP  P02 P02_c02.jpg scan_box=969,379,1671,447 size=700x68
2026-12-01 10:53:40 UTC  CROP  P03 P03_c01.jpg scan_box=858,414,1539,521 size=700x110
2026-12-01 10:53:40 UTC  CROP  P03 P03_c02.jpg scan_box=872,498,1634,574 size=700x70
2026-12-01 10:53:41 UTC  CROP  P04 P04_c01.jpg scan_box=990,564,1096,631 size=700x442
2026-12-01 10:53:41 UTC  CROP  P05 P05_c01.jpg scan_box=981,637,1324,707 size=700x143
2026-12-01 10:53:42 UTC  CROP  P06 P06_c01.jpg scan_box=583,744,867,820 size=700x187
2026-12-01 10:53:42 UTC  CROP  P07 P07_c01.jpg scan_box=1088,726,1224,798 size=700x371
2026-12-01 10:53:43 UTC  CROP  P08 P08_c01.jpg scan_box=795,822,945,881 size=700x275
2026-12-01 10:53:44 UTC  CROP  P09 P09_c01.jpg scan_box=576,895,1277,1053 size=700x158 on=G02
2026-12-01 10:53:44 UTC  CROP  P10 P10_c01.jpg scan_box=885,1078,1064,1151 size=700x285
2026-12-01 10:53:45 UTC  CROP  P11 P11_c01.jpg scan_box=788,1148,1021,1235 size=700x261
2026-12-01 10:53:46 UTC  CROP  P12 P12_c01.jpg scan_box=805,1250,968,1344 size=700x404
2026-12-01 10:53:46 UTC  CROP  P13 P13_c01.jpg scan_box=587,1351,1084,1442 size=700x128
2026-12-01 10:53:46 UTC  CROP  P14 P14_c01.jpg scan_box=1353,1440,1415,1529 size=488x700
2026-12-01 10:53:47 UTC  CROP  P15 P15_c01.jpg scan_box=1447,1392,1531,1475 size=700x692
2026-12-01 10:53:47 UTC  CROP  P16 P16_c01.jpg scan_box=871,1551,1073,1623 size=700x250
2026-12-01 10:53:48 UTC  CROP  P17 P17_c01.jpg scan_box=592,1639,782,1705 size=700x243
2026-12-01 10:53:48 UTC  CROP  P18 P18_c01.jpg scan_box=1083,1596,1530,1699 size=700x161
2026-12-01 10:53:49 UTC  CROP  P19 P19_c01.jpg scan_box=598,1663,1245,1799 size=700x147
2026-12-01 10:53:49 UTC  CROP  P20 P20_c01.jpg scan_box=556,1914,835,1989 size=700x188
2026-12-01 10:53:50 UTC  CROP  P21 P21_c01.jpg scan_box=769,2027,1169,2101 size=700x130
2026-12-01 10:53:50 UTC  CROP  P22 P22_c01.jpg scan_box=752,2073,1167,2132 size=700x100
2026-12-01 10:53:51 UTC  CROP  P22 P22_c02.jpg scan_box=1374,2049,1601,2128 size=700x244
2026-12-01 10:54:18 UTC  CROP  P03 P03_c03.jpg scan_box=287,516,905,683 size=700x189
2026-12-01 10:54:18 UTC  CROP  P16 P16_c02.jpg scan_box=647,1548,852,1620 size=700x246
2026-12-01 10:54:50 UTC  READINGS  places=22 letters=41 seen_sha256=82431f62c265612917d4c7497b8bb24efda5d7e9cc014e913e2c798d567a00cd
2026-12-01 10:55:45 UTC  CROP  P04 P04_c02.jpg scan_box=832,551,1103,643 size=700x238
2026-12-01 10:55:46 UTC  CROP  P18 P18_c02.jpg scan_box=1346,1592,1534,1655 size=700x235
2026-12-01 10:56:48 UTC  APPLY  places=22 changed=13 page_sha256=ad662b8c3b8818eca0304d03d815398202ec1ca6de8b9fcc16c3592ed37c140c answers_sha256=b4d6791af2f9cf50d8a5bf6ae9d56515c01af6af9854dabf9045617873c159fd unknown_commands=0
2026-12-01 10:56:49 UTC  DONE  all conditions hold
2026-12-01 15:20:38 UTC  DONE  all conditions hold
```
