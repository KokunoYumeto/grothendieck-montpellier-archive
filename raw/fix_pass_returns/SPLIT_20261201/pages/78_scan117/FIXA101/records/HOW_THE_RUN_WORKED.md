# How the run worked: FIXA101_78_117

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA101_78_117

Page: cote 78, scan 117. Written by tools/done.py from out/progress.log, 2026-12-01 15:43:56 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 2 |
| open | 1 |

| decided by | places |
|---|---|
| PAGE | 5 |
| SENSE | 1 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 11 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 15:08:57 UTC  PLACES  places=13 pictures=4 his=0 placed_by_map=13
2026-12-01 15:09:18 UTC  CROP  P01 P01_c01.jpg scan_box=424,112,742,213 size=700x222
2026-12-01 15:09:18 UTC  CROP  P01 P01_c02.jpg scan_box=851,111,1307,203 size=700x141
2026-12-01 15:09:18 UTC  CROP  P01 P01_c03.jpg scan_box=453,213,752,300 size=700x204
2026-12-01 15:09:18 UTC  CROP  P01 P01_c04.jpg scan_box=758,199,1031,300 size=700x259
2026-12-01 15:09:18 UTC  CROP  P03 P03_c01.jpg scan_box=1137,303,1346,409 size=700x355
2026-12-01 15:09:18 UTC  CROP  P04 P04_c01.jpg scan_box=877,421,1010,499 size=700x411
2026-12-01 15:09:18 UTC  CROP  P05 P05_c01.jpg scan_box=1351,504,1626,580 size=700x193
2026-12-01 15:09:18 UTC  CROP  P10 P10_c01.jpg scan_box=1122,800,1398,895 size=700x241
2026-12-01 15:09:18 UTC  CROP  P11 P11_c01.jpg scan_box=439,1016,608,1124 size=700x447
2026-12-01 15:09:18 UTC  CROP  P11 P11_c02.jpg scan_box=639,1015,798,1106 size=700x401
2026-12-01 15:09:19 UTC  CROP  P11 P11_c03.jpg scan_box=956,1014,1217,1113 size=700x266
2026-12-01 15:09:19 UTC  CROP  P12 P12_c01.jpg scan_box=973,1169,1425,1261 size=700x142
2026-12-01 15:09:19 UTC  CROP  P13 P13_c01.jpg scan_box=502,1247,826,1332 size=700x184
2026-12-01 15:09:19 UTC  CROP  P14 P14_c01.jpg scan_box=880,1244,1218,1362 size=700x244
2026-12-01 15:09:19 UTC  CROP  P16 P16_c01.jpg scan_box=617,1348,713,1428 size=700x583
2026-12-01 15:09:19 UTC  CROP  P17 P17_c01.jpg scan_box=502,1559,630,1659 size=700x547
2026-12-01 15:09:19 UTC  CROP  P17 P17_c02.jpg scan_box=903,1554,1140,1649 size=700x281
2026-12-01 15:09:19 UTC  CROP  P18 P18_c01.jpg scan_box=839,1742,936,1836 size=700x678
2026-12-01 15:09:19 UTC  CROP  P19 P19_c01.jpg scan_box=539,1866,621,1946 size=700x683
2026-12-01 15:09:41 UTC  READINGS  places=13 letters=18 seen_sha256=6cfb448228aee953fc6d7fbfb219820a8a882db1d4d82328b8e81953438bfd75
2026-12-01 15:09:57 UTC  CROP  P01 P01_c05.jpg scan_box=252,222,452,281 size=700x206
2026-12-01 15:09:57 UTC  CROP  P01 P01_c06.jpg scan_box=993,120,1123,187 size=700x361
2026-12-01 15:09:58 UTC  CROP  P10 P10_c02.jpg scan_box=1129,804,1242,886 size=700x508
2026-12-01 15:09:58 UTC  CROP  P12 P12_c02.jpg scan_box=1238,1177,1433,1242 size=700x233
2026-12-01 15:10:37 UTC  CROP  P12 P12_c03.jpg scan_box=1035,1177,1401,1260 size=700x159
2026-12-01 15:10:37 UTC  CROP  P13 P13_c02.jpg scan_box=715,1258,825,1321 size=700x401
2026-12-01 15:11:36 UTC  APPLY  places=13 changed=3 page_sha256=552378989ee5099e86d528e590a84b9ebd0ee8d27f5e475c3f3a000122c6e766 answers_sha256=a57eeb9255aa4dc661d983dda0ce213eb3da9e157c0cca950c853399c90ad011 unknown_commands=0
2026-12-01 15:11:37 UTC  DONE  all conditions hold
2026-12-01 15:43:56 UTC  DONE  all conditions hold
```
