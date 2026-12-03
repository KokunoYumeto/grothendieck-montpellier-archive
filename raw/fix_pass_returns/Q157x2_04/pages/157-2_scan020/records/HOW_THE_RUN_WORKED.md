# How the run worked: Q157x2_04_157-2_020

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_04_157-2_020

Page: cote 157-2, scan 20. Written by tools/done.py from out/progress.log, 2026-12-03 16:01:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 10 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 19 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:44:15 UTC  PLACES  places=10 pictures=6 his=0 placed_by_map=24
2026-12-03 15:45:32 UTC  CROP  P01 P01_c01.jpg scan_box=234,88,367,181 size=700x489
2026-12-03 15:45:32 UTC  CROP  P02 P02_c01.jpg scan_box=647,147,955,254 size=700x243
2026-12-03 15:45:33 UTC  CROP  P03 P03_c01.jpg scan_box=242,425,342,510 size=700x595
2026-12-03 15:45:33 UTC  CROP  P05 P05_c01.jpg scan_box=1366,418,1528,477 size=700x255
2026-12-03 15:45:33 UTC  CROP  P07 P07_c01.jpg scan_box=1093,565,1497,662 size=700x168
2026-12-03 15:45:34 UTC  CROP  P08 P08_c01.jpg scan_box=780,807,1018,879 size=700x212
2026-12-03 15:45:34 UTC  CROP  P12 P12_c01.jpg scan_box=1351,1208,1625,1270 size=700x158
2026-12-03 15:45:34 UTC  CROP  P12 P12_c02.jpg scan_box=258,1311,571,1391 size=700x179
2026-12-03 15:45:34 UTC  CROP  P15 P15_c01.jpg scan_box=1439,1343,1549,1425 size=700x522
2026-12-03 15:45:35 UTC  CROP  P15 P15_c02.jpg scan_box=1544,1341,1646,1421 size=700x549
2026-12-03 15:45:35 UTC  CROP  P16 P16_c01.jpg scan_box=701,1721,1365,1824 size=700x109
2026-12-03 15:45:35 UTC  CROP  P23 P23_c01.jpg scan_box=496,2205,650,2288 size=700x377
2026-12-03 15:46:54 UTC  READINGS  places=10 letters=10 seen_sha256=23d0f8083f7c50d412dd34543480976b834c5daa0f7ecf9c5c574eecff459ac4
2026-12-03 15:48:19 UTC  CROP  X01 X01_c01.jpg scan_box=1163,388,1282,487 size=700x582 on=G02
2026-12-03 15:48:19 UTC  CROP  X02 X02_c01.jpg scan_box=1188,487,1305,571 size=700x503 on=G02
2026-12-03 15:48:19 UTC  CROP  X03 X03_c01.jpg scan_box=859,1383,987,1454 size=700x388 on=G03
2026-12-03 15:48:20 UTC  CROP  X04 X04_c01.jpg scan_box=1064,1778,1195,1888 size=700x588 on=G04
2026-12-03 15:48:20 UTC  CROP  X05 X05_c01.jpg scan_box=1486,1780,1620,1874 size=700x491 on=G04
2026-12-03 15:48:20 UTC  CROP  X06 X06_c01.jpg scan_box=1261,1866,1359,1938 size=700x514 on=G05
2026-12-03 15:48:20 UTC  CROP  X07 X07_c01.jpg scan_box=627,1919,782,1991 size=700x325 on=G05
2026-12-03 15:48:20 UTC  CROP  X08 X08_c01.jpg scan_box=1196,2216,1466,2342 size=700x327 on=G06
2026-12-03 15:48:21 UTC  CROP  X09 X09_c01.jpg scan_box=678,811,758,872 size=700x534 on=G02
2026-12-03 15:48:21 UTC  CROP  X10 X10_c01.jpg scan_box=793,1890,877,1955 size=700x542 on=G05
2026-12-03 15:50:27 UTC  APPLY  places=10 changed=19 page_sha256=d37e2d6dfbce04b5694ea4e5fb1440c913beeb7cefbd499db76043ef0a30745e answers_sha256=70283b1b0e05404d7563cc822a5775442159eb76bd60e5386d754bc7ca97751e unknown_commands=0
2026-12-03 15:50:27 UTC  DONE  all conditions hold
2026-12-03 16:01:20 UTC  DONE  all conditions hold
```
