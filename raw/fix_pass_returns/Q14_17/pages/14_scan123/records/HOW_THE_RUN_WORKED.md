# How the run worked: Q14_17_14_123

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q14_17_14_123

Page: cote 14, scan 123. Written by tools/done.py from out/progress.log, 2026-12-02 13:47:56 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 6 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 2 |

| decided by | places |
|---|---|
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:35:59 UTC  PLACES  places=6 pictures=2 his=0 placed_by_map=3
2026-12-02 13:36:45 UTC  CROP  P01 P01_c01.jpg scan_box=281,51,521,145 size=700x274
2026-12-02 13:36:45 UTC  CROP  P02 P02_c01.jpg scan_box=520,73,633,142 size=700x427
2026-12-02 13:36:45 UTC  CROP  P03 P03_c01.jpg scan_box=402,365,681,635 size=700x677 on=M01
2026-12-02 13:36:45 UTC  CROP  P04 P04_c01.jpg scan_box=381,278,709,625 size=662x700
2026-12-02 13:36:46 UTC  CROP  P05 P05_c01.jpg scan_box=621,289,1018,632 size=700x605
2026-12-02 13:36:46 UTC  CROP  P06 P06_c01.jpg scan_box=881,293,1179,488 size=700x458
2026-12-02 13:37:46 UTC  READINGS  places=6 letters=12 seen_sha256=a15420fd7005a3571add6933cf117d4c3fd265801056e0069b231b9841aff528
2026-12-02 13:38:08 UTC  CROP  X01 X01_c01.jpg scan_box=402,408,538,485 size=700x396 on=M01
2026-12-02 13:39:21 UTC  APPLY  places=6 changed=3 page_sha256=14a98648f811ef7e18b068820dfb1fef7e0e1f791593f308890caaf26b1a83dc answers_sha256=19be25b35f9a6d68c6f93b8fbb8cc7e09fda7924733b8fc7cc57168e6833c360 unknown_commands=0
2026-12-02 13:39:21 UTC  DONE  all conditions hold
2026-12-02 13:47:56 UTC  DONE  all conditions hold
```
