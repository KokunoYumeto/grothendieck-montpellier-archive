# How the run worked: Q33_02_33_028

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q33_02_33_028

Page: cote 33, scan 28. Written by tools/done.py from out/progress.log, 2026-12-02 12:08:45 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 7 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 4 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 1 |
| SKELETON | 6 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 12 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 7 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:24:06 UTC  PLACES  places=18 pictures=5 his=0 placed_by_map=21
2026-12-02 11:24:53 UTC  CROP  P02 P02_c01.jpg scan_box=1029,256,1399,380 size=700x235
2026-12-02 11:24:53 UTC  CROP  P02 P02_c02.jpg scan_box=655,269,795,372 size=700x515
2026-12-02 11:24:53 UTC  CROP  P03 P03_c01.jpg scan_box=674,384,1195,479 size=700x128
2026-12-02 11:24:53 UTC  CROP  P04 P04_c01.jpg scan_box=528,557,680,655 size=700x451
2026-12-02 11:24:53 UTC  CROP  P05 P05_c01.jpg scan_box=563,777,697,879 size=700x533 on=G02
2026-12-02 11:24:54 UTC  CROP  P06 P06_c01.jpg scan_box=283,1005,438,1116 size=700x501
2026-12-02 11:24:54 UTC  CROP  P09 P09_c01.jpg scan_box=658,1285,1586,1398 size=700x85
2026-12-02 11:24:54 UTC  CROP  P10 P10_c01.jpg scan_box=296,1418,433,1500 size=700x419
2026-12-02 11:24:54 UTC  CROP  P13 P13_c01.jpg scan_box=1270,1464,1501,1558 size=700x285
2026-12-02 11:24:54 UTC  CROP  P14 P14_c01.jpg scan_box=654,1677,766,1740 size=700x394
2026-12-02 11:24:54 UTC  CROP  P16 P16_c01.jpg scan_box=848,1736,1097,1824 size=700x247
2026-12-02 11:24:55 UTC  CROP  P18 P18_c01.jpg scan_box=410,1922,976,2016 size=700x116
2026-12-02 11:24:55 UTC  CROP  P21 P21_c01.jpg scan_box=1447,1986,1587,2042 size=700x280
2026-12-02 11:24:55 UTC  CROP  P23 P23_c01.jpg scan_box=1024,941,1611,1147 size=700x246 on=G03
2026-12-02 11:24:55 UTC  CROP  P23 P23_c02.jpg scan_box=1029,1127,1611,1227 size=700x120 on=G03
2026-12-02 11:25:52 UTC  READINGS  places=18 letters=35 seen_sha256=8df001276ac4d7ed4687249eb2162844fb47dbc25789b6af30e17f7c443965d7
2026-12-02 11:26:54 UTC  CROP  P23 P23_c03.jpg scan_box=1114,943,1242,1005 size=700x339 on=G03
2026-12-02 11:26:54 UTC  CROP  X01 X01_c01.jpg scan_box=302,2013,490,2088 size=700x279 on=G05
2026-12-02 11:26:55 UTC  CROP  X02 X02_c01.jpg scan_box=295,1516,577,1599 size=700x206 on=G04
2026-12-02 11:26:55 UTC  CROP  P11 P11_c01.jpg scan_box=990,1366,1203,1456 size=700x296
2026-12-02 11:26:55 UTC  CROP  P17 P17_c01.jpg scan_box=1289,1735,1478,1839 size=700x385
2026-12-02 11:27:49 UTC  CROP  X01 X01_c02.jpg scan_box=1429,1368,1541,1456 size=700x550 on=G04
2026-12-02 11:30:26 UTC  APPLY  places=18 changed=9 page_sha256=05f2689fcb701ac7e29e27cad9f8b55aee527a55885900ee49b72b5a9783839f answers_sha256=1ad6cd4a35359e581e7b03ef197ff50a14729e858af56b8a761c0460201856eb unknown_commands=0
2026-12-02 11:30:26 UTC  DONE  all conditions hold
2026-12-02 12:02:58 UTC  CROP  P09 P09_c02.jpg scan_box=924,1281,1315,1331 size=700x90 on=G04
2026-12-02 12:03:54 UTC  APPLY  places=18 changed=9 page_sha256=05f2689fcb701ac7e29e27cad9f8b55aee527a55885900ee49b72b5a9783839f answers_sha256=1ad6cd4a35359e581e7b03ef197ff50a14729e858af56b8a761c0460201856eb unknown_commands=0
2026-12-02 12:03:54 UTC  DONE  all conditions hold
2026-12-02 12:08:45 UTC  DONE  all conditions hold
```
