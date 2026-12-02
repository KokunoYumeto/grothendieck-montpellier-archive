# How the run worked: Q149s_04_149_065

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q149s_04_149_065

Page: cote 149, scan 65. Written by tools/done.py from out/progress.log, 2026-12-02 15:59:58 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 9 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 9 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| kept, on a close-up | 8 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:57:04 UTC  PLACES  places=9 pictures=4 his=0 placed_by_map=8
2026-12-02 15:58:06 UTC  CROP  P01 P01_c01.jpg scan_box=463,43,600,158 size=700x588
2026-12-02 15:58:06 UTC  CROP  P02 P02_c01.jpg scan_box=693,46,809,152 size=700x640
2026-12-02 15:58:06 UTC  CROP  P03 P03_c01.jpg scan_box=822,377,1037,478 size=700x329
2026-12-02 15:58:06 UTC  CROP  P04 P04_c01.jpg scan_box=806,492,912,585 size=700x614
2026-12-02 15:58:06 UTC  CROP  P05 P05_c01.jpg scan_box=1053,751,1361,880 size=700x293
2026-12-02 15:58:06 UTC  CROP  P06 P06_c01.jpg scan_box=861,914,1165,1009 size=700x219
2026-12-02 15:58:06 UTC  CROP  P07 P07_c01.jpg scan_box=910,1126,1212,1234 size=700x250
2026-12-02 15:58:07 UTC  CROP  P08 P08_c01.jpg scan_box=1199,1210,1544,1334 size=700x252
2026-12-02 15:58:07 UTC  CROP  X01 X01_c01.jpg scan_box=299,1546,982,1949 size=700x413 on=page.jpg
2026-12-02 15:58:07 UTC  CROP  X01 X01_c02.jpg scan_box=957,1534,1648,1949 size=700x420 on=page.jpg
2026-12-02 15:59:03 UTC  READINGS  places=9 letters=18 seen_sha256=7d0664a33e19bacc872fd61148888ad83d1b692c1ec9f286515145c483f00ac9
2026-12-02 15:59:58 UTC  APPLY  places=9 changed=0 page_sha256=3859475888f4e2b6cd0f93f252ba68b983e63f8d21a01f66b4c32895cea6202b answers_sha256=ff1e7976a4e9ae24195e69a625ebd785ef73a5e2f6fb683dc97615d671e60940 unknown_commands=0
2026-12-02 15:59:58 UTC  DONE  all conditions hold
```
