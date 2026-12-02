# How the run worked: Q23_02_23_027

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q23_02_23_027

Page: cote 23, scan 27. Written by tools/done.py from out/progress.log, 2026-12-02 13:08:48 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 2 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 10 |
| low | 3 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| changed, without a close-up | 1 |
| kept, on a close-up | 10 |
| kept, without a close-up | 3 |

Changed without a close-up: P17 (none (G03 x1.00)).

## The log

```
2026-12-02 12:48:34 UTC  PLACES  places=15 pictures=4 his=0 placed_by_map=19
2026-12-02 12:50:36 UTC  CROP  P01 P01_c01.jpg scan_box=593,153,771,232 size=700x311
2026-12-02 12:50:36 UTC  CROP  P02 P02_c01.jpg scan_box=1201,172,1352,264 size=700x426
2026-12-02 12:50:36 UTC  CROP  P03 P03_c01.jpg scan_box=1379,174,1606,265 size=700x281
2026-12-02 12:50:37 UTC  CROP  P05 P05_c01.jpg scan_box=1407,274,1634,361 size=700x268
2026-12-02 12:50:37 UTC  CROP  P06 P06_c01.jpg scan_box=809,315,1006,418 size=700x366
2026-12-02 12:50:38 UTC  CROP  P07 P07_c01.jpg scan_box=459,479,634,552 size=700x292
2026-12-02 12:50:38 UTC  CROP  P08 P08_c01.jpg scan_box=599,550,743,658 size=700x525
2026-12-02 12:50:39 UTC  CROP  P08 P08_c02.jpg scan_box=833,563,956,676 size=700x643
2026-12-02 12:50:39 UTC  CROP  P12 P12_c01.jpg scan_box=959,927,1086,1011 size=700x463
2026-12-02 12:50:39 UTC  CROP  P15 P15_c01.jpg scan_box=941,1157,1071,1248 size=700x490
2026-12-02 12:50:40 UTC  CROP  P15 P15_c02.jpg scan_box=1210,1167,1466,1296 size=700x353
2026-12-02 12:50:40 UTC  CROP  P16 P16_c01.jpg scan_box=604,1418,823,1524 size=700x339
2026-12-02 12:50:41 UTC  CROP  P16 P16_c02.jpg scan_box=930,1389,1183,1524 size=700x374
2026-12-02 12:50:41 UTC  CROP  P18 P18_c01.jpg scan_box=755,1644,824,1718 size=653x700
2026-12-02 12:50:41 UTC  CROP  P19 P19_c01.jpg scan_box=877,1580,1175,1653 size=700x171
2026-12-02 12:50:42 UTC  CROP  P19 P19_c02.jpg scan_box=848,1646,1362,1746 size=700x136
2026-12-02 12:50:42 UTC  CROP  P19 P19_c03.jpg scan_box=887,1733,1266,1823 size=700x166
2026-12-02 12:50:43 UTC  CROP  P20 P20_c01.jpg scan_box=26,19,324,168 size=700x350 on=page.jpg
2026-12-02 12:53:38 UTC  READINGS  places=15 letters=30 seen_sha256=540104edfaac98061e4acfef8a931e34c947f133387ef168c54fa89567390823
2026-12-02 12:54:13 UTC  CROP  X01 X01_c01.jpg scan_box=1021,251,1206,324 size=700x276 on=G01
2026-12-02 12:58:39 UTC  CROP  X02 X02_c01.jpg scan_box=1113,682,1623,794 size=700x154 on=G01
2026-12-02 12:58:40 UTC  CROP  X03 X03_c01.jpg scan_box=327,918,778,1025 size=700x166 on=G02
2026-12-02 13:01:54 UTC  APPLY-STOPPED  out/extra.tsv, row 2: that stretch lies inside a place of out/places.tsv; decide it in its row there.
2026-12-02 13:07:23 UTC  APPLY  places=15 changed=6 page_sha256=9f1d6f1ecea74722ff28d4be258938178f3d70d492c2079b050107d58bd3acb6 answers_sha256=e1fe14cfbee0290f2a369068fca74cd63b6457533f45dd8a2886ed7e2d20fe81 unknown_commands=0
2026-12-02 13:07:23 UTC  DONE  all conditions hold
2026-12-02 13:08:48 UTC  DONE  all conditions hold
```
