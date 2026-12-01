# How the run worked: FIXA83_77_097

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA83_77_097

Page: cote 77, scan 97. Written by tools/done.py from out/progress.log, 2026-12-01 11:07:34 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 5 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| PLAIN | 2 |
| SENSE | 1 |
| SKELETON | 6 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 11 |
| low | 2 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 11:01:21 UTC  PLACES  places=19 pictures=4 his=0 placed_by_map=0
2026-12-01 11:03:34 UTC  CROP  P01 P01_c01.jpg scan_box=521,151,810,231 size=700x194
2026-12-01 11:03:35 UTC  CROP  P02 P02_c01.jpg scan_box=446,357,850,435 size=700x135
2026-12-01 11:03:35 UTC  CROP  P02 P02_c02.jpg scan_box=983,342,1278,425 size=700x197
2026-12-01 11:03:36 UTC  CROP  P02 P02_c03.jpg scan_box=455,424,800,518 size=700x191
2026-12-01 11:03:36 UTC  CROP  P03 P03_c01.jpg scan_box=548,583,827,661 size=700x196
2026-12-01 11:03:37 UTC  CROP  P04 P04_c01.jpg scan_box=557,756,765,868 size=700x377
2026-12-01 11:03:37 UTC  CROP  P04 P04_c02.jpg scan_box=1204,752,1573,841 size=700x169
2026-12-01 11:03:37 UTC  CROP  P05 P05_c01.jpg scan_box=278,942,772,1004 size=700x88
2026-12-01 11:03:38 UTC  CROP  P06 P06_c01.jpg scan_box=249,1191,583,1278 size=700x182
2026-12-01 11:03:38 UTC  CROP  P07 P07_c01.jpg scan_box=605,1153,691,1280 size=474x700
2026-12-01 11:03:39 UTC  CROP  P08 P08_c01.jpg scan_box=258,1305,331,1386 size=631x700
2026-12-01 11:03:39 UTC  CROP  P09 P09_c01.jpg scan_box=480,1286,551,1375 size=558x700
2026-12-01 11:03:39 UTC  CROP  P10 P10_c01.jpg scan_box=797,1300,1023,1370 size=700x217
2026-12-01 11:03:39 UTC  CROP  P11 P11_c01.jpg scan_box=1227,1287,1409,1365 size=700x300
2026-12-01 11:03:40 UTC  CROP  P12 P12_c01.jpg scan_box=253,1402,441,1579 size=700x659
2026-12-01 11:03:40 UTC  CROP  P13 P13_c01.jpg scan_box=984,1401,1187,1515 size=700x393
2026-12-01 11:03:40 UTC  CROP  P13 P13_c02.jpg scan_box=1202,1404,1594,1512 size=700x193
2026-12-01 11:03:40 UTC  CROP  P14 P14_c01.jpg scan_box=603,1553,709,1662 size=681x700
2026-12-01 11:03:40 UTC  CROP  P15 P15_c01.jpg scan_box=1462,1563,1592,1654 size=700x490
2026-12-01 11:03:41 UTC  CROP  P16 P16_c01.jpg scan_box=774,1714,938,1794 size=700x341
2026-12-01 11:03:41 UTC  CROP  P17 P17_c01.jpg scan_box=1423,1628,1572,1757 size=700x606
2026-12-01 11:03:41 UTC  CROP  P18 P18_c01.jpg scan_box=271,1826,444,1904 size=700x316
2026-12-01 11:03:41 UTC  CROP  P19 P19_c01.jpg scan_box=568,1800,726,1902 size=700x452
2026-12-01 11:05:42 UTC  READINGS  places=19 letters=32 seen_sha256=452b2eed426af185dcfa271c7ac9dc82744036294a3d16b339aa8930512f3e80
2026-12-01 11:06:09 UTC  CROP  P13 P13_c03.jpg scan_box=1025,1410,1146,1478 size=700x393
2026-12-01 11:06:09 UTC  CROP  P13 P13_c04.jpg scan_box=1265,1406,1351,1486 size=700x651
2026-12-01 11:06:09 UTC  CROP  P18 P18_c02.jpg scan_box=259,1813,499,1946 size=700x388 on=page.jpg
2026-12-01 11:06:09 UTC  CROP  P04 P04_c03.jpg scan_box=555,739,759,879 size=700x480 on=page.jpg
2026-12-01 11:06:09 UTC  CROP  P09 P09_c02.jpg scan_box=485,1288,755,1375 size=700x226
2026-12-01 11:07:13 UTC  APPLY  places=19 changed=7 page_sha256=3a7721877a0de9cc0f39fb3c2457ca7d3ab1a39c4ae8560ab96cb1d575508580 answers_sha256=5c9fa316d3f63ec39453fc595b92148270fc90e97a53be7a40da740de8053b79 unknown_commands=0
2026-12-01 11:07:34 UTC  DONE  all conditions hold
```
