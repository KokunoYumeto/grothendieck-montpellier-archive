# How the run worked: Q157x5_92_157-5_460

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_92_157-5_460

Page: cote 157-5, scan 460. Written by tools/done.py from out/progress.log, 2026-12-03 15:31:58 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 4 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:25:59 UTC  PLACES  places=9 pictures=4 his=0 placed_by_map=20
2026-12-03 15:26:42 UTC  CROP  P02 P02_c01.jpg scan_box=1453,164,1598,265 size=700x488
2026-12-03 15:26:43 UTC  CROP  P03 P03_c01.jpg scan_box=354,283,487,386 size=700x542
2026-12-03 15:26:43 UTC  CROP  P07 P07_c01.jpg scan_box=1226,428,1397,506 size=700x319
2026-12-03 15:26:45 UTC  CROP  P11 P11_c01.jpg scan_box=1287,1339,1432,1419 size=700x386
2026-12-03 15:26:45 UTC  CROP  P14 P14_c01.jpg scan_box=616,1711,753,1829 size=700x603
2026-12-03 15:26:46 UTC  CROP  P15 P15_c01.jpg scan_box=1165,1724,1293,1801 size=700x421
2026-12-03 15:26:47 UTC  CROP  P16 P16_c01.jpg scan_box=258,1844,442,1923 size=700x301
2026-12-03 15:26:47 UTC  CROP  P17 P17_c01.jpg scan_box=687,1856,811,1938 size=700x463
2026-12-03 15:26:48 UTC  CROP  P18 P18_c01.jpg scan_box=272,1912,520,2010 size=700x277
2026-12-03 15:28:10 UTC  READINGS  places=9 letters=9 seen_sha256=fe95d294239f3f647f9c0e9117fd0498bd845fdfc064b9fe0ae99984ff0b46a8
2026-12-03 15:29:34 UTC  CROP  P11 P11_c02.jpg scan_box=1415,1317,1666,1453 size=700x379
2026-12-03 15:29:35 UTC  CROP  X01 X01_c01.jpg scan_box=421,2177,525,2259 size=700x552 on=G04
2026-12-03 15:29:35 UTC  CROP  X02 X02_c01.jpg scan_box=762,914,1038,1004 size=700x228 on=G03
2026-12-03 15:31:57 UTC  APPLY  places=9 changed=8 page_sha256=0a35fc42f5a53a81d2aaeaab5db6f650b360584511657e693f1814d97e1976ef answers_sha256=a4ac0bdc3d32b67e77c0524c8aa422c717979387f89da8d06491478a73c2a595 unknown_commands=0
2026-12-03 15:31:58 UTC  DONE  all conditions hold
```
