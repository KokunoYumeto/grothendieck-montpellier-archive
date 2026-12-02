# How the run worked: Q19_10_19_055

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q19_10_19_055

Page: cote 19, scan 55. Written by tools/done.py from out/progress.log, 2026-12-02 13:44:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 2 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 2 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

2 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| open | 1 |

| decided by | places |
|---|---|
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 1 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:13:33 UTC  PLACES  places=2 pictures=1 his=0 placed_by_map=2
2026-12-02 13:13:49 UTC  CROP  P01 P01_c01.jpg scan_box=1216,67,1434,132 size=700x209
2026-12-02 13:13:49 UTC  CROP  P02 P02_c01.jpg scan_box=676,149,801,222 size=700x409
2026-12-02 13:14:21 UTC  READINGS  places=2 letters=4 seen_sha256=512e4c379a4254fd6204944b2f5fbcf0e30037b0c4500e7af753261df2cee801
2026-12-02 13:14:54 UTC  APPLY  places=2 changed=0 page_sha256=4f07e6621942cabc691581ada80e7e218cc07aa139a50cff15bb57a421f438bc answers_sha256=af565f008d5261550aebe37ee59f861d5b28bbd4f02585d64d6e7cad229580ee unknown_commands=0
2026-12-02 13:14:54 UTC  DONE  all conditions hold
2026-12-02 13:44:02 UTC  DONE  all conditions hold
```
