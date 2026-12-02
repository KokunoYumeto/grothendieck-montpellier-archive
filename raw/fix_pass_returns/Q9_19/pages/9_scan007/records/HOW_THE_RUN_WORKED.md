# How the run worked: Q9_19_9_007

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q9_19_9_007

Page: cote 9, scan 7. Written by tools/done.py from out/progress.log, 2026-12-02 12:59:09 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| SKELETON | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 10 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:28:32 UTC  PLACES  places=12 pictures=6 his=0 placed_by_map=19
2026-12-02 12:29:41 UTC  CROP  P01 P01_c01.jpg scan_box=472,151,712,242 size=700x265
2026-12-02 12:29:42 UTC  CROP  P03 P03_c01.jpg scan_box=297,386,673,478 size=700x171
2026-12-02 12:29:42 UTC  CROP  P04 P04_c01.jpg scan_box=739,396,997,465 size=700x187
2026-12-02 12:29:43 UTC  CROP  P05 P05_c01.jpg scan_box=128,467,647,550 size=700x112
2026-12-02 12:29:44 UTC  CROP  P06 P06_c01.jpg scan_box=479,581,671,650 size=700x252
2026-12-02 12:29:45 UTC  CROP  P07 P07_c01.jpg scan_box=301,656,647,725 size=700x140
2026-12-02 12:29:45 UTC  CROP  P08 P08_c01.jpg scan_box=644,649,974,711 size=700x132
2026-12-02 12:29:45 UTC  CROP  P13 P13_c01.jpg scan_box=353,1258,748,1357 size=700x175
2026-12-02 12:29:46 UTC  CROP  P14 P14_c01.jpg scan_box=379,1366,602,1430 size=700x201
2026-12-02 12:29:46 UTC  CROP  P16 P16_c01.jpg scan_box=79,1461,303,1529 size=700x212
2026-12-02 12:29:46 UTC  CROP  P16 P16_c02.jpg scan_box=239,1459,558,1528 size=700x151
2026-12-02 12:29:46 UTC  CROP  P17 P17_c01.jpg scan_box=130,1504,556,1604 size=700x164
2026-12-02 12:29:47 UTC  CROP  P17 P17_c02.jpg scan_box=756,1497,1157,1622 size=700x218
2026-12-02 12:29:47 UTC  CROP  P19 P19_c01.jpg scan_box=201,1752,443,1807 size=700x159
2026-12-02 12:29:47 UTC  CROP  X01 X01_c01.jpg scan_box=203,1675,624,1791 size=700x193 on=G06
2026-12-02 12:30:54 UTC  READINGS  places=12 letters=23 seen_sha256=3550ac96abc68d237ac4d44d1c3f8e5be534720891dc4840d98d48ca2461caad
2026-12-02 12:32:29 UTC  CROP  P16 P16_c03.jpg scan_box=964,1413,1162,1478 size=700x230
2026-12-02 12:32:30 UTC  CROP  P17 P17_c03.jpg scan_box=124,1505,208,1553 size=700x400
2026-12-02 12:34:56 UTC  APPLY  places=12 changed=6 page_sha256=55d68951d9c221dca473e2794dcf883d9a338f6ba52d6a52a8ef4d57e4896cb4 answers_sha256=f099a49302c2dfdf7837572aa3e281c1bf63eb8eb9c80b7efc82a68a46573b98 unknown_commands=0
2026-12-02 12:34:57 UTC  DONE  all conditions hold
2026-12-02 12:59:09 UTC  DONE  all conditions hold
```
