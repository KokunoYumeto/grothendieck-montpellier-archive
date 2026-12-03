# How the run worked: Q64_15_64_025

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q64_15_64_025

Page: cote 64, scan 25. Written by tools/done.py from out/progress.log, 2026-12-03 15:37:01 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 3 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| SKELETON | 12 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 13 |
| low | 2 |
| medium | 8 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 12 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:14:51 UTC  PLACES  places=23 pictures=6 his=0 placed_by_map=25
2026-12-03 15:16:39 UTC  CROP  P03 P03_c01.jpg scan_box=1556,340,1653,435 size=700x686
2026-12-03 15:16:40 UTC  CROP  P04 P04_c01.jpg scan_box=256,561,394,639 size=700x396
2026-12-03 15:16:40 UTC  CROP  P05 P05_c01.jpg scan_box=1109,637,1276,745 size=700x453
2026-12-03 15:16:40 UTC  CROP  P06 P06_c01.jpg scan_box=728,775,1213,879 size=700x150
2026-12-03 15:16:40 UTC  CROP  P07 P07_c01.jpg scan_box=1252,744,1392,830 size=700x430
2026-12-03 15:16:41 UTC  CROP  P09 P09_c01.jpg scan_box=839,986,1041,1080 size=700x326
2026-12-03 15:16:41 UTC  CROP  P10 P10_c01.jpg scan_box=1267,927,1652,1038 size=700x202
2026-12-03 15:16:41 UTC  CROP  P11 P11_c01.jpg scan_box=1282,1004,1521,1118 size=700x334
2026-12-03 15:16:41 UTC  CROP  P15 P15_c01.jpg scan_box=1087,1307,1624,1430 size=700x160
2026-12-03 15:16:42 UTC  CROP  P16 P16_c01.jpg scan_box=583,1466,1155,1599 size=700x163
2026-12-03 15:16:42 UTC  CROP  P17 P17_c01.jpg scan_box=595,1601,707,1707 size=700x662
2026-12-03 15:16:42 UTC  CROP  P18 P18_c01.jpg scan_box=843,1583,972,1693 size=700x597
2026-12-03 15:16:42 UTC  CROP  P19 P19_c01.jpg scan_box=215,1717,465,1854 size=700x384
2026-12-03 15:16:43 UTC  CROP  P20 P20_c01.jpg scan_box=516,1695,872,1821 size=700x248
2026-12-03 15:16:43 UTC  CROP  P21 P21_c01.jpg scan_box=523,1794,722,1886 size=700x324
2026-12-03 15:16:43 UTC  CROP  P22 P22_c01.jpg scan_box=814,1836,981,1934 size=700x411
2026-12-03 15:16:43 UTC  CROP  P23 P23_c01.jpg scan_box=980,1831,1236,1928 size=700x265
2026-12-03 15:16:43 UTC  CROP  P24 P24_c01.jpg scan_box=319,2003,410,2076 size=700x562
2026-12-03 15:16:44 UTC  CROP  P25 P25_c01.jpg scan_box=233,2106,326,2196 size=700x677
2026-12-03 15:16:44 UTC  CROP  P26 P26_c01.jpg scan_box=3,1453,343,1928 size=501x700 on=page.jpg
2026-12-03 15:16:44 UTC  CROP  X01 X01_c01.jpg scan_box=1309,147,1384,236 size=590x700 on=G01
2026-12-03 15:18:31 UTC  CROP  P26 P26_c02.jpg scan_box=7,1477,259,1725 size=700x689 on=page.jpg
2026-12-03 15:18:31 UTC  CROP  P26 P26_c03.jpg scan_box=3,1653,339,1936 size=700x590 on=page.jpg
2026-12-03 15:18:32 UTC  CROP  P08 P08_c01.jpg scan_box=429,1009,539,1073 size=700x407
2026-12-03 15:19:28 UTC  READINGS  places=23 letters=45 seen_sha256=050fb48e514ef1cbc708a6007281efa71de89693867aaeb5307fab3fe221afe6
2026-12-03 15:21:29 UTC  CROP  X02 X02_c01.jpg scan_box=646,858,1199,968 size=700x139 on=G03
2026-12-03 15:23:17 UTC  APPLY  places=23 changed=11 page_sha256=15e854425184250f0ef85698d059331a0e039bb7b031b7286a19b29e357aecee answers_sha256=7e1e38bced515d78babb5443d03f9c1f5d0412b8c1b1c90998e0a48174d42779 unknown_commands=0
2026-12-03 15:23:17 UTC  DONE  all conditions hold
2026-12-03 15:37:01 UTC  DONE  all conditions hold
```
