# How the run worked: Q18_04_18_012

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q18_04_18_012

Page: cote 18, scan 12. Written by tools/done.py from out/progress.log, 2026-12-02 12:48:18 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 3 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 5 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

3 places listed.

| by choice | places |
|---|---|
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:03:36 UTC  PLACES  places=3 pictures=2 his=0 placed_by_map=1
2026-12-02 12:04:41 UTC  CROP  P01 P01_c01.jpg scan_box=771,1455,1624,1594 size=700x114
2026-12-02 12:04:42 UTC  CROP  P01 P01_c02.jpg scan_box=370,1585,691,1722 size=700x299
2026-12-02 12:04:43 UTC  CROP  P02 P02_c01.jpg scan_box=27,329,259,639 size=524x700
2026-12-02 12:04:44 UTC  CROP  P03 P03_c01.jpg scan_box=17,1093,298,1285 size=700x478 on=G01
2026-12-02 12:05:06 UTC  CROP  P01 P01_c03.jpg scan_box=1234,1385,1682,1552 size=700x261
2026-12-02 12:06:02 UTC  READINGS  places=3 letters=4 seen_sha256=f38fff2b73f0c562d115408d9b14e08b78ce0373bb4d76c91a5f753049213810
2026-12-02 12:10:03 UTC  APPLY  places=3 changed=3 page_sha256=7776e71be1bf3008e5df8046f49941fcb1734188b34ab22b09b843a3b5213903 answers_sha256=0ceb51767dbd75d872f91c89cbcdb761cfca29fe00c827f8c5577d88b687ffd1 unknown_commands=0
2026-12-02 12:10:03 UTC  DONE  all conditions hold
2026-12-02 12:48:18 UTC  DONE  all conditions hold
```
