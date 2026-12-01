# How the run worked: FIXA69_83_121

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA69_83_121

Page: cote 83, scan 121. Written by tools/done.py from out/progress.log, 2026-12-01 15:37:26 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 9 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 2 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| SKELETON | 3 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 10 |
| low | 3 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 11:05:55 UTC  PLACES  places=20 pictures=7 his=0 placed_by_map=0
2026-12-01 11:06:56 UTC  CROP  P01 P01_c01.jpg scan_box=421,256,620,356 size=700x352
2026-12-01 11:06:56 UTC  CROP  P01 P01_c02.jpg scan_box=628,253,823,320 size=700x241
2026-12-01 11:06:56 UTC  CROP  P01 P01_c03.jpg scan_box=869,250,1562,322 size=700x73
2026-12-01 11:06:56 UTC  CROP  P02 P02_c01.jpg scan_box=548,502,840,588 size=700x206
2026-12-01 11:06:56 UTC  CROP  P02 P02_c02.jpg scan_box=994,488,1205,585 size=700x322
2026-12-01 11:06:56 UTC  CROP  P03 P03_c01.jpg scan_box=924,690,1553,807 size=700x130
2026-12-01 11:06:56 UTC  CROP  P07 P07_c01.jpg scan_box=939,1063,1307,1155 size=700x175
2026-12-01 11:06:56 UTC  CROP  P08 P08_c01.jpg scan_box=1118,1465,1187,1517 size=700x528
2026-12-01 11:06:56 UTC  CROP  P10 P10_c01.jpg scan_box=1351,1630,1565,1711 size=700x265
2026-12-01 11:06:56 UTC  CROP  P11 P11_c01.jpg scan_box=467,1799,656,1883 size=700x311
2026-12-01 11:06:56 UTC  CROP  P12 P12_c01.jpg scan_box=985,1706,1433,1862 size=700x244
2026-12-01 11:06:56 UTC  CROP  P13 P13_c01.jpg scan_box=1508,1890,1656,1971 size=700x383
2026-12-01 11:06:56 UTC  CROP  P16 P16_c01.jpg scan_box=1043,2055,1201,2152 size=700x430
2026-12-01 11:06:56 UTC  CROP  P17 P17_c01.jpg scan_box=664,2290,872,2338 size=700x162
2026-12-01 11:06:56 UTC  CROP  P18 P18_c01.jpg scan_box=19,553,446,841 size=700x472 on=page.jpg
2026-12-01 11:06:56 UTC  CROP  P19 P19_c01.jpg scan_box=19,792,446,1040 size=700x407 on=page.jpg
2026-12-01 11:07:45 UTC  CROP  P18 P18_c02.jpg scan_box=19,553,446,801 size=700x407 on=page.jpg
2026-12-01 11:07:45 UTC  CROP  P20 P20_c01.jpg scan_box=11,1813,379,2131 size=700x605
2026-12-01 11:07:45 UTC  CROP  P20 P20_c02.jpg scan_box=20,1981,351,2316 size=692x700
2026-12-01 11:07:46 UTC  CROP  P09 P09_c01.jpg scan_box=1331,1563,1621,1647 size=700x203
2026-12-01 11:07:46 UTC  CROP  P14 P14_c01.jpg scan_box=267,1992,806,2103 size=700x144
2026-12-01 11:08:31 UTC  READINGS  places=20 letters=31 seen_sha256=351bafdb469209109c2803c530b29146a2f367ff5107fa6bd4c0f3529cd4e46c
2026-12-01 11:09:39 UTC  CROP  P02 P02_c03.jpg scan_box=1040,470,1323,602 size=700x327 on=page.jpg
2026-12-01 11:09:39 UTC  CROP  P05 P05_c01.jpg scan_box=629,1001,840,1079 size=700x259
2026-12-01 11:09:39 UTC  CROP  P03 P03_c02.jpg scan_box=924,682,1098,784 size=700x410
2026-12-01 11:09:39 UTC  CROP  P20 P20_c03.jpg scan_box=161,1816,386,1988 size=700x535
2026-12-01 15:06:00 UTC  PLACES  places=14 pictures=6 his=0 placed_by_map=12
2026-12-01 15:06:41 UTC  READINGS  places=14 letters=22 seen_sha256=9a58db54337bb448ea11426ab4bf3a1df47212ffaa9ea731e30234484bc92c23
2026-12-01 15:07:02 UTC  CROP  P10 P10_c02.jpg scan_box=1413,1635,1546,1704 size=700x363
2026-12-01 15:07:02 UTC  CROP  P03 P03_c03.jpg scan_box=1346,670,1551,758 size=700x300
2026-12-01 15:07:02 UTC  CROP  P01 P01_c04.jpg scan_box=866,259,1073,317 size=700x196
2026-12-01 15:07:02 UTC  CROP  P01 P01_c05.jpg scan_box=1144,258,1381,312 size=700x159
2026-12-01 15:07:02 UTC  CROP  P01 P01_c06.jpg scan_box=1384,259,1567,315 size=700x214
2026-12-01 15:07:59 UTC  APPLY  places=14 changed=5 page_sha256=a69e155513ccbbe9935d24ff086911feff05a54f0071084061689824bfada7ab answers_sha256=753b89be34040f06846418cb0b4e2b744d3462cd805b574ced230c4166a61d03 unknown_commands=0
2026-12-01 15:08:00 UTC  DONE  all conditions hold
2026-12-01 15:37:26 UTC  DONE  all conditions hold
```
