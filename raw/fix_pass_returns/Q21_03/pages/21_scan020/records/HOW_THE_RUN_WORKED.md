# How the run worked: Q21_03_21_020

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q21_03_21_020

Page: cote 21, scan 20. Written by tools/done.py from out/progress.log, 2026-12-03 08:51:36 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 26 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

26 places listed.

| by choice | places |
|---|---|
| a letter | 18 |
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 9 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 21 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 13 |
| kept, without a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:34:34 UTC  PLACES  places=26 pictures=3 his=0 placed_by_map=32
2026-12-03 08:36:25 UTC  CROP  P01 P01_c01.jpg scan_box=647,98,932,177 size=700x194
2026-12-03 08:36:25 UTC  CROP  P04 P04_c01.jpg scan_box=1177,411,1265,494 size=700x660
2026-12-03 08:36:25 UTC  CROP  P05 P05_c01.jpg scan_box=1253,424,1331,492 size=700x610
2026-12-03 08:36:25 UTC  CROP  P06 P06_c01.jpg scan_box=325,559,379,619 size=630x700
2026-12-03 08:36:26 UTC  CROP  P14 P14_c01.jpg scan_box=331,765,422,859 size=678x700
2026-12-03 08:36:26 UTC  CROP  P15 P15_c01.jpg scan_box=1351,725,1573,852 size=700x400
2026-12-03 08:36:26 UTC  CROP  P21 P21_c01.jpg scan_box=382,1123,1004,1319 size=700x221
2026-12-03 08:36:26 UTC  CROP  P22 P22_c01.jpg scan_box=369,1318,923,1417 size=700x125
2026-12-03 08:36:26 UTC  CROP  P23 P23_c01.jpg scan_box=962,1393,1208,1495 size=700x290
2026-12-03 08:36:26 UTC  CROP  P24 P24_c01.jpg scan_box=573,1623,672,1690 size=700x474
2026-12-03 08:36:26 UTC  CROP  P25 P25_c01.jpg scan_box=1011,1752,1589,1851 size=700x120
2026-12-03 08:36:27 UTC  CROP  P26 P26_c01.jpg scan_box=1196,1789,1669,1932 size=700x212
2026-12-03 08:36:27 UTC  CROP  P27 P27_c01.jpg scan_box=1204,1938,1439,2015 size=700x229
2026-12-03 08:36:27 UTC  CROP  P28 P28_c01.jpg scan_box=575,2017,920,2096 size=700x160
2026-12-03 08:36:27 UTC  CROP  P29 P29_c01.jpg scan_box=659,2082,929,2148 size=700x171
2026-12-03 08:36:27 UTC  CROP  P30 P30_c01.jpg scan_box=1022,2081,1210,2147 size=700x246
2026-12-03 08:36:27 UTC  CROP  P32 P32_c01.jpg scan_box=1426,2086,1568,2144 size=700x286
2026-12-03 08:36:27 UTC  CROP  P33 P33_c01.jpg scan_box=34,1846,387,2072 size=700x448 on=page.jpg
2026-12-03 08:36:28 UTC  CROP  P34 P34_c01.jpg scan_box=1060,1857,1670,2018 size=700x185 on=page.jpg
2026-12-03 08:37:54 UTC  READINGS  places=26 letters=52 seen_sha256=dc7d54dbff8e7bef324343ff3d17045aac0629a178eea13f5f87b50912694112
2026-12-03 08:40:15 UTC  CROP  P34 P34_c02.jpg scan_box=1348,730,1573,861 size=700x408 on=G02
2026-12-03 08:41:12 UTC  APPLY-STOPPED  rows P25 and P33 cover the same stretch of the page; decide them as one: give both the same reading of the whole stretch.
2026-12-03 08:41:39 UTC  APPLY-STOPPED  rows P25 and P33 cover the same stretch of the page; decide them as one: give both the same reading of the whole stretch.
2026-12-03 08:42:13 UTC  APPLY  places=26 changed=6 page_sha256=695181cb6bd2f990f6bf5e3e31f7bfd6e90c07372ae2d2fd2e11fb49753a5462 answers_sha256=290e266bea5298d949b6b06003e07c1ea1bbc7cd7ad1813305b75f538f4d8fc5 unknown_commands=0
2026-12-03 08:42:13 UTC  DONE  all conditions hold
2026-12-03 08:51:36 UTC  APPLY  places=26 changed=6 page_sha256=695181cb6bd2f990f6bf5e3e31f7bfd6e90c07372ae2d2fd2e11fb49753a5462 answers_sha256=460d8f961b028170bb06c0e29e90cf63df5aa6fd9b96e11ab41a7ab5412a6b79 unknown_commands=0
2026-12-03 08:51:36 UTC  DONE  all conditions hold
```
