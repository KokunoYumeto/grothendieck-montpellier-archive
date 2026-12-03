# How the run worked: Q157x4_20_157-4_099

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_20_157-4_099

Page: cote 157-4, scan 99. Written by tools/done.py from out/progress.log, 2026-12-03 16:00:18 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 1 |
| SKELETON | 5 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 7 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| changed, without a close-up | 1 |

Changed without a close-up: P01 (none (G01 x0.75)).

## The log

```
2026-12-03 15:54:07 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=13
2026-12-03 15:55:22 UTC  CROP  P02 P02_c01.jpg scan_box=1278,25,1443,127 size=700x433
2026-12-03 15:55:22 UTC  CROP  P03 P03_c01.jpg scan_box=277,110,709,201 size=700x147
2026-12-03 15:55:23 UTC  CROP  P04 P04_c01.jpg scan_box=702,200,978,319 size=700x302
2026-12-03 15:55:24 UTC  CROP  P04 P04_c02.jpg scan_box=1112,112,1541,298 size=700x303
2026-12-03 15:55:25 UTC  CROP  P06 P06_c01.jpg scan_box=672,485,1075,611 size=700x219
2026-12-03 15:55:26 UTC  CROP  P08 P08_c01.jpg scan_box=904,755,1313,880 size=700x214
2026-12-03 15:55:26 UTC  CROP  P09 P09_c01.jpg scan_box=287,900,954,1040 size=700x147
2026-12-03 15:55:27 UTC  CROP  P10 P10_c01.jpg scan_box=1032,962,1341,1055 size=700x211 on=G02
2026-12-03 15:55:28 UTC  CROP  P13 P13_c01.jpg scan_box=556,1392,943,1646 size=700x459
2026-12-03 15:55:29 UTC  CROP  P14 P14_c01.jpg scan_box=33,1034,472,1571 size=572x700
2026-12-03 15:55:30 UTC  CROP  P15 P15_c01.jpg scan_box=3,1882,447,2295 size=700x651
2026-12-03 15:56:26 UTC  CROP  P15 P15_c02.jpg scan_box=253,2074,647,2333 size=700x460 on=G02
2026-12-03 15:56:50 UTC  READINGS  places=11 letters=11 seen_sha256=48885b678c93b357e5d8f9ec5c6342a1c38fc77c9b5a8db608569e65bb3b1b6a
2026-12-03 15:58:27 UTC  CROP  X02 X02_c01.jpg scan_box=599,434,857,529 size=700x258 on=G01
2026-12-03 15:58:28 UTC  CROP  X01 X01_c01.jpg scan_box=1385,818,1574,913 size=700x352 on=G01
2026-12-03 16:00:18 UTC  APPLY  places=11 changed=12 page_sha256=ced0a7c9197ac84a3c2bef10d072bbd64f34df5be0cd47f10cc875f49d13a71d answers_sha256=8018e43303be86a9c510b7fa280bc032aa9a6779540187cb31b4ac0786e3041c unknown_commands=0
2026-12-03 16:00:18 UTC  DONE  all conditions hold
```
