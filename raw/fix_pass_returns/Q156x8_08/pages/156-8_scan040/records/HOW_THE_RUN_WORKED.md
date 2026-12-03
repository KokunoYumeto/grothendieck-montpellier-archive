# How the run worked: Q156x8_08_156-8_040

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x8_08_156-8_040

Page: cote 156-8, scan 40. Written by tools/done.py from out/progress.log, 2026-12-03 13:02:12 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 26 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

26 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 6 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 4 |
| SKELETON | 7 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 17 |
| low | 4 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 17 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:20:46 UTC  PLACES  places=26 pictures=5 his=0 placed_by_map=30
2026-12-03 12:22:19 UTC  CROP  P02 P02_c01.jpg scan_box=798,138,1137,220 size=700x169
2026-12-03 12:22:20 UTC  CROP  P03 P03_c01.jpg scan_box=1391,280,1632,384 size=700x302
2026-12-03 12:22:20 UTC  CROP  P03 P03_c02.jpg scan_box=585,303,697,379 size=700x475
2026-12-03 12:22:20 UTC  CROP  P04 P04_c01.jpg scan_box=786,404,967,479 size=700x290
2026-12-03 12:22:20 UTC  CROP  P05 P05_c01.jpg scan_box=1084,469,1252,548 size=700x329
2026-12-03 12:22:20 UTC  CROP  P06 P06_c01.jpg scan_box=1241,462,1594,545 size=700x165
2026-12-03 12:22:20 UTC  CROP  P08 P08_c01.jpg scan_box=1153,544,1565,627 size=700x141
2026-12-03 12:22:21 UTC  CROP  P09 P09_c01.jpg scan_box=558,646,651,715 size=700x519
2026-12-03 12:22:21 UTC  CROP  P10 P10_c01.jpg scan_box=667,644,751,715 size=700x592
2026-12-03 12:22:21 UTC  CROP  P13 P13_c01.jpg scan_box=492,698,942,798 size=700x156
2026-12-03 12:22:21 UTC  CROP  P14 P14_c01.jpg scan_box=313,820,610,889 size=700x163
2026-12-03 12:22:21 UTC  CROP  P15 P15_c01.jpg scan_box=1082,859,1442,943 size=700x163
2026-12-03 12:22:21 UTC  CROP  P16 P16_c01.jpg scan_box=525,988,615,1066 size=700x607
2026-12-03 12:22:21 UTC  CROP  P17 P17_c01.jpg scan_box=1047,957,1239,1024 size=700x244
2026-12-03 12:22:42 UTC  CROP  P19 P19_c01.jpg scan_box=728,1155,802,1230 size=691x700
2026-12-03 12:22:42 UTC  CROP  P21 P21_c01.jpg scan_box=448,1355,530,1448 size=617x700
2026-12-03 12:22:42 UTC  CROP  P22 P22_c01.jpg scan_box=575,1322,1282,1449 size=700x126
2026-12-03 12:22:42 UTC  CROP  P23 P23_c01.jpg scan_box=701,1412,965,1499 size=700x231
2026-12-03 12:22:42 UTC  CROP  P24 P24_c01.jpg scan_box=810,1495,949,1576 size=700x408
2026-12-03 12:22:43 UTC  CROP  P27 P27_c01.jpg scan_box=1166,1548,1513,1638 size=700x182
2026-12-03 12:22:43 UTC  CROP  P28 P28_c01.jpg scan_box=1235,1793,1608,1873 size=700x150
2026-12-03 12:22:43 UTC  CROP  P29 P29_c01.jpg scan_box=299,1924,621,2167 size=700x528
2026-12-03 12:22:43 UTC  CROP  P29 P29_c02.jpg scan_box=1085,1857,1666,2130 size=700x329
2026-12-03 12:22:43 UTC  CROP  P30 P30_c01.jpg scan_box=410,2254,492,2324 size=700x598
2026-12-03 12:22:43 UTC  CROP  P31 P31_c01.jpg scan_box=267,1943,554,2186 size=700x593 on=G05
2026-12-03 12:24:03 UTC  READINGS  places=26 letters=51 seen_sha256=a070a1bedcef6f05370c909b666e27efd4b3a97cc785a41d1356be1a2a31fb12
2026-12-03 12:26:28 UTC  CROP  X01 X01_c01.jpg scan_box=1235,468,1465,541 size=700x222 on=G01
2026-12-03 12:26:29 UTC  CROP  P06 P06_c02.jpg scan_box=270,574,489,665 size=700x291
2026-12-03 12:26:29 UTC  CROP  X02 X02_c01.jpg scan_box=901,2238,1296,2305 size=700x119 on=G05
2026-12-03 12:28:59 UTC  APPLY  places=26 changed=10 page_sha256=fa13d905abfa2905acca38d5b57a34415d4a650d85f8ac13e5018f08d1e767db answers_sha256=ec3637861ed4418abac383a6686fd778d79651d100a680e9d0c2d2ced83601ed unknown_commands=0
2026-12-03 12:28:59 UTC  DONE  all conditions hold
2026-12-03 13:00:29 UTC  APPLY  places=26 changed=9 page_sha256=01fc83eed16344c1a76cac3a4cb1456ad6fa2f1b5d40b369aa9a2e5ec5795051 answers_sha256=43c46a133e81a488b06c152d717da9bb249868f3f43329bf1e9d38aa39e2ae6a unknown_commands=0
2026-12-03 13:00:29 UTC  DONE  all conditions hold
2026-12-03 13:00:55 UTC  CROP  P01 P01_c01.jpg scan_box=257,166,356,228 size=700x438
2026-12-03 13:02:12 UTC  APPLY  places=26 changed=9 page_sha256=01fc83eed16344c1a76cac3a4cb1456ad6fa2f1b5d40b369aa9a2e5ec5795051 answers_sha256=43c46a133e81a488b06c152d717da9bb249868f3f43329bf1e9d38aa39e2ae6a unknown_commands=0
2026-12-03 13:02:12 UTC  DONE  all conditions hold
```
