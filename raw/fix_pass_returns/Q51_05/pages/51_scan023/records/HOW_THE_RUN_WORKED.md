# How the run worked: Q51_05_51_023

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q51_05_51_023

Page: cote 51, scan 23. Written by tools/done.py from out/progress.log, 2026-12-02 12:41:45 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 9 |
| low | 3 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 8 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:14:47 UTC  PLACES  places=14 pictures=4 his=0 placed_by_map=18
2026-12-02 12:17:59 UTC  CROP  P01 P01_c01.jpg scan_box=594,258,846,351 size=700x258
2026-12-02 12:17:59 UTC  CROP  P02 P02_c01.jpg scan_box=1054,309,1493,383 size=700x118
2026-12-02 12:17:59 UTC  CROP  P03 P03_c01.jpg scan_box=1381,398,1560,468 size=700x274
2026-12-02 12:18:00 UTC  CROP  P05 P05_c01.jpg scan_box=317,565,610,658 size=700x222
2026-12-02 12:18:00 UTC  CROP  P08 P08_c01.jpg scan_box=1321,849,1431,925 size=700x484
2026-12-02 12:18:00 UTC  CROP  P10 P10_c01.jpg scan_box=368,1261,552,1375 size=700x434
2026-12-02 12:18:00 UTC  CROP  P11 P11_c01.jpg scan_box=942,1270,1057,1344 size=700x450
2026-12-02 12:18:00 UTC  CROP  P13 P13_c01.jpg scan_box=1417,1336,1571,1412 size=700x345
2026-12-02 12:18:01 UTC  CROP  P16 P16_c01.jpg scan_box=1389,1561,1658,1634 size=700x190
2026-12-02 12:18:01 UTC  CROP  P17 P17_c01.jpg scan_box=714,1677,1214,1767 size=700x126
2026-12-02 12:18:01 UTC  CROP  P17 P17_c02.jpg scan_box=1401,1633,1675,1729 size=700x245
2026-12-02 12:18:01 UTC  CROP  P17 P17_c03.jpg scan_box=1274,1723,1525,1887 size=700x457
2026-12-02 12:18:01 UTC  CROP  P18 P18_c01.jpg scan_box=561,1815,881,1967 size=700x332
2026-12-02 12:18:02 UTC  CROP  P19 P19_c01.jpg scan_box=106,1211,407,1653 size=477x700
2026-12-02 12:18:02 UTC  CROP  P21 P21_c01.jpg scan_box=1430,1805,1674,2110 size=560x700
2026-12-02 12:23:08 UTC  READINGS  places=14 letters=24 seen_sha256=42fcc75e5021a6aaa913ddbb8c93cfe009277d94ad80e0958fa20279a3bd97df
2026-12-02 12:30:11 UTC  CROP  P17 P17_c04.jpg scan_box=809,1681,938,1757 size=700x412
2026-12-02 12:30:11 UTC  CROP  X01 X01_c01.jpg scan_box=921,1957,1292,2038 size=700x153 on=G04
2026-12-02 12:39:19 UTC  APPLY  places=14 changed=5 page_sha256=a6fc2a89b29ea79d223d394089bb29e32c2d1beb0736bdcdf40f248b5baf240f answers_sha256=622b261bde23c94cef7fbf796667b52798070ea23369417e39f4edcdf0420bcd unknown_commands=0
2026-12-02 12:39:19 UTC  DONE  all conditions hold
2026-12-02 12:41:45 UTC  DONE  all conditions hold
```
