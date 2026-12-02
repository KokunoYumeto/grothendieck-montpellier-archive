# How the run worked: Q158_10_158_059

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q158_10_158_059

Page: cote 158, scan 59. Written by tools/done.py from out/progress.log, 2026-12-02 13:04:05 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 2 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:51:14 UTC  PLACES  places=8 pictures=3 his=0 placed_by_map=6
2026-12-02 12:53:16 UTC  CROP  P01 P01_c01.jpg scan_box=1243,540,1383,625 size=700x425
2026-12-02 12:53:16 UTC  CROP  P02 P02_c01.jpg scan_box=106,828,554,1135 size=700x480 on=G02
2026-12-02 12:53:16 UTC  CROP  P03 P03_c01.jpg scan_box=567,1263,1199,1381 size=700x131
2026-12-02 12:53:16 UTC  CROP  P03 P03_c02.jpg scan_box=589,1508,719,1611 size=700x555 on=G03
2026-12-02 12:53:17 UTC  CROP  P04 P04_c01.jpg scan_box=862,1582,1481,1697 size=700x130 on=G03
2026-12-02 12:53:17 UTC  CROP  P05 P05_c01.jpg scan_box=893,1701,1108,1801 size=700x326
2026-12-02 12:53:17 UTC  CROP  P05 P05_c02.jpg scan_box=1261,1797,1416,1896 size=700x447
2026-12-02 12:53:18 UTC  CROP  P06 P06_c01.jpg scan_box=814,2172,987,2250 size=700x316
2026-12-02 12:53:18 UTC  CROP  P07 P07_c01.jpg scan_box=1282,846,1670,1102 size=700x462 on=G02
2026-12-02 12:53:18 UTC  CROP  P08 P08_c01.jpg scan_box=18,1493,722,2013 size=700x517 on=G03
2026-12-02 12:53:18 UTC  CROP  P08 P08_c02.jpg scan_box=252,1358,712,1581 size=700x339 on=G03
2026-12-02 12:55:43 UTC  READINGS  places=8 letters=15 seen_sha256=b11c984204d21f3f7ffa59ab7169ddfe47e0ed19e54012868770d0e8a2b65020
2026-12-02 12:58:11 UTC  CROP  P05 P05_c03.jpg scan_box=1312,1788,1640,2066 size=700x593
2026-12-02 13:01:05 UTC  APPLY  places=8 changed=4 page_sha256=9eb6271b6bd597b2992c64a2d54bc32015864d1e917d877e3bbd962c1a4ad213 answers_sha256=440fa50508b2a6bbedb141f9736f1a38a9b5e440813bb73b77156b5779e58b4e unknown_commands=0
2026-12-02 13:01:05 UTC  DONE  all conditions hold
2026-12-02 13:02:52 UTC  APPLY  places=8 changed=5 page_sha256=a952eca8a9ce60ca75ec56694ccfd6d74f1de011e6a92fe9c65aca6348a6a938 answers_sha256=56d2c3b5db056528b89435c9ac4b2720155d7833dcb539595e21e60cdff0c60b unknown_commands=0
2026-12-02 13:02:52 UTC  DONE  all conditions hold
2026-12-02 13:04:05 UTC  DONE  all conditions hold
```
