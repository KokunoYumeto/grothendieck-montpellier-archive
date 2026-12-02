# How the run worked: Q119_01_119_245

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q119_01_119_245

Page: cote 119, scan 245. Written by tools/done.py from out/progress.log, 2026-12-02 19:44:32 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 4 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 2 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

4 places listed.

| by choice | places |
|---|---|
| a letter | 4 |

| decided by | places |
|---|---|
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| kept, on a close-up | 2 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:38:58 UTC  PLACES  places=4 pictures=3 his=0 placed_by_map=4
2026-12-02 19:39:26 UTC  CROP  P01 P01_c01.jpg scan_box=1485,1092,1626,1152 size=700x298
2026-12-02 19:39:27 UTC  CROP  P02 P02_c01.jpg scan_box=1498,1140,1624,1196 size=700x311
2026-12-02 19:39:36 UTC  READINGS  places=4 letters=8 seen_sha256=9da4e53381501ecffdf7e82f08986f42dfcc3f7b51127ce9432be663a706e6f6
2026-12-02 19:39:54 UTC  APPLY  places=4 changed=0 page_sha256=558e6cf2b80b4e616ce7a8599ee1d5722ab311d4f20417cc5d7f25a874c5f08c answers_sha256=eb7f05b36ed60f84a54d452767f0878e911f7f8564b603ca0d4b36c6438da748 unknown_commands=0
2026-12-02 19:39:54 UTC  DONE  all conditions hold
2026-12-02 19:44:32 UTC  DONE  all conditions hold
```
