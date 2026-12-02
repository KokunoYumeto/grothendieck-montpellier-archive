# How the run worked: Q55_01_55_003

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q55_01_55_003

Page: cote 55, scan 3. Written by tools/done.py from out/progress.log, 2026-12-02 09:31:26 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 28 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 29 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

28 places listed.

| by choice | places |
|---|---|
| a letter | 22 |
| mine | 1 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 15 |
| PLAIN | 5 |
| SKELETON | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 22 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| changed, without a close-up | 1 |
| kept, on a close-up | 25 |
| kept, without a close-up | 1 |

Changed without a close-up: X01 (none (G07 x1.00)).

## The log

```
2026-12-02 08:40:37 UTC  PLACES  places=28 pictures=9 his=0 placed_by_map=48
2026-12-02 08:41:59 UTC  CROP  P01 P01_c01.jpg scan_box=625,111,760,178 size=700x347
2026-12-02 08:41:59 UTC  CROP  P02 P02_c01.jpg scan_box=762,129,1095,183 size=700x114
2026-12-02 08:41:59 UTC  CROP  P03 P03_c01.jpg scan_box=294,323,481,382 size=700x221
2026-12-02 08:41:59 UTC  CROP  P04 P04_c01.jpg scan_box=981,299,1272,382 size=700x200
2026-12-02 08:41:59 UTC  CROP  P05 P05_c01.jpg scan_box=297,393,391,459 size=700x491
2026-12-02 08:42:00 UTC  CROP  P06 P06_c01.jpg scan_box=1147,375,1442,454 size=700x187
2026-12-02 08:42:00 UTC  CROP  P07 P07_c01.jpg scan_box=1027,532,1136,582 size=700x321
2026-12-02 08:42:00 UTC  CROP  P08 P08_c01.jpg scan_box=1373,534,1506,587 size=700x279
2026-12-02 08:42:00 UTC  CROP  P09 P09_c01.jpg scan_box=1498,604,1625,677 size=700x402
2026-12-02 08:42:00 UTC  CROP  P10 P10_c01.jpg scan_box=1623,612,1686,685 size=604x700
2026-12-02 08:42:01 UTC  CROP  P11 P11_c01.jpg scan_box=615,668,707,747 size=700x601
2026-12-02 08:42:01 UTC  CROP  P12 P12_c01.jpg scan_box=612,821,817,926 size=700x359
2026-12-02 08:42:01 UTC  CROP  P13 P13_c01.jpg scan_box=800,824,1099,932 size=700x253
2026-12-02 08:42:01 UTC  CROP  P15 P15_c01.jpg scan_box=548,932,827,994 size=700x156
2026-12-02 08:42:01 UTC  CROP  P22 P22_c01.jpg scan_box=1593,1008,1705,1077 size=700x431
2026-12-02 08:42:01 UTC  CROP  P26 P26_c01.jpg scan_box=1107,1137,1170,1198 size=700x678
2026-12-02 08:42:02 UTC  CROP  P27 P27_c01.jpg scan_box=1230,1137,1290,1198 size=689x700
2026-12-02 08:42:02 UTC  CROP  P28 P28_c01.jpg scan_box=1636,1142,1709,1198 size=700x537
2026-12-02 08:42:02 UTC  CROP  P29 P29_c01.jpg scan_box=286,1344,764,1395 size=700x75
2026-12-02 08:42:02 UTC  CROP  P30 P30_c01.jpg scan_box=977,1309,1435,1398 size=700x136
2026-12-02 08:42:02 UTC  CROP  P31 P31_c01.jpg scan_box=1292,1346,1686,1411 size=700x115
2026-12-02 08:42:02 UTC  CROP  P44 P44_c01.jpg scan_box=771,1677,846,1741 size=700x597
2026-12-02 08:42:03 UTC  CROP  P45 P45_c01.jpg scan_box=1327,1675,1413,1732 size=700x464
2026-12-02 08:42:03 UTC  CROP  P46 P46_c01.jpg scan_box=1329,1741,1412,1797 size=700x472
2026-12-02 08:42:03 UTC  CROP  P48 P48_c01.jpg scan_box=1444,2017,1593,2080 size=700x296
2026-12-02 08:42:03 UTC  CROP  P49 P49_c01.jpg scan_box=23,156,275,424 size=658x700 on=page.jpg
2026-12-02 08:42:03 UTC  CROP  P50 P50_c01.jpg scan_box=11,1627,314,1922 size=700x682 on=page.jpg
2026-12-02 08:42:03 UTC  CROP  P50 P50_c02.jpg scan_box=7,1863,365,2181 size=700x622 on=page.jpg
2026-12-02 08:42:04 UTC  CROP  P50 P50_c03.jpg scan_box=110,1996,637,2224 size=700x303 on=page.jpg
2026-12-02 08:43:37 UTC  READINGS  places=28 letters=55 seen_sha256=8ded66e081d2a00ffcce33a3b6c290c49a8aa0e2428a1118044d70934ca796e8
2026-12-02 08:44:37 UTC  CROP  P50 P50_c04.jpg scan_box=321,2061,599,2182 size=700x305 on=G08
2026-12-02 08:48:34 UTC  APPLY-STOPPED  out/extra.tsv, row 1: that stretch lies inside a place of out/places.tsv; decide it in its row there.
2026-12-02 08:49:04 UTC  APPLY  places=28 changed=3 page_sha256=236c456426e3b755aa83e60e777e1022d28e9d4d76c8db9524acf8057fbeb43f answers_sha256=d9ef86530d9609d33890a835924049ca55f8a33fffd23b4864193b976c67c3d5 unknown_commands=0
2026-12-02 08:49:04 UTC  DONE  all conditions hold
2026-12-02 09:31:26 UTC  DONE  all conditions hold
```
