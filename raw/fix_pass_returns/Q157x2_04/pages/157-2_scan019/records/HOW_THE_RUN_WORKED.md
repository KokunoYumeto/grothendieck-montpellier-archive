# How the run worked: Q157x2_04_157-2_019

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_04_157-2_019

Page: cote 157-2, scan 19. Written by tools/done.py from out/progress.log, 2026-12-03 16:01:19 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 4 |
| low | 5 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 18 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:35:09 UTC  PLACES  places=13 pictures=6 his=0 placed_by_map=21
2026-12-03 15:37:44 UTC  CROP  P01 P01_c01.jpg scan_box=950,71,1634,153 size=700x84
2026-12-03 15:37:45 UTC  CROP  P02 P02_c01.jpg scan_box=1201,220,1366,305 size=700x361
2026-12-03 15:37:45 UTC  CROP  P03 P03_c01.jpg scan_box=417,300,801,389 size=700x162
2026-12-03 15:37:45 UTC  CROP  P04 P04_c01.jpg scan_box=1198,352,1331,412 size=700x316
2026-12-03 15:37:45 UTC  CROP  P06 P06_c01.jpg scan_box=488,603,614,670 size=700x372
2026-12-03 15:37:46 UTC  CROP  P08 P08_c01.jpg scan_box=223,778,377,846 size=700x309
2026-12-03 15:37:46 UTC  CROP  P09 P09_c01.jpg scan_box=790,972,1518,1120 size=700x142
2026-12-03 15:37:46 UTC  CROP  P10 P10_c01.jpg scan_box=552,1220,1070,1320 size=700x135
2026-12-03 15:37:47 UTC  CROP  P11 P11_c01.jpg scan_box=1275,1259,1635,1386 size=700x247
2026-12-03 15:37:47 UTC  CROP  P14 P14_c01.jpg scan_box=1240,1389,1302,1448 size=700x666
2026-12-03 15:37:47 UTC  CROP  P21 P21_c01.jpg scan_box=675,2195,947,2336 size=700x363
2026-12-03 15:37:47 UTC  CROP  P21 P21_c02.jpg scan_box=1292,2168,1524,2315 size=700x444
2026-12-03 15:37:48 UTC  CROP  P22 P22_c01.jpg scan_box=243,187,858,734 size=700x623 on=page.jpg
2026-12-03 15:37:48 UTC  CROP  P22 P22_c02.jpg scan_box=11,462,527,1029 size=637x700 on=page.jpg
2026-12-03 15:37:48 UTC  CROP  P23 P23_c01.jpg scan_box=1188,1542,1666,1656 size=700x167 on=G04
2026-12-03 15:39:00 UTC  CROP  P01 P01_c02.jpg scan_box=1047,67,1153,127 size=700x396
2026-12-03 15:39:01 UTC  CROP  X01 X01_c01.jpg scan_box=959,462,1171,547 size=700x281 on=G02
2026-12-03 15:39:01 UTC  CROP  X02 X02_c01.jpg scan_box=619,577,868,661 size=700x236 on=G02
2026-12-03 15:39:02 UTC  CROP  X03 X03_c01.jpg scan_box=264,1425,545,1532 size=700x267 on=G04
2026-12-03 15:39:02 UTC  CROP  X04 X04_c01.jpg scan_box=1010,1379,1255,1464 size=700x243 on=G04
2026-12-03 15:39:03 UTC  CROP  X05 X05_c01.jpg scan_box=591,1577,1108,1698 size=700x164 on=G04
2026-12-03 15:39:03 UTC  CROP  X06 X06_c01.jpg scan_box=611,1690,896,1781 size=700x224 on=G04
2026-12-03 15:39:04 UTC  CROP  X07 X07_c01.jpg scan_box=1219,2013,1488,2083 size=700x182 on=G05
2026-12-03 15:39:45 UTC  READINGS  places=13 letters=13 seen_sha256=7af58bf1f1984f27b1ca4da481d733fc7765b3a9f3d8b961af97bb42c6c3e68d
2026-12-03 15:44:14 UTC  APPLY  places=13 changed=18 page_sha256=5cc9aaff12b906abb18696f1953e0d773e7dfd7d2f3a7c4e79e8e2f43ff45099 answers_sha256=51293e41300dd9861fb3d68e5496f34c6d9c56c75b41b3e39181e10eaad518a8 unknown_commands=0
2026-12-03 15:44:14 UTC  DONE  all conditions hold
2026-12-03 16:01:19 UTC  DONE  all conditions hold
```
