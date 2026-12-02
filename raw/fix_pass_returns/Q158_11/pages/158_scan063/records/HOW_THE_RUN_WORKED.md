# How the run worked: Q158_11_158_063

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q158_11_158_063

Page: cote 158, scan 63. Written by tools/done.py from out/progress.log, 2026-12-02 13:30:51 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 3 |
| SENSE | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:01:32 UTC  PLACES  places=8 pictures=3 his=0 placed_by_map=8
2026-12-02 13:02:23 UTC  CROP  P01 P01_c01.jpg scan_box=238,31,679,317 size=700x454 on=page.jpg
2026-12-02 13:02:23 UTC  CROP  P02 P02_c01.jpg scan_box=55,324,603,456 size=700x169 on=page.jpg
2026-12-02 13:02:24 UTC  CROP  P02 P02_c02.jpg scan_box=773,317,1429,452 size=700x144 on=page.jpg
2026-12-02 13:02:25 UTC  CROP  P03 P03_c01.jpg scan_box=674,428,937,626 size=700x527 on=page.jpg
2026-12-02 13:02:25 UTC  CROP  P04 P04_c01.jpg scan_box=182,649,710,860 size=700x280 on=page.jpg
2026-12-02 13:02:26 UTC  CROP  P04 P04_c02.jpg scan_box=769,622,1298,975 size=700x467 on=page.jpg
2026-12-02 13:02:26 UTC  CROP  P05 P05_c01.jpg scan_box=200,1085,893,1181 size=700x97
2026-12-02 13:02:27 UTC  CROP  P06 P06_c01.jpg scan_box=471,1174,1055,1275 size=700x121
2026-12-02 13:02:27 UTC  CROP  P06 P06_c02.jpg scan_box=470,1263,1174,1361 size=700x97
2026-12-02 13:02:28 UTC  CROP  P07 P07_c01.jpg scan_box=510,1530,949,1644 size=700x182
2026-12-02 13:02:28 UTC  CROP  P07 P07_c02.jpg scan_box=468,1780,754,1908 size=700x313
2026-12-02 13:02:29 UTC  CROP  P08 P08_c01.jpg scan_box=1085,1854,1402,1967 size=700x250
2026-12-02 13:02:30 UTC  CROP  P08 P08_c02.jpg scan_box=1151,2120,1393,2194 size=700x214
2026-12-02 13:03:24 UTC  READINGS  places=8 letters=16 seen_sha256=6a8d5aaf080c9776ef727d2d93b7254a7d8189b0855cc66a3ce3c0c9c534a02a
2026-12-02 13:04:03 UTC  CROP  P06 P06_c03.jpg scan_box=200,1430,525,1551 size=700x261
2026-12-02 13:04:37 UTC  CROP  X01 X01_c01.jpg scan_box=809,126,1226,277 size=700x253 on=page.jpg
2026-12-02 13:06:01 UTC  APPLY  places=8 changed=5 page_sha256=feabe63c918efd98db5a38968bbc8b51fbb7798cfd9f209e6adca2dafaa07006 answers_sha256=7d6d4ee69ee783f40f5ca125f76207466534e2c38572e49efe21c72a5e2b5bb8 unknown_commands=0
2026-12-02 13:06:02 UTC  DONE  all conditions hold
2026-12-02 13:30:51 UTC  DONE  all conditions hold
```
