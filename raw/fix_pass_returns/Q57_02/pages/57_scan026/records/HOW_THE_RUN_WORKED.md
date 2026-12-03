# How the run worked: Q57_02_57_026

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_02_57_026

Page: cote 57, scan 26. Written by tools/done.py from out/progress.log, 2026-12-03 14:22:53 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 8 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 13 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |
| kept, on a close-up | 17 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:17:08 UTC  PLACES  places=19 pictures=6 his=0 placed_by_map=36
2026-12-03 14:18:00 UTC  CROP  P04 P04_c01.jpg scan_box=300,497,846,620 size=700x158
2026-12-03 14:18:00 UTC  CROP  P07 P07_c01.jpg scan_box=303,649,421,730 size=700x481
2026-12-03 14:18:00 UTC  CROP  P11 P11_c01.jpg scan_box=1111,730,1265,787 size=700x259
2026-12-03 14:18:01 UTC  CROP  P12 P12_c01.jpg scan_box=312,954,539,1014 size=700x185
2026-12-03 14:18:01 UTC  CROP  P17 P17_c01.jpg scan_box=1459,1080,1708,1168 size=700x247
2026-12-03 14:18:01 UTC  CROP  P18 P18_c01.jpg scan_box=342,1224,441,1294 size=700x495
2026-12-03 14:18:01 UTC  CROP  P19 P19_c01.jpg scan_box=1247,1174,1421,1259 size=700x342
2026-12-03 14:18:01 UTC  CROP  P20 P20_c01.jpg scan_box=339,1313,487,1397 size=700x397
2026-12-03 14:18:01 UTC  CROP  P22 P22_c01.jpg scan_box=765,1288,847,1373 size=675x700
2026-12-03 14:18:01 UTC  CROP  P23 P23_c01.jpg scan_box=854,1285,1051,1356 size=700x252
2026-12-03 14:18:02 UTC  CROP  P25 P25_c01.jpg scan_box=663,1411,1504,1524 size=700x94
2026-12-03 14:18:02 UTC  CROP  P28 P28_c01.jpg scan_box=1115,1559,1340,1649 size=700x280
2026-12-03 14:18:02 UTC  CROP  P31 P31_c01.jpg scan_box=576,1855,807,1927 size=700x218
2026-12-03 14:18:02 UTC  CROP  P32 P32_c01.jpg scan_box=798,1845,1325,1912 size=700x89
2026-12-03 14:18:02 UTC  CROP  P33 P33_c01.jpg scan_box=75,1967,434,2042 size=700x146 on=G06
2026-12-03 14:18:02 UTC  CROP  P34 P34_c01.jpg scan_box=404,1950,1028,2023 size=700x82
2026-12-03 14:18:03 UTC  CROP  P35 P35_c01.jpg scan_box=416,2012,1075,2165 size=700x163
2026-12-03 14:18:03 UTC  CROP  P37 P37_c01.jpg scan_box=23,944,274,1111 size=700x466 on=G03
2026-12-03 14:18:38 UTC  CROP  P34 P34_c02.jpg scan_box=1016,1894,1665,1957 size=700x68
2026-12-03 14:18:38 UTC  CROP  P34 P34_c03.jpg scan_box=820,1954,1257,2002 size=700x77
2026-12-03 14:18:38 UTC  CROP  P33 P33_c02.jpg scan_box=758,1825,1196,1895 size=700x112 on=G06
2026-12-03 14:18:38 UTC  CROP  P28 P28_c02.jpg scan_box=956,1563,1247,1638 size=700x180
2026-12-03 14:19:08 UTC  CROP  P33 P33_c03.jpg scan_box=1017,1898,1656,1952 size=700x59 on=G06
2026-12-03 14:19:39 UTC  READINGS  places=19 letters=38 seen_sha256=03f82afe674007367539256f0703348270b8b2406c1fa45fc47df3d67b4dba30
2026-12-03 14:21:24 UTC  CROP  X01 X01_c01.jpg scan_box=502,1592,928,1672 size=700x131 on=G04
2026-12-03 14:22:53 UTC  APPLY  places=19 changed=1 page_sha256=d69d2716edf4e6d7286e8374673179e63619dcf04f5d3a4b2a495a4e2214d85a answers_sha256=ec4242aad78c3d654f41734d63a202d35ca651a7cebddb959c5173eb67d5e098 unknown_commands=0
2026-12-03 14:22:53 UTC  DONE  all conditions hold
```
