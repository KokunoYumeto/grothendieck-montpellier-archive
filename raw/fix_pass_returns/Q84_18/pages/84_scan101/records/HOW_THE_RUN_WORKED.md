# How the run worked: Q84_18_84_101

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q84_18_84_101

Page: cote 84, scan 101. Written by tools/done.py from out/progress.log, 2026-12-02 13:27:21 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 2 |
| open | 2 |

| decided by | places |
|---|---|
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 6 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:15:36 UTC  PLACES  places=8 pictures=5 his=0 placed_by_map=15
2026-12-02 13:17:36 UTC  CROP  P02 P02_c01.jpg scan_box=108,263,624,480 size=700x294 on=page.jpg
2026-12-02 13:17:36 UTC  CROP  P02 P02_c02.jpg scan_box=893,303,1070,397 size=700x372
2026-12-02 13:17:37 UTC  CROP  P03 P03_c01.jpg scan_box=337,468,614,628 size=700x404
2026-12-02 13:17:37 UTC  CROP  P04 P04_c01.jpg scan_box=299,673,559,805 size=700x355
2026-12-02 13:17:37 UTC  CROP  P10 P10_c01.jpg scan_box=555,993,1078,1125 size=700x177 on=G02
2026-12-02 13:17:37 UTC  CROP  P11 P11_c01.jpg scan_box=227,1134,913,1238 size=700x106
2026-12-02 13:17:37 UTC  CROP  P13 P13_c01.jpg scan_box=490,1494,962,1610 size=700x172
2026-12-02 13:17:37 UTC  CROP  P14 P14_c01.jpg scan_box=703,1680,775,1747 size=700x651
2026-12-02 13:17:38 UTC  CROP  P14 P14_c02.jpg scan_box=659,1696,1019,1832 size=700x264
2026-12-02 13:17:38 UTC  CROP  P15 P15_c01.jpg scan_box=314,2017,476,2125 size=700x467
2026-12-02 13:17:38 UTC  CROP  P15 P15_c02.jpg scan_box=539,2022,734,2146 size=700x445
2026-12-02 13:17:38 UTC  CROP  P15 P15_c03.jpg scan_box=666,1921,838,2039 size=700x480
2026-12-02 13:17:38 UTC  CROP  X01 X01_c01.jpg scan_box=1372,1608,1612,1702 size=700x274 on=G04
2026-12-02 13:18:52 UTC  CROP  P02 P02_c03.jpg scan_box=295,362,362,467 size=447x700
2026-12-02 13:18:52 UTC  CROP  P14 P14_c03.jpg scan_box=891,1693,982,1768 size=700x577
2026-12-02 13:19:48 UTC  READINGS  places=8 letters=16 seen_sha256=b947c8f5ea3a3152ac16ea09746894c9faf1b651e95683e8cc1aa76fd77d68b8
2026-12-02 13:21:56 UTC  CROP  X02 X02_c01.jpg scan_box=910,794,1106,884 size=700x321 on=G02
2026-12-02 13:23:36 UTC  APPLY  places=8 changed=5 page_sha256=f8b1957f578b460eb7735c826bcfce5d1d7796141c1508bb10030c6fb2cf8f20 answers_sha256=1bda8ae294a8126d24550ad0e45feab1d1aae0b8f49a4edbf913976d8067752a unknown_commands=0
2026-12-02 13:23:36 UTC  DONE  all conditions hold
2026-12-02 13:27:21 UTC  DONE  all conditions hold
```
