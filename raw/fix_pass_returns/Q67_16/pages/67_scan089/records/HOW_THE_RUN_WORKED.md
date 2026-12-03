# How the run worked: Q67_16_67_089

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q67_16_67_089

Page: cote 67, scan 89. Written by tools/done.py from out/progress.log, 2026-12-03 08:36:27 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 5 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 3 |
| SKELETON | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 8 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 3 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:32:32 UTC  PLACES  places=15 pictures=4 his=0 placed_by_map=17
2026-12-03 08:33:21 UTC  CROP  P02 P02_c01.jpg scan_box=1212,212,1803,315 size=700x122
2026-12-03 08:33:21 UTC  CROP  P03 P03_c01.jpg scan_box=1229,355,1494,475 size=700x317
2026-12-03 08:33:21 UTC  CROP  P05 P05_c01.jpg scan_box=1520,445,1921,595 size=700x262
2026-12-03 08:33:22 UTC  CROP  P06 P06_c01.jpg scan_box=1062,755,1287,887 size=700x411
2026-12-03 08:33:22 UTC  CROP  P06 P06_c02.jpg scan_box=1275,692,1470,806 size=700x409
2026-12-03 08:33:22 UTC  CROP  P07 P07_c01.jpg scan_box=1244,849,1317,940 size=562x700
2026-12-03 08:33:22 UTC  CROP  P08 P08_c01.jpg scan_box=1516,861,1599,977 size=501x700
2026-12-03 08:33:22 UTC  CROP  P09 P09_c01.jpg scan_box=1500,948,1747,1049 size=700x286
2026-12-03 08:33:22 UTC  CROP  P09 P09_c02.jpg scan_box=1024,1056,1535,1201 size=700x199
2026-12-03 08:33:23 UTC  CROP  P10 P10_c01.jpg scan_box=291,1254,417,1386 size=668x700
2026-12-03 08:33:23 UTC  CROP  P12 P12_c01.jpg scan_box=986,1323,1355,1483 size=700x304
2026-12-03 08:33:23 UTC  CROP  P13 P13_c01.jpg scan_box=1389,1331,1560,1422 size=700x373
2026-12-03 08:33:23 UTC  CROP  P14 P14_c01.jpg scan_box=810,1483,1115,1576 size=700x213
2026-12-03 08:33:23 UTC  CROP  P15 P15_c01.jpg scan_box=1933,1423,2034,1580 size=450x700
2026-12-03 08:33:23 UTC  CROP  P16 P16_c01.jpg scan_box=1193,1585,1429,1678 size=700x276
2026-12-03 08:33:23 UTC  CROP  P17 P17_c01.jpg scan_box=842,1785,1058,1987 size=700x655
2026-12-03 08:34:28 UTC  READINGS  places=15 letters=30 seen_sha256=85ce210e4df12df82e6cd325f1bb8e447d2f173cd170f79ab27f1c123ad54ebc
2026-12-03 08:35:04 UTC  CROP  X01 X01_c01.jpg scan_box=1702,667,1882,764 size=700x377 on=G02
2026-12-03 08:35:04 UTC  CROP  X01 X01_c02.jpg scan_box=1926,718,2102,859 size=700x561 on=G02
2026-12-03 08:35:04 UTC  CROP  X02 X02_c01.jpg scan_box=777,897,931,996 size=700x450 on=G02
2026-12-03 08:36:26 UTC  APPLY  places=15 changed=11 page_sha256=786acee070d1e355a00bf08334d903cdd0cd97e9461db384b20ab21c0b10c901 answers_sha256=ac954dd53818f708aacc62b9b002fdce83ad4efa9b06f0375e29d8fdd377f0ed unknown_commands=0
2026-12-03 08:36:26 UTC  DONE  all conditions hold
```
