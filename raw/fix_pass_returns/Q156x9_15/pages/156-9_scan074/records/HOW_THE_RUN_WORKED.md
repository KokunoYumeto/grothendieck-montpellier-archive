# How the run worked: Q156x9_15_156-9_074

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x9_15_156-9_074

Page: cote 156-9, scan 74. Written by tools/done.py from out/progress.log, 2026-12-03 12:09:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 6 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 9 |
| low | 1 |
| medium | 7 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:01:44 UTC  PLACES  places=17 pictures=4 his=0 placed_by_map=22
2026-12-03 12:03:05 UTC  CROP  P01 P01_c01.jpg scan_box=601,157,860,264 size=700x289
2026-12-03 12:03:06 UTC  CROP  P02 P02_c01.jpg scan_box=942,275,1133,504 size=584x700
2026-12-03 12:03:06 UTC  CROP  P02 P02_c02.jpg scan_box=1199,279,1647,401 size=700x191
2026-12-03 12:03:06 UTC  CROP  P03 P03_c01.jpg scan_box=795,471,884,609 size=451x700
2026-12-03 12:03:06 UTC  CROP  P04 P04_c01.jpg scan_box=916,491,1177,574 size=700x223
2026-12-03 12:03:06 UTC  CROP  P05 P05_c01.jpg scan_box=672,623,934,708 size=700x227
2026-12-03 12:03:06 UTC  CROP  P07 P07_c01.jpg scan_box=1176,602,1407,680 size=700x236
2026-12-03 12:03:06 UTC  CROP  P08 P08_c01.jpg scan_box=594,809,933,926 size=700x242
2026-12-03 12:03:07 UTC  CROP  P08 P08_c02.jpg scan_box=1012,797,1274,902 size=700x281
2026-12-03 12:03:07 UTC  CROP  P09 P09_c01.jpg scan_box=728,987,1030,1088 size=700x234
2026-12-03 12:03:07 UTC  CROP  P11 P11_c01.jpg scan_box=1145,1287,1464,1375 size=700x193
2026-12-03 12:03:07 UTC  CROP  P12 P12_c01.jpg scan_box=262,1584,450,1655 size=700x264
2026-12-03 12:03:07 UTC  CROP  P15 P15_c01.jpg scan_box=259,1701,383,1782 size=700x457
2026-12-03 12:03:07 UTC  CROP  P16 P16_c01.jpg scan_box=493,1590,1317,1714 size=700x105
2026-12-03 12:03:07 UTC  CROP  P17 P17_c01.jpg scan_box=1022,1630,1122,1707 size=700x539
2026-12-03 12:03:07 UTC  CROP  P18 P18_c01.jpg scan_box=271,1799,502,1895 size=700x291
2026-12-03 12:03:08 UTC  CROP  P20 P20_c01.jpg scan_box=1062,1864,1242,1940 size=700x296
2026-12-03 12:03:08 UTC  CROP  P21 P21_c01.jpg scan_box=437,2050,760,2169 size=700x258 on=G04
2026-12-03 12:03:08 UTC  CROP  P21 P21_c02.jpg scan_box=1061,2028,1273,2130 size=700x337 on=G04
2026-12-03 12:03:08 UTC  CROP  P22 P22_c01.jpg scan_box=601,2200,957,2341 size=700x277
2026-12-03 12:05:03 UTC  CROP  P16 P16_c02.jpg scan_box=492,1627,896,1746 size=700x206
2026-12-03 12:05:04 UTC  CROP  P16 P16_c03.jpg scan_box=880,1580,1310,1693 size=700x184
2026-12-03 12:05:04 UTC  CROP  P21 P21_c03.jpg scan_box=1485,2018,1667,2128 size=700x423 on=G04
2026-12-03 12:05:04 UTC  CROP  P01 P01_c02.jpg scan_box=859,159,1158,240 size=700x190
2026-12-03 12:05:45 UTC  READINGS  places=17 letters=32 seen_sha256=74e87b60134d79ccba418d948a86713100a90f8a9a8a192112da31bd0f7cf2b1
2026-12-03 12:09:13 UTC  APPLY  places=17 changed=15 page_sha256=fb88844bb650f2279f3564d07b49a9c1ba2f2e598b2994a5a63f93b4afa423ee answers_sha256=4780795b42eb8feaed54aa4cbc2a642eb93051f4b582a4149f57932c325e3b52 unknown_commands=0
2026-12-03 12:09:13 UTC  DONE  all conditions hold
```
