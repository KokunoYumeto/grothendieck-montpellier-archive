# How the run worked: Q157x5a_01_157-5_530

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5a_01_157-5_530

Page: cote 157-5, scan 530. Written by tools/done.py from out/progress.log, 2026-12-03 17:30:43 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 5 |
| SKELETON | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 2 |
| low | 3 |
| medium | 7 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:23:59 UTC  PLACES  places=12 pictures=3 his=0 placed_by_map=31
2026-12-03 17:24:52 UTC  CROP  P01 P01_c01.jpg scan_box=511,174,605,257 size=700x618
2026-12-03 17:24:53 UTC  CROP  P03 P03_c01.jpg scan_box=1034,246,1284,355 size=700x305
2026-12-03 17:24:53 UTC  CROP  P09 P09_c01.jpg scan_box=608,610,987,899 size=700x534
2026-12-03 17:24:54 UTC  CROP  P10 P10_c01.jpg scan_box=1459,1543,1679,1693 size=700x477
2026-12-03 17:24:54 UTC  CROP  P12 P12_c01.jpg scan_box=1531,851,1660,959 size=700x586
2026-12-03 17:24:55 UTC  CROP  P18 P18_c01.jpg scan_box=231,1226,396,1362 size=700x577
2026-12-03 17:24:55 UTC  CROP  P21 P21_c01.jpg scan_box=635,1292,764,1425 size=679x700
2026-12-03 17:24:56 UTC  CROP  P23 P23_c01.jpg scan_box=948,1263,1135,1364 size=700x378
2026-12-03 17:24:56 UTC  CROP  P25 P25_c01.jpg scan_box=1233,1321,1594,1455 size=700x260 on=G03
2026-12-03 17:24:56 UTC  CROP  P28 P28_c01.jpg scan_box=653,1554,1333,1671 size=700x120 on=G03
2026-12-03 17:24:57 UTC  CROP  P29 P29_c01.jpg scan_box=1361,1486,1647,1606 size=700x294 on=G03
2026-12-03 17:24:57 UTC  CROP  P31 P31_c01.jpg scan_box=868,1965,1584,2095 size=700x127
2026-12-03 17:25:44 UTC  CROP  P10 P10_c02.jpg scan_box=1257,756,1642,866 size=700x200 on=G01
2026-12-03 17:25:44 UTC  CROP  X01 X01_c01.jpg scan_box=1305,474,1468,570 size=700x412 on=G01
2026-12-03 17:26:31 UTC  READINGS  places=12 letters=12 seen_sha256=3cc486667ae8188aa905dd1095f4cd86c6d3353cf4ae227592e7eaf027dc3639
2026-12-03 17:29:44 UTC  CROP  P24 P24_c01.jpg scan_box=227,1431,576,1595 size=700x329 on=G03
2026-12-03 17:30:43 UTC  APPLY  places=12 changed=11 page_sha256=c7857c9c1de5789875d1980d886905ded53d1bd507f6362c7d9127d23c708be9 answers_sha256=0b02d6361f7b455b3b2e349aeb96fcb9bc560ebb529802a6726653163e9cfa8e unknown_commands=0
2026-12-03 17:30:43 UTC  DONE  all conditions hold
```
