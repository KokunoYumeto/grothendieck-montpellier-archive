# How the run worked: Q23_01_23_022

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q23_01_23_022

Page: cote 23, scan 22. Written by tools/done.py from out/progress.log, 2026-12-02 13:00:21 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 8 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| changed, without a close-up | 1 |
| kept, on a close-up | 7 |

Changed without a close-up: P18 (none (G03 x1.00)).

## The log

```
2026-12-02 12:49:36 UTC  PLACES  places=14 pictures=5 his=0 placed_by_map=36
2026-12-02 12:51:23 UTC  CROP  P02 P02_c01.jpg scan_box=568,166,827,267 size=700x273
2026-12-02 12:51:24 UTC  CROP  P02 P02_c02.jpg scan_box=931,168,1273,304 size=700x278
2026-12-02 12:51:24 UTC  CROP  P04 P04_c01.jpg scan_box=1166,426,1308,518 size=700x454
2026-12-02 12:51:24 UTC  CROP  P06 P06_c01.jpg scan_box=937,534,1298,616 size=700x159
2026-12-02 12:51:24 UTC  CROP  P08 P08_c01.jpg scan_box=982,646,1066,738 size=639x700
2026-12-02 12:51:24 UTC  CROP  P09 P09_c01.jpg scan_box=1186,766,1306,849 size=700x484
2026-12-02 12:51:25 UTC  CROP  P10 P10_c01.jpg scan_box=517,848,719,933 size=700x295
2026-12-02 12:51:25 UTC  CROP  P15 P15_c01.jpg scan_box=1022,1044,1309,1155 size=700x271
2026-12-02 12:51:25 UTC  CROP  P15 P15_c02.jpg scan_box=1369,1042,1526,1150 size=700x482
2026-12-02 12:51:25 UTC  CROP  P19 P19_c01.jpg scan_box=993,1299,1222,1398 size=700x303
2026-12-02 12:51:26 UTC  CROP  P29 P29_c01.jpg scan_box=552,1924,628,2027 size=517x700
2026-12-02 12:51:26 UTC  CROP  P30 P30_c01.jpg scan_box=852,1937,995,2009 size=700x352
2026-12-02 12:51:26 UTC  CROP  P32 P32_c01.jpg scan_box=433,2012,836,2079 size=700x116
2026-12-02 12:51:26 UTC  CROP  P32 P32_c02.jpg scan_box=831,2007,1260,2079 size=700x117
2026-12-02 12:51:27 UTC  CROP  P34 P34_c01.jpg scan_box=1404,2007,1510,2088 size=700x535
2026-12-02 12:51:27 UTC  CROP  P34 P34_c02.jpg scan_box=484,2069,607,2145 size=700x433
2026-12-02 12:51:27 UTC  CROP  P35 P35_c01.jpg scan_box=714,2072,806,2139 size=700x510
2026-12-02 12:51:27 UTC  CROP  P36 P36_c01.jpg scan_box=997,2073,1261,2145 size=700x191
2026-12-02 12:53:53 UTC  READINGS  places=14 letters=27 seen_sha256=ab6ceda36a20e2aef350c1a40f6200c85a97b9dbe5f7c6cd7f83170b20f15537
2026-12-02 12:58:06 UTC  APPLY  places=14 changed=8 page_sha256=03932785946d102a2afcfc2f02eec8210a5612c9c93c442e80cd3dc3531463fc answers_sha256=29624fbda1102910c95c2e73493849f7c5fa7c672861aa3de82fd0084e01148a unknown_commands=0
2026-12-02 12:58:06 UTC  DONE  all conditions hold
2026-12-02 13:00:21 UTC  DONE  all conditions hold
```
