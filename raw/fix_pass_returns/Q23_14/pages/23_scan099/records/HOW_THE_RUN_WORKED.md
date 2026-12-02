# How the run worked: Q23_14_23_099

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q23_14_23_099

Page: cote 23, scan 99. Written by tools/done.py from out/progress.log, 2026-12-02 13:11:17 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:32:58 UTC  PLACES  places=6 pictures=3 his=0 placed_by_map=13
2026-12-02 12:33:45 UTC  CROP  P02 P02_c01.jpg scan_box=1426,129,1667,215 size=700x250
2026-12-02 12:33:46 UTC  CROP  P04 P04_c01.jpg scan_box=931,177,1405,313 size=700x201
2026-12-02 12:33:46 UTC  CROP  P06 P06_c01.jpg scan_box=1413,257,1665,337 size=700x222
2026-12-02 12:33:46 UTC  CROP  P07 P07_c01.jpg scan_box=795,469,1084,563 size=700x228
2026-12-02 12:33:47 UTC  CROP  P07 P07_c02.jpg scan_box=1194,605,1605,701 size=700x164
2026-12-02 12:33:47 UTC  CROP  P07 P07_c03.jpg scan_box=859,825,1410,975 size=700x191
2026-12-02 12:33:48 UTC  CROP  P09 P09_c01.jpg scan_box=648,1153,736,1225 size=700x573 on=G03
2026-12-02 12:33:48 UTC  CROP  P10 P10_c01.jpg scan_box=354,1292,593,1363 size=700x208
2026-12-02 12:34:42 UTC  READINGS  places=6 letters=12 seen_sha256=a407635267f2e14124bd51e967da59884dbfc281191a261cb8428b1b84feb498
2026-12-02 12:35:56 UTC  APPLY  places=6 changed=1 page_sha256=fd599990b25d713e8b9ee472bf829e7c5c0e9d4b8277ef0ec6b24311df07d03d answers_sha256=2da456d412d5e4dd66c9aaa124f0bb07fdd5d0b4fc3557696abcf056308bbeca unknown_commands=0
2026-12-02 12:35:56 UTC  DONE  all conditions hold
2026-12-02 13:11:17 UTC  DONE  all conditions hold
```
