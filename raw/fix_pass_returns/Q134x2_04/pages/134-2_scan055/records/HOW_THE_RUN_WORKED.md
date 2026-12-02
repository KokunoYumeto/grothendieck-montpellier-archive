# How the run worked: Q134x2_04_134-2_055

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x2_04_134-2_055

Page: cote 134-2, scan 55. Written by tools/done.py from out/progress.log, 2026-12-02 19:43:34 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 3 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 2 |

| decided by | places |
|---|---|
| PAGE | 2 |
| PLAIN | 1 |
| SKELETON | 4 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 11 |
| medium | 1 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:38:22 UTC  PLACES  places=12 pictures=7 his=3 placed_by_map=18
2026-12-02 19:39:29 UTC  CROP  P01 P01_c01.jpg scan_box=415,124,871,236 size=700x172 on=page.jpg
2026-12-02 19:39:29 UTC  CROP  P02 P02_c01.jpg scan_box=382,319,435,381 size=598x700
2026-12-02 19:39:30 UTC  CROP  P03 P03_c01.jpg scan_box=1156,326,1346,398 size=700x265
2026-12-02 19:39:30 UTC  CROP  P04 P04_c01.jpg scan_box=427,387,501,462 size=691x700
2026-12-02 19:39:31 UTC  CROP  P04 P04_c02.jpg scan_box=726,406,1044,468 size=700x136
2026-12-02 19:39:31 UTC  CROP  P09 P09_c01.jpg scan_box=1376,634,1445,701 size=700x680
2026-12-02 19:39:31 UTC  CROP  P13 P13_c01.jpg scan_box=538,965,640,1058 size=700x638
2026-12-02 19:39:32 UTC  CROP  P13 P13_c02.jpg scan_box=1207,984,1296,1069 size=700x669
2026-12-02 19:39:32 UTC  CROP  P14 P14_c01.jpg scan_box=152,1141,560,1239 size=700x168
2026-12-02 19:39:33 UTC  CROP  P15 P15_c01.jpg scan_box=1122,1525,1341,1581 size=700x179
2026-12-02 19:39:33 UTC  CROP  P16 P16_c01.jpg scan_box=220,1576,600,1637 size=700x112
2026-12-02 19:39:33 UTC  CROP  P17 P17_c01.jpg scan_box=1341,1866,1384,1917 size=590x700
2026-12-02 19:39:34 UTC  CROP  P18 P18_c01.jpg scan_box=619,2036,788,2101 size=700x269
2026-12-02 19:39:34 UTC  CROP  P19 P19_c01.jpg scan_box=27,1036,252,1236 size=700x622
2026-12-02 19:39:35 UTC  CROP  P20 P20_c01.jpg scan_box=135,1188,380,1408 size=700x629
2026-12-02 19:40:27 UTC  CROP  P13 P13_c03.jpg scan_box=1088,1150,1315,1240 size=700x278
2026-12-02 19:40:33 UTC  READINGS  places=12 letters=23 seen_sha256=383d251547de2922c5fb15e8699942a3bf2eec398d2a8e78f49db93a4d119597
2026-12-02 19:43:14 UTC  APPLY  places=12 changed=4 page_sha256=a17ad826d5594f5d78f626c495d0fb9f20a09fa3cd43d3ff1b802cdeb6434c4c answers_sha256=78c9d75251bb95905d9dda51081ec3ab1fe3caf804b8b88744d17f1cd45050ed unknown_commands=0
2026-12-02 19:43:14 UTC  DONE-NOT-YET  1 missing
2026-12-02 19:43:20 UTC  CROP  X01 X01_c01.jpg scan_box=345,1217,463,1321 size=700x617 on=G04
2026-12-02 19:43:34 UTC  APPLY  places=12 changed=4 page_sha256=a17ad826d5594f5d78f626c495d0fb9f20a09fa3cd43d3ff1b802cdeb6434c4c answers_sha256=78c9d75251bb95905d9dda51081ec3ab1fe3caf804b8b88744d17f1cd45050ed unknown_commands=0
2026-12-02 19:43:34 UTC  DONE  all conditions hold
```
