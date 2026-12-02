# How the run worked: Q115_01_115_014

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q115_01_115_014

Page: cote 115, scan 14. Written by tools/done.py from out/progress.log, 2026-12-02 20:07:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 6 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 3 |
| SENSE | 2 |
| SKELETON | 6 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 10 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:57:21 UTC  PLACES  places=16 pictures=4 his=0 placed_by_map=27
2026-12-02 19:59:00 UTC  CROP  P01 P01_c01.jpg scan_box=169,339,717,455 size=700x148
2026-12-02 19:59:00 UTC  CROP  P01 P01_c02.jpg scan_box=1237,330,1984,449 size=700x112
2026-12-02 19:59:00 UTC  CROP  P01 P01_c03.jpg scan_box=806,560,1480,671 size=700x115
2026-12-02 19:59:01 UTC  CROP  P02 P02_c01.jpg scan_box=301,545,483,668 size=700x473
2026-12-02 19:59:01 UTC  CROP  P03 P03_c01.jpg scan_box=1410,747,1821,1044 size=700x506
2026-12-02 19:59:02 UTC  CROP  P03 P03_c02.jpg scan_box=1262,1017,1786,1332 size=700x421
2026-12-02 19:59:02 UTC  CROP  P04 P04_c01.jpg scan_box=47,937,485,1327 size=700x623
2026-12-02 19:59:02 UTC  CROP  P04 P04_c02.jpg scan_box=74,1222,523,1483 size=700x407
2026-12-02 19:59:03 UTC  CROP  P06 P06_c01.jpg scan_box=594,1120,750,1209 size=700x399
2026-12-02 19:59:03 UTC  CROP  P08 P08_c01.jpg scan_box=964,1310,1187,1395 size=700x267
2026-12-02 19:59:04 UTC  CROP  P11 P11_c01.jpg scan_box=1070,1424,1253,1508 size=700x321
2026-12-02 19:59:04 UTC  CROP  P15 P15_c01.jpg scan_box=1216,1626,1379,1709 size=700x356
2026-12-02 19:59:05 UTC  CROP  P17 P17_c01.jpg scan_box=454,1738,565,1860 size=637x700
2026-12-02 19:59:05 UTC  CROP  P18 P18_c01.jpg scan_box=790,1746,920,1844 size=700x528
2026-12-02 19:59:05 UTC  CROP  P19 P19_c01.jpg scan_box=623,1842,929,1960 size=700x270
2026-12-02 19:59:06 UTC  CROP  P20 P20_c01.jpg scan_box=971,1840,1312,1954 size=700x234
2026-12-02 19:59:06 UTC  CROP  P23 P23_c01.jpg scan_box=185,2092,314,2197 size=700x570
2026-12-02 19:59:07 UTC  CROP  P24 P24_c01.jpg scan_box=469,2097,589,2197 size=700x583
2026-12-02 19:59:07 UTC  CROP  P26 P26_c01.jpg scan_box=936,2080,1153,2182 size=700x329
2026-12-02 19:59:07 UTC  CROP  P27 P27_c01.jpg scan_box=194,2210,330,2361 size=630x700
2026-12-02 20:00:57 UTC  READINGS  places=16 letters=32 seen_sha256=b45c631146821813946ca153f1b5af40d0caebd40c947d6aeb01fba09879fc64
2026-12-02 20:04:01 UTC  CROP  X01 X01_c01.jpg scan_box=1236,1719,1560,1844 size=700x270 on=G03
2026-12-02 20:06:10 UTC  APPLY  places=16 changed=15 page_sha256=201b6269cdc2fa444aa192d2a882aff4a814acc4066c5a80cd4024501f0f4c89 answers_sha256=2ad49ddd5cc93612db826cd38b3445313234b336724d7f65f92679240f8ee299 unknown_commands=1
2026-12-02 20:06:10 UTC  DONE  all conditions hold
2026-12-02 20:06:33 UTC  APPLY  places=16 changed=15 page_sha256=9382f5ac7e18b26d3b0c7288ba41e73576b18e78aa94fd00c836375c083dd13d answers_sha256=52f5d25b311d55df7957274ae85eb2bbcfe4281ea6d7e2d3a832f7e8a3fc012a unknown_commands=0
2026-12-02 20:06:34 UTC  DONE  all conditions hold
2026-12-02 20:07:00 UTC  DONE  all conditions hold
```
