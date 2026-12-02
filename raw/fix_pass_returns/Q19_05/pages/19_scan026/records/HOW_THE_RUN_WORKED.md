# How the run worked: Q19_05_19_026

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q19_05_19_026

Page: cote 19, scan 26. Written by tools/done.py from out/progress.log, 2026-12-02 12:32:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 30 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 34 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

30 places listed.

| by choice | places |
|---|---|
| a letter | 16 |
| mine | 8 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 4 |
| STROKE | 15 |

| confidence | places |
|---|---|
| high | 23 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 18 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:10:29 UTC  PLACES  places=30 pictures=6 his=0 placed_by_map=32
2026-12-02 12:11:33 UTC  CROP  P01 P01_c01.jpg scan_box=1142,101,1211,162 size=700x619
2026-12-02 12:11:34 UTC  CROP  P02 P02_c01.jpg scan_box=1243,102,1342,170 size=700x481
2026-12-02 12:11:34 UTC  CROP  P03 P03_c01.jpg scan_box=278,187,540,265 size=700x208
2026-12-02 12:11:34 UTC  CROP  P04 P04_c01.jpg scan_box=857,182,998,248 size=700x328
2026-12-02 12:11:34 UTC  CROP  P06 P06_c01.jpg scan_box=306,369,646,439 size=700x144
2026-12-02 12:11:35 UTC  CROP  P07 P07_c01.jpg scan_box=714,371,817,443 size=700x489
2026-12-02 12:11:35 UTC  CROP  P08 P08_c01.jpg scan_box=1011,383,1154,436 size=700x259
2026-12-02 12:11:35 UTC  CROP  P09 P09_c01.jpg scan_box=1233,367,1384,448 size=700x375
2026-12-02 12:11:35 UTC  CROP  P10 P10_c01.jpg scan_box=887,453,1032,526 size=700x352
2026-12-02 12:11:36 UTC  CROP  P11 P11_c01.jpg scan_box=1360,451,1601,548 size=700x282
2026-12-02 12:11:36 UTC  CROP  P12 P12_c01.jpg scan_box=277,632,386,701 size=700x443
2026-12-02 12:11:36 UTC  CROP  P13 P13_c01.jpg scan_box=758,509,937,595 size=700x336
2026-12-02 12:11:36 UTC  CROP  P14 P14_c01.jpg scan_box=924,535,1092,610 size=700x312
2026-12-02 12:11:37 UTC  CROP  P14 P14_c02.jpg scan_box=1204,539,1334,611 size=700x388
2026-12-02 12:11:37 UTC  CROP  P15 P15_c01.jpg scan_box=1202,633,1324,679 size=700x264
2026-12-02 12:11:37 UTC  CROP  P16 P16_c01.jpg scan_box=780,707,1022,791 size=700x243
2026-12-02 12:11:37 UTC  CROP  P17 P17_c01.jpg scan_box=257,783,604,883 size=700x202
2026-12-02 12:11:37 UTC  CROP  P18 P18_c01.jpg scan_box=688,806,843,879 size=700x330
2026-12-02 12:11:38 UTC  CROP  P19 P19_c01.jpg scan_box=291,909,402,1000 size=700x574 on=G04
2026-12-02 12:11:38 UTC  CROP  P20 P20_c01.jpg scan_box=432,946,753,1003 size=700x124 on=G04
2026-12-02 12:11:38 UTC  CROP  P21 P21_c01.jpg scan_box=644,1061,1110,1136 size=700x113
2026-12-02 12:11:38 UTC  CROP  P22 P22_c01.jpg scan_box=1075,1160,1516,1232 size=700x114
2026-12-02 12:11:39 UTC  CROP  P23 P23_c01.jpg scan_box=924,1261,1166,1340 size=700x229
2026-12-02 12:11:39 UTC  CROP  P25 P25_c01.jpg scan_box=900,1433,1050,1508 size=700x350
2026-12-02 12:11:39 UTC  CROP  P26 P26_c01.jpg scan_box=737,1552,1104,1649 size=700x185
2026-12-02 12:11:39 UTC  CROP  P26 P26_c02.jpg scan_box=1434,1566,1660,1655 size=700x276
2026-12-02 12:11:40 UTC  CROP  P27 P27_c01.jpg scan_box=351,1657,503,1722 size=700x299
2026-12-02 12:11:40 UTC  CROP  P28 P28_c01.jpg scan_box=1110,1728,1275,1796 size=700x288
2026-12-02 12:11:40 UTC  CROP  P29 P29_c01.jpg scan_box=381,1807,702,1902 size=700x207
2026-12-02 12:11:40 UTC  CROP  P30 P30_c01.jpg scan_box=1308,1811,1497,1886 size=700x278
2026-12-02 12:11:40 UTC  CROP  P31 P31_c01.jpg scan_box=444,1986,572,2059 size=700x399
2026-12-02 12:11:41 UTC  CROP  P32 P32_c01.jpg scan_box=1164,1995,1321,2061 size=700x294
2026-12-02 12:12:53 UTC  CROP  P12 P12_c02.jpg scan_box=315,673,400,788 size=517x700 on=G02
2026-12-02 12:12:53 UTC  CROP  P26 P26_c03.jpg scan_box=1167,1581,1270,1642 size=700x415
2026-12-02 12:13:38 UTC  READINGS  places=30 letters=59 seen_sha256=c152af4dd7114dbef976cb26e18976b2a6e378001e02d8365c4c7b75d61a5917
2026-12-02 12:15:54 UTC  CROP  P12 P12_c03.jpg scan_box=386,670,447,739 size=619x700 on=G02
2026-12-02 12:17:53 UTC  APPLY  places=30 changed=12 page_sha256=92d79269bc5766ade04487583bcd1d7d6d69856f110cdec59bbaf710b1a0b397 answers_sha256=c4c7a3c5892390249ed55e601954a69ba94a3ad3d7480774fae2084e8c863750 unknown_commands=0
2026-12-02 12:17:54 UTC  DONE  all conditions hold
2026-12-02 12:32:40 UTC  DONE  all conditions hold
```
