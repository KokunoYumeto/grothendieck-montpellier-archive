# How the run worked: Q101_08_101_042

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q101_08_101_042

Page: cote 101, scan 42. Written by tools/done.py from out/progress.log, 2026-12-02 09:28:33 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 3 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 8 |
| SKELETON | 5 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 9 |
| low | 1 |
| medium | 9 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:23:19 UTC  PLACES  places=19 pictures=5 his=0 placed_by_map=21
2026-12-02 08:26:56 UTC  CROP  P01 P01_c01.jpg scan_box=333,213,509,288 size=700x298
2026-12-02 08:26:56 UTC  CROP  P02 P02_c01.jpg scan_box=1243,209,1560,339 size=700x287 on=page
2026-12-02 08:26:56 UTC  CROP  P03 P03_c01.jpg scan_box=672,361,767,428 size=700x494
2026-12-02 08:26:56 UTC  CROP  P03 P03_c02.jpg scan_box=1216,369,1291,429 size=700x560
2026-12-02 08:26:57 UTC  CROP  P04 P04_c01.jpg scan_box=485,636,1024,722 size=700x112
2026-12-02 08:26:57 UTC  CROP  P06 P06_c01.jpg scan_box=1441,658,1538,720 size=700x447
2026-12-02 08:26:57 UTC  CROP  P07 P07_c01.jpg scan_box=592,749,690,828 size=700x564
2026-12-02 08:26:57 UTC  CROP  P08 P08_c01.jpg scan_box=1166,749,1269,829 size=700x544
2026-12-02 08:26:57 UTC  CROP  P12 P12_c01.jpg scan_box=114,1157,641,1337 size=700x239 on=page
2026-12-02 08:26:57 UTC  CROP  P13 P13_c01.jpg scan_box=1179,1246,1307,1331 size=700x465
2026-12-02 08:26:58 UTC  CROP  P14 P14_c01.jpg scan_box=282,1337,507,1451 size=700x355 on=page
2026-12-02 08:26:58 UTC  CROP  P15 P15_c01.jpg scan_box=574,1355,987,1446 size=700x154
2026-12-02 08:26:58 UTC  CROP  P16 P16_c01.jpg scan_box=1093,1355,1318,1432 size=700x240
2026-12-02 08:26:58 UTC  CROP  P17 P17_c01.jpg scan_box=1402,1340,1530,1424 size=700x459
2026-12-02 08:26:58 UTC  CROP  P18 P18_c01.jpg scan_box=772,1435,883,1521 size=700x542
2026-12-02 08:26:58 UTC  CROP  P18 P18_c02.jpg scan_box=1234,1443,1348,1524 size=700x497
2026-12-02 08:26:58 UTC  CROP  P19 P19_c01.jpg scan_box=606,1563,861,1636 size=700x200
2026-12-02 08:26:59 UTC  CROP  P21 P21_c01.jpg scan_box=619,1693,698,1767 size=700x656
2026-12-02 08:26:59 UTC  CROP  P22 P22_c01.jpg scan_box=1384,339,1678,655 size=651x700
2026-12-02 08:26:59 UTC  CROP  P23 P23_c01.jpg scan_box=1022,1039,1487,1192 size=700x230 on=G04
2026-12-02 08:26:59 UTC  CROP  P23 P23_c02.jpg scan_box=1466,1050,1671,1192 size=700x485 on=G04
2026-12-02 08:26:59 UTC  CROP  P24 P24_c01.jpg scan_box=53,1234,336,1440 size=700x510
2026-12-02 08:30:32 UTC  READINGS  places=19 letters=36 seen_sha256=b88ccd06cb44c9cb1c459a7a7ceebc55b6c1fe79ed3ba2aa56d38aa651a47d2f
2026-12-02 08:32:45 UTC  CROP  P03 P03_c03.jpg scan_box=761,351,875,445 size=700x577
2026-12-02 08:37:38 UTC  APPLY  places=19 changed=9 page_sha256=e89992b56ee6fc5209bf9677c60f7dcea30ab624d7a3ab80bf88167b8399ca92 answers_sha256=a79414d95bd547f89098d1734de1980d4952d2f8bb371b39dfc85046ec721c0b unknown_commands=0
2026-12-02 08:37:39 UTC  DONE  all conditions hold
2026-12-02 09:28:33 UTC  DONE  all conditions hold
```
