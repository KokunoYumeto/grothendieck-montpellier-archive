# How the run worked: Q135_02_135_015

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q135_02_135_015

Page: cote 135, scan 15. Written by tools/done.py from out/progress.log, 2026-12-02 09:42:17 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 2 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 3 |
| SKELETON | 4 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 14 |
| low | 3 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| changed, without a close-up | 1 |
| kept, on a close-up | 11 |
| kept, without a close-up | 3 |

Changed without a close-up: P09 (none (G02 x0.75)).

## The log

```
2026-12-02 09:28:48 UTC  PLACES  places=19 pictures=6 his=0 placed_by_map=27
2026-12-02 09:30:28 UTC  CROP  P02 P02_c01.jpg scan_box=729,230,864,296 size=700x342
2026-12-02 09:30:28 UTC  CROP  P03 P03_c01.jpg scan_box=496,276,1084,348 size=700x86
2026-12-02 09:30:28 UTC  CROP  P03 P03_c02.jpg scan_box=1188,279,1407,346 size=700x214
2026-12-02 09:30:28 UTC  CROP  P06 P06_c01.jpg scan_box=865,409,1480,521 size=700x127
2026-12-02 09:30:28 UTC  CROP  P07 P07_c01.jpg scan_box=1499,500,1592,597 size=671x700
2026-12-02 09:30:28 UTC  CROP  P08 P08_c01.jpg scan_box=513,648,586,737 size=574x700
2026-12-02 09:30:29 UTC  CROP  P11 P11_c01.jpg scan_box=405,783,1009,891 size=700x125
2026-12-02 09:30:29 UTC  CROP  P11 P11_c02.jpg scan_box=754,689,1106,815 size=700x251
2026-12-02 09:30:29 UTC  CROP  P13 P13_c01.jpg scan_box=1149,815,1257,908 size=700x603
2026-12-02 09:30:29 UTC  CROP  P14 P14_c01.jpg scan_box=1035,930,1387,1029 size=700x197
2026-12-02 09:30:29 UTC  CROP  P15 P15_c01.jpg scan_box=377,1077,803,1172 size=700x156
2026-12-02 09:30:29 UTC  CROP  P18 P18_c01.jpg scan_box=1371,1119,1525,1204 size=700x386
2026-12-02 09:30:30 UTC  CROP  P19 P19_c01.jpg scan_box=1402,1223,1589,1333 size=700x412
2026-12-02 09:30:30 UTC  CROP  P21 P21_c01.jpg scan_box=762,1531,1054,1627 size=700x230
2026-12-02 09:30:30 UTC  CROP  P23 P23_c01.jpg scan_box=1424,1603,1590,1701 size=700x413
2026-12-02 09:30:30 UTC  CROP  P27 P27_c01.jpg scan_box=1287,2088,1551,2183 size=700x252
2026-12-02 09:30:30 UTC  CROP  P28 P28_c01.jpg scan_box=39,725,351,885 size=700x359 on=page.jpg
2026-12-02 09:30:30 UTC  CROP  X01 X01_c01.jpg scan_box=990,242,1083,299 size=700x429 on=G01
2026-12-02 09:31:25 UTC  CROP  P11 P11_c03.jpg scan_box=612,788,727,845 size=700x347
2026-12-02 09:31:25 UTC  CROP  P11 P11_c04.jpg scan_box=674,822,778,880 size=700x390
2026-12-02 09:31:59 UTC  READINGS  places=19 letters=38 seen_sha256=58efd2324ab2cca73f22e3934ff2c139f60ca5d985ece05b15375d59b4988dc9
2026-12-02 09:34:06 UTC  CROP  P03 P03_c03.jpg scan_box=510,346,605,422 size=700x560
2026-12-02 09:36:12 UTC  APPLY  places=19 changed=6 page_sha256=2eb937013504f3e48e11266f146ab4d7f7a65f90e935f75ce8bff35b1f539c75 answers_sha256=63b30a5b66e8538ae9aae2c25dab2658c0ddf98dfaa503ee0357ab487025bc91 unknown_commands=0
2026-12-02 09:36:13 UTC  DONE  all conditions hold
2026-12-02 09:40:43 UTC  DONE  all conditions hold
2026-12-02 09:42:17 UTC  DONE  all conditions hold
```
