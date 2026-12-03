# How the run worked: Q157x3_66_157-3_331

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_66_157-3_331

Page: cote 157-3, scan 331. Written by tools/done.py from out/progress.log, 2026-12-03 17:17:47 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 7 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 6 |
| SENSE | 3 |
| SKELETON | 4 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 6 |
| low | 3 |
| medium | 9 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| changed, without a close-up | 1 |
| kept, on a close-up | 5 |

Changed without a close-up: P18 (none (G03 x0.61)).

## The log

```
2026-12-03 17:06:54 UTC  PLACES  places=18 pictures=4 his=0 placed_by_map=26
2026-12-03 17:08:32 UTC  CROP  P03 P03_c01.jpg scan_box=324,572,392,642 size=680x700
2026-12-03 17:08:32 UTC  CROP  P04 P04_c01.jpg scan_box=468,516,960,634 size=700x168
2026-12-03 17:08:33 UTC  CROP  P06 P06_c01.jpg scan_box=1015,746,1302,851 size=700x256
2026-12-03 17:08:33 UTC  CROP  P07 P07_c01.jpg scan_box=1229,741,1335,816 size=700x495
2026-12-03 17:08:33 UTC  CROP  P08 P08_c01.jpg scan_box=1404,764,1471,831 size=700x700
2026-12-03 17:08:33 UTC  CROP  P12 P12_c01.jpg scan_box=816,901,1387,1009 size=700x132
2026-12-03 17:08:34 UTC  CROP  P13 P13_c01.jpg scan_box=383,1120,727,1230 size=700x224
2026-12-03 17:08:34 UTC  CROP  P13 P13_c02.jpg scan_box=1093,1062,1538,1168 size=700x167
2026-12-03 17:08:34 UTC  CROP  P14 P14_c01.jpg scan_box=538,1292,828,1385 size=700x224
2026-12-03 17:08:34 UTC  CROP  P16 P16_c01.jpg scan_box=1536,1194,1667,1292 size=700x524
2026-12-03 17:08:34 UTC  CROP  P17 P17_c01.jpg scan_box=357,1459,473,1530 size=700x428
2026-12-03 17:08:35 UTC  CROP  P19 P19_c01.jpg scan_box=255,1508,608,1593 size=700x169
2026-12-03 17:08:35 UTC  CROP  P20 P20_c01.jpg scan_box=542,1555,926,1654 size=700x180 on=G04
2026-12-03 17:08:35 UTC  CROP  P20 P20_c02.jpg scan_box=910,1532,1185,1669 size=700x349 on=G04
2026-12-03 17:08:35 UTC  CROP  P21 P21_c01.jpg scan_box=338,1731,732,1835 size=700x185
2026-12-03 17:08:36 UTC  CROP  P21 P21_c02.jpg scan_box=389,1812,842,1985 size=700x267
2026-12-03 17:08:36 UTC  CROP  P24 P24_c01.jpg scan_box=454,2257,664,2341 size=700x280
2026-12-03 17:08:36 UTC  CROP  P25 P25_c01.jpg scan_box=1350,2207,1664,2287 size=700x178
2026-12-03 17:08:36 UTC  CROP  P27 P27_c01.jpg scan_box=1079,1795,1404,2020 size=700x485 on=G04
2026-12-03 17:08:36 UTC  CROP  P28 P28_c01.jpg scan_box=1380,1932,1667,2144 size=700x517 on=G04
2026-12-03 17:10:09 UTC  CROP  P24 P24_c02.jpg scan_box=756,2236,1133,2333 size=700x180
2026-12-03 17:11:20 UTC  READINGS  places=18 letters=18 seen_sha256=8301dda2b2e70da918cabba0afb5cba6b7e34e9f70c81937a53a5d73a786d98a
2026-12-03 17:12:48 UTC  CROP  P20 P20_c03.jpg scan_box=1427,1505,1659,1585 size=700x241 on=G04
2026-12-03 17:12:48 UTC  CROP  P05 P05_c01.jpg scan_box=1110,607,1398,684 size=700x187
2026-12-03 17:12:48 UTC  CROP  P23 P23_c01.jpg scan_box=1059,2122,1318,2235 size=700x305
2026-12-03 17:12:49 UTC  CROP  X01 X01_c01.jpg scan_box=1272,2250,1464,2335 size=700x310 on=G04
2026-12-03 17:17:18 UTC  APPLY  places=18 changed=13 page_sha256=24ca8a07185ce7d6456782fbda009d6bff8a4212b82d68bdb65c45085959da7f answers_sha256=ca64557c7fd1bdd6230239933004691189afa02f2fe383ac3bfe4b33b23d380d unknown_commands=0
2026-12-03 17:17:18 UTC  DONE  all conditions hold
2026-12-03 17:17:47 UTC  DONE  all conditions hold
```
