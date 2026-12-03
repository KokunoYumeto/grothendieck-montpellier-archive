# How the run worked: Q156x8_16_156-8_081

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x8_16_156-8_081

Page: cote 156-8, scan 81. Written by tools/done.py from out/progress.log, 2026-12-03 15:47:49 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 6 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 8 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 11 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| changed, without a close-up | 1 |
| kept, on a close-up | 7 |

Changed without a close-up: P07 (none (G02 x0.76)).

## The log

```
2026-12-03 15:20:18 UTC  PLACES  places=16 pictures=5 his=0 placed_by_map=14
2026-12-03 15:22:06 UTC  CROP  P01 P01_c01.jpg scan_box=515,186,711,298 size=700x400
2026-12-03 15:22:06 UTC  CROP  P01 P01_c02.jpg scan_box=935,289,1156,385 size=700x304
2026-12-03 15:22:07 UTC  CROP  P02 P02_c01.jpg scan_box=1099,400,1227,463 size=700x345
2026-12-03 15:22:08 UTC  CROP  P03 P03_c01.jpg scan_box=1483,432,1617,525 size=700x486
2026-12-03 15:22:08 UTC  CROP  P04 P04_c01.jpg scan_box=527,684,729,796 size=700x388
2026-12-03 15:22:09 UTC  CROP  P05 P05_c01.jpg scan_box=1294,850,1483,928 size=700x289
2026-12-03 15:22:09 UTC  CROP  P08 P08_c01.jpg scan_box=423,1333,591,1418 size=700x354
2026-12-03 15:22:10 UTC  CROP  P09 P09_c01.jpg scan_box=848,1300,1032,1402 size=700x388
2026-12-03 15:22:11 UTC  CROP  P10 P10_c01.jpg scan_box=933,1321,1259,1462 size=700x303
2026-12-03 15:22:12 UTC  CROP  P11 P11_c01.jpg scan_box=366,1541,829,1673 size=700x200
2026-12-03 15:22:12 UTC  CROP  P12 P12_c01.jpg scan_box=663,1640,994,1761 size=700x256
2026-12-03 15:22:13 UTC  CROP  P13 P13_c01.jpg scan_box=1496,1588,1624,1665 size=700x421
2026-12-03 15:22:13 UTC  CROP  P14 P14_c01.jpg scan_box=32,1855,150,1955 size=700x593 on=M01
2026-12-03 15:22:14 UTC  CROP  P15 P15_c01.jpg scan_box=1114,2012,1438,2104 size=700x199
2026-12-03 15:22:15 UTC  CROP  P16 P16_c01.jpg scan_box=120,1759,326,1932 size=700x588 on=M01
2026-12-03 15:22:16 UTC  CROP  P17 P17_c01.jpg scan_box=18,1102,425,1432 size=700x568
2026-12-03 15:22:16 UTC  CROP  P17 P17_c02.jpg scan_box=18,1436,415,1759 size=700x570
2026-12-03 15:23:09 UTC  CROP  P17 P17_c03.jpg scan_box=65,1250,397,1602 size=660x700
2026-12-03 15:23:56 UTC  READINGS  places=16 letters=31 seen_sha256=4c570fb3966b50d4e4bc22a0ef8e529315892e16d58e0cbff0d189ce18677cef
2026-12-03 15:25:53 UTC  CROP  X01 X01_c01.jpg scan_box=842,1325,1255,1464 size=700x236 on=G03
2026-12-03 15:27:55 UTC  APPLY  places=16 changed=10 page_sha256=d26b34f91c5c19ea65ebaa5a04dee5627242b0be2b8de507456d75b804572163 answers_sha256=1ce35e64be50c4e2b63238124bcc634e5871846b134f1447f2e34526bd092d69 unknown_commands=0
2026-12-03 15:27:56 UTC  DONE  all conditions hold
2026-12-03 15:45:18 UTC  APPLY  places=16 changed=10 page_sha256=1165e6c526ac0bc06469776c4902108291c7b54dee296c4664110a36eb07978d answers_sha256=56bebd5be573b69f29f9fc47a9faae9da4c6d38ebf40366f611b1689f27d07f5 unknown_commands=0
2026-12-03 15:45:18 UTC  DONE  all conditions hold
2026-12-03 15:47:49 UTC  DONE  all conditions hold
```
