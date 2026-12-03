# How the run worked: Q46_10_46_012

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q46_10_46_012

Page: cote 46, scan 12. Written by tools/done.py from out/progress.log, 2026-12-03 15:11:23 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SKELETON | 1 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 12 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:03:16 UTC  PLACES  places=15 pictures=4 his=0 placed_by_map=11
2026-12-03 15:05:00 UTC  CROP  P01 P01_c01.jpg scan_box=212,74,518,170 size=700x220
2026-12-03 15:05:00 UTC  CROP  P02 P02_c01.jpg scan_box=646,180,804,275 size=700x421
2026-12-03 15:05:00 UTC  CROP  P03 P03_c01.jpg scan_box=789,144,1159,245 size=700x191
2026-12-03 15:05:00 UTC  CROP  P04 P04_c01.jpg scan_box=1194,201,1348,283 size=700x373
2026-12-03 15:05:00 UTC  CROP  P05 P05_c01.jpg scan_box=1250,743,1408,841 size=700x434
2026-12-03 15:05:01 UTC  CROP  P06 P06_c01.jpg scan_box=656,1056,924,1194 size=700x360 on=page.jpg
2026-12-03 15:05:01 UTC  CROP  P06 P06_c02.jpg scan_box=629,1171,944,1334 size=700x362
2026-12-03 15:05:01 UTC  CROP  P08 P08_c01.jpg scan_box=640,1455,791,1553 size=700x454
2026-12-03 15:05:01 UTC  CROP  P08 P08_c02.jpg scan_box=913,1449,1259,1534 size=700x172
2026-12-03 15:05:01 UTC  CROP  P09 P09_c01.jpg scan_box=606,1578,769,1685 size=700x460
2026-12-03 15:05:01 UTC  CROP  P10 P10_c01.jpg scan_box=603,1697,1280,1819 size=700x126 on=page.jpg
2026-12-03 15:05:02 UTC  CROP  P11 P11_c01.jpg scan_box=305,2009,470,2132 size=700x522 on=page.jpg
2026-12-03 15:05:02 UTC  CROP  P12 P12_c01.jpg scan_box=34,484,206,702 size=552x700
2026-12-03 15:05:02 UTC  CROP  P13 P13_c01.jpg scan_box=1145,1044,1463,1197 size=700x337
2026-12-03 15:05:02 UTC  CROP  P14 P14_c01.jpg scan_box=65,1146,414,1399 size=700x507 on=G03
2026-12-03 15:05:02 UTC  CROP  P15 P15_c01.jpg scan_box=68,1400,531,1521 size=700x183 on=G03
2026-12-03 15:05:03 UTC  CROP  P16 P16_c01.jpg scan_box=38,1490,206,1587 size=700x404 on=G03
2026-12-03 15:05:03 UTC  CROP  P17 P17_c01.jpg scan_box=3,1540,504,1872 size=700x464
2026-12-03 15:06:28 UTC  CROP  P05 P05_c02.jpg scan_box=1374,734,1461,842 size=564x700
2026-12-03 15:06:28 UTC  CROP  P07 P07_c01.jpg scan_box=1299,1336,1457,1417 size=700x359
2026-12-03 15:06:28 UTC  CROP  P10 P10_c02.jpg scan_box=603,1697,707,1815 size=617x700 on=page.jpg
2026-12-03 15:07:11 UTC  READINGS  places=15 letters=29 seen_sha256=f16bea4b21ff6fef6aa4cd53aab3f1fe7e759b0a9e227c88aacc3c66b4f6bdb3
2026-12-03 15:09:44 UTC  CROP  P16 P16_c02.jpg scan_box=11,1647,237,1830 size=700x567 on=page.jpg
2026-12-03 15:11:23 UTC  APPLY  places=15 changed=7 page_sha256=7af6594b5adf84ba6956ba00658c4130a0d482bdb84c0952b17c4a7cbe063058 answers_sha256=2c08908801d94393f56cec6506a8c4b2d1f4916acb81dfc38e3adb65b2c3b93f unknown_commands=0
2026-12-03 15:11:23 UTC  DONE  all conditions hold
```
