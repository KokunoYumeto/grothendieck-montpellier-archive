# How the run worked: Q76_02_76_013

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q76_02_76_013

Page: cote 76, scan 13. Written by tools/done.py from out/progress.log, 2026-12-02 12:02:34 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 4 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 4 |
| PLAIN | 1 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 13 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 13 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:52:51 UTC  PLACES  places=20 pictures=4 his=0 placed_by_map=22
2026-12-02 11:54:16 UTC  CROP  P02 P02_c01.jpg scan_box=151,125,332,261 size=700x526
2026-12-02 11:54:16 UTC  CROP  P03 P03_c01.jpg scan_box=145,252,414,459 size=700x539
2026-12-02 11:54:16 UTC  CROP  P04 P04_c01.jpg scan_box=447,125,827,531 size=655x700
2026-12-02 11:54:17 UTC  CROP  P05 P05_c01.jpg scan_box=929,95,1602,220 size=700x130 on=page.jpg
2026-12-02 11:54:17 UTC  CROP  P06 P06_c01.jpg scan_box=1022,259,1315,415 size=700x373
2026-12-02 11:54:17 UTC  CROP  P07 P07_c01.jpg scan_box=351,649,444,748 size=658x700
2026-12-02 11:54:17 UTC  CROP  P08 P08_c01.jpg scan_box=130,793,499,1180 size=667x700
2026-12-02 11:54:17 UTC  CROP  P09 P09_c01.jpg scan_box=114,1309,337,1455 size=700x458
2026-12-02 11:54:18 UTC  CROP  P10 P10_c01.jpg scan_box=115,1402,247,1502 size=700x530
2026-12-02 11:54:18 UTC  CROP  P11 P11_c01.jpg scan_box=1036,1210,1495,1390 size=700x275
2026-12-02 11:54:18 UTC  CROP  P13 P13_c01.jpg scan_box=1270,1358,1476,1448 size=700x306 on=G03
2026-12-02 11:54:18 UTC  CROP  P14 P14_c01.jpg scan_box=833,1364,1088,1481 size=700x321
2026-12-02 11:54:18 UTC  CROP  P15 P15_c01.jpg scan_box=621,1456,929,1534 size=700x177 on=G03
2026-12-02 11:54:19 UTC  CROP  P16 P16_c01.jpg scan_box=592,1517,872,1609 size=700x230
2026-12-02 11:54:19 UTC  CROP  P16 P16_c02.jpg scan_box=280,1624,847,1747 size=700x152
2026-12-02 11:54:19 UTC  CROP  P16 P16_c03.jpg scan_box=842,1616,1371,1752 size=700x180
2026-12-02 11:54:19 UTC  CROP  P17 P17_c01.jpg scan_box=465,1774,584,1850 size=700x447
2026-12-02 11:54:19 UTC  CROP  P18 P18_c01.jpg scan_box=677,1772,870,1850 size=700x283
2026-12-02 11:54:20 UTC  CROP  P19 P19_c01.jpg scan_box=1121,1769,1297,1850 size=700x322
2026-12-02 11:54:20 UTC  CROP  P20 P20_c01.jpg scan_box=448,1850,609,1929 size=700x343
2026-12-02 11:54:20 UTC  CROP  P21 P21_c01.jpg scan_box=723,1843,911,1924 size=700x302
2026-12-02 11:54:20 UTC  CROP  P22 P22_c01.jpg scan_box=540,1904,632,1995 size=700x692
2026-12-02 11:56:22 UTC  READINGS  places=20 letters=40 seen_sha256=2d0784aea2c8377ea2382747c5bf1f005904ca2b3f14bc95ed4cd91bfc11f8b6
2026-12-02 11:58:20 UTC  CROP  P08 P08_c02.jpg scan_box=343,1056,494,1177 size=700x561
2026-12-02 11:58:20 UTC  CROP  P16 P16_c04.jpg scan_box=369,1633,471,1737 size=687x700
2026-12-02 11:58:21 UTC  CROP  P16 P16_c05.jpg scan_box=731,1611,950,1759 size=700x473
2026-12-02 11:58:21 UTC  CROP  P21 P21_c02.jpg scan_box=604,1849,930,1934 size=700x183
2026-12-02 12:01:05 UTC  APPLY  places=20 changed=7 page_sha256=8c00b4cfd62bed6ef4f1ce8efbe14f0c766471d9899a949aad1ee46ef91335b3 answers_sha256=104a2beec827c7a32b334d8e0d18737af819818b6b9bb8ef1ebd8ae2981380a8 unknown_commands=0
2026-12-02 12:01:05 UTC  DONE  all conditions hold
2026-12-02 12:02:34 UTC  DONE  all conditions hold
```
