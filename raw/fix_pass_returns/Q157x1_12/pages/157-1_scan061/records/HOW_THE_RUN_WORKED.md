# How the run worked: Q157x1_12_157-1_061

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_12_157-1_061

Page: cote 157-1, scan 61. Written by tools/done.py from out/progress.log, 2026-12-03 16:01:19 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 3 |
| low | 3 |
| medium | 7 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:48:02 UTC  PLACES  places=13 pictures=5 his=0 placed_by_map=19
2026-12-03 15:49:31 UTC  CROP  P01 P01_c01.jpg scan_box=512,129,865,247 size=700x234
2026-12-03 15:49:32 UTC  CROP  P02 P02_c01.jpg scan_box=1147,203,1515,307 size=700x198
2026-12-03 15:49:32 UTC  CROP  P04 P04_c01.jpg scan_box=249,440,399,509 size=700x322
2026-12-03 15:49:32 UTC  CROP  P05 P05_c01.jpg scan_box=514,533,592,605 size=700x646
2026-12-03 15:49:33 UTC  CROP  P07 P07_c01.jpg scan_box=956,732,1070,789 size=700x350
2026-12-03 15:49:33 UTC  CROP  P08 P08_c01.jpg scan_box=636,819,811,917 size=700x392
2026-12-03 15:49:33 UTC  CROP  P09 P09_c01.jpg scan_box=794,786,1356,868 size=700x102
2026-12-03 15:49:34 UTC  CROP  P10 P10_c01.jpg scan_box=1461,772,1584,877 size=700x598
2026-12-03 15:49:34 UTC  CROP  P15 P15_c01.jpg scan_box=618,1308,1326,1426 size=700x117
2026-12-03 15:49:35 UTC  CROP  P17 P17_c01.jpg scan_box=1006,1648,1063,1713 size=614x700 on=G04
2026-12-03 15:49:35 UTC  CROP  P21 P21_c01.jpg scan_box=386,2229,832,2355 size=700x198 on=G05
2026-12-03 15:49:36 UTC  CROP  P21 P21_c02.jpg scan_box=816,2221,1292,2356 size=700x199 on=G05
2026-12-03 15:49:36 UTC  CROP  P22 P22_c01.jpg scan_box=1270,2078,1413,2266 size=532x700 on=G05
2026-12-03 15:49:36 UTC  CROP  P23 P23_c01.jpg scan_box=1287,2009,1670,2352 size=700x627 on=G05
2026-12-03 15:49:37 UTC  CROP  P16 P16_c01.jpg scan_box=504,1521,969,1646 size=700x188 on=G04
2026-12-03 15:51:39 UTC  CROP  P15 P15_c02.jpg scan_box=862,1306,1084,1405 size=700x312
2026-12-03 15:51:39 UTC  CROP  P22 P22_c02.jpg scan_box=1234,2097,1421,2280 size=700x685 on=G05
2026-12-03 15:52:52 UTC  READINGS  places=13 letters=13 seen_sha256=77bdc8ce93d5f9463bfaf95989d9e742d37f89b17254941935a8b34600896c2b
2026-12-03 15:56:17 UTC  READINGS  places=13 letters=13 seen_sha256=07dbbd1c7063171669b81e29bec43d8a675021f0f081bc14460928addd776517
2026-12-03 15:56:18 UTC  CROP  X01 X01_c01.jpg scan_box=963,1925,1233,1995 size=700x181 on=G05
2026-12-03 15:56:18 UTC  CROP  X02 X02_c01.jpg scan_box=779,626,1092,769 size=700x320 on=G02
2026-12-03 15:56:18 UTC  CROP  X03 X03_c01.jpg scan_box=1279,868,1559,947 size=700x198 on=G02
2026-12-03 15:58:41 UTC  CROP  X04 X04_c01.jpg scan_box=1249,1041,1479,1111 size=700x213 on=G02
2026-12-03 16:00:20 UTC  APPLY  places=13 changed=11 page_sha256=ab11f18d1c7beea25b7a39b129ca6683673baa2fb63d45b9c47a8e88661e02c2 answers_sha256=75e2209fe8d090666fbee2837ab85f73a1cc8a1cf2adbf937ce3d46dfcc64adc unknown_commands=0
2026-12-03 16:00:20 UTC  DONE  all conditions hold
2026-12-03 16:01:19 UTC  DONE  all conditions hold
```
