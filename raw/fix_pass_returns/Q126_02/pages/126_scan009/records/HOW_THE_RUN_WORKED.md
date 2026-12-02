# How the run worked: Q126_02_126_009

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q126_02_126_009

Page: cote 126, scan 9. Written by tools/done.py from out/progress.log, 2026-12-02 12:30:49 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 3 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 4 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

3 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| open | 1 |

| decided by | places |
|---|---|
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 1 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:08:41 UTC  PLACES  places=3 pictures=1 his=0 placed_by_map=3
2026-12-02 12:08:59 UTC  CROP  P01 P01_c01.jpg scan_box=1225,257,1349,334 size=700x435
2026-12-02 12:08:59 UTC  CROP  P01 P01_c02.jpg scan_box=1338,257,1483,342 size=700x410
2026-12-02 12:08:59 UTC  CROP  P02 P02_c01.jpg scan_box=1121,430,1376,520 size=700x247
2026-12-02 12:08:59 UTC  CROP  P03 P03_c01.jpg scan_box=1419,524,1676,593 size=700x188
2026-12-02 12:09:27 UTC  READINGS  places=3 letters=5 seen_sha256=a7f51e1a0f0cb5140c4ff2cce5fd35a12b09eec92e158caeba1ea97ddf828dcc
2026-12-02 12:10:08 UTC  CROP  P01 P01_c03.jpg scan_box=1402,265,1472,333 size=700x680
2026-12-02 12:11:02 UTC  APPLY  places=3 changed=2 page_sha256=4da7fdd255cd7b6b9959991b62cd97986c472cbfb2d3317be6dc7bdbd7c933b2 answers_sha256=27ad76e8a563bc2a584db2bb55a67ed8b7e67fe01c877669bd8549207b5e3ac9 unknown_commands=1
2026-12-02 12:11:02 UTC  DONE  all conditions hold
2026-12-02 12:30:11 UTC  APPLY  places=3 changed=2 page_sha256=4da7fdd255cd7b6b9959991b62cd97986c472cbfb2d3317be6dc7bdbd7c933b2 answers_sha256=db956518696b2c570f1a4e8c8f270ae783fe3c96dd93c3229bbde4f160824ce1 unknown_commands=1
2026-12-02 12:30:11 UTC  DONE  all conditions hold
2026-12-02 12:30:49 UTC  DONE  all conditions hold
```
