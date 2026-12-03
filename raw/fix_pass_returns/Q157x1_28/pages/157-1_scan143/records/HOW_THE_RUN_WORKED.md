# How the run worked: Q157x1_28_157-1_143

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_28_157-1_143

Page: cote 157-1, scan 143. Written by tools/done.py from out/progress.log, 2026-12-03 15:35:15 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SKELETON | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 5 |
| low | 4 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:28:00 UTC  PLACES  places=12 pictures=7 his=0 placed_by_map=30
2026-12-03 15:29:11 UTC  CROP  P02 P02_c01.jpg scan_box=324,320,642,393 size=700x161
2026-12-03 15:29:12 UTC  CROP  P03 P03_c01.jpg scan_box=1021,340,1620,436 size=700x112
2026-12-03 15:29:12 UTC  CROP  P04 P04_c01.jpg scan_box=346,391,608,454 size=700x168
2026-12-03 15:29:12 UTC  CROP  P06 P06_c01.jpg scan_box=230,563,350,650 size=700x508 on=G02
2026-12-03 15:29:12 UTC  CROP  P07 P07_c01.jpg scan_box=349,589,469,651 size=700x362 on=G02
2026-12-03 15:29:13 UTC  CROP  P08 P08_c01.jpg scan_box=193,675,831,800 size=700x137
2026-12-03 15:29:13 UTC  CROP  P09 P09_c01.jpg scan_box=1046,737,1124,805 size=700x610
2026-12-03 15:29:13 UTC  CROP  P12 P12_c01.jpg scan_box=367,830,713,909 size=700x160 on=G03
2026-12-03 15:29:14 UTC  CROP  P16 P16_c01.jpg scan_box=276,1396,391,1520 size=649x700
2026-12-03 15:29:14 UTC  CROP  P24 P24_c01.jpg scan_box=641,1959,987,2041 size=700x166 on=G06
2026-12-03 15:29:14 UTC  CROP  P31 P31_c01.jpg scan_box=7,491,352,1150 size=366x700 on=page.jpg
2026-12-03 15:29:15 UTC  CROP  P32 P32_c01.jpg scan_box=3,1221,384,1885 size=402x700 on=page.jpg
2026-12-03 15:29:15 UTC  CROP  X01 X01_c01.jpg scan_box=454,2271,590,2336 size=700x335 on=G06
2026-12-03 15:29:50 UTC  CROP  X02 X02_c01.jpg scan_box=1058,521,1150,570 size=700x373 on=G01
2026-12-03 15:31:07 UTC  READINGS  places=12 letters=12 seen_sha256=40b4f4ce52bdbcc9ac02f27c02e40a11f7a33f73d59919fc87a7c4f643bc826c
2026-12-03 15:32:43 UTC  CROP  P16 P16_c02.jpg scan_box=187,1388,401,1558 size=700x556 on=G04
2026-12-03 15:32:44 UTC  CROP  X03 X03_c01.jpg scan_box=87,816,362,926 size=700x280 on=G02
2026-12-03 15:34:18 UTC  CROP  P19 P19_c01.jpg scan_box=1360,1388,1680,1480 size=700x201 on=G04
2026-12-03 15:35:15 UTC  APPLY  places=12 changed=11 page_sha256=0dfd035e0ac8b355efdcdfaff47a88fdb6a5e260549d499fa23a54337432b956 answers_sha256=72679fada601f6290f92c4f2ebf2f3cee4629e22ff01724a6720566f6bf0c084 unknown_commands=0
2026-12-03 15:35:15 UTC  DONE  all conditions hold
```
