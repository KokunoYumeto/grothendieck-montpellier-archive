# How the run worked: Q161x5_01_161-5_016

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x5_01_161-5_016

Page: cote 161-5, scan 16. Written by tools/done.py from out/progress.log, 2026-12-02 19:42:55 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 1 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 1 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

1 places listed.

| by choice | places |
|---|---|
| mine | 1 |

| decided by | places |
|---|---|
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:29:25 UTC  PLACES  places=1 pictures=7 his=0 placed_by_map=27
2026-12-02 19:29:48 UTC  CROP  P28 P28_c01.jpg scan_box=47,1425,230,1545 size=700x459 on=page.jpg
2026-12-02 19:30:05 UTC  READINGS  places=1 letters=2 seen_sha256=4a0acfc4036c2e563348e39944aa5ad13ec244f0e6a0122d13cc42d1c56c84ff
2026-12-02 19:30:23 UTC  CROP  P28 P28_c02.jpg scan_box=164,1401,302,1539 size=700x700 on=page.jpg
2026-12-02 19:31:21 UTC  APPLY  places=1 changed=1 page_sha256=300b8e6744df70ca3d3529026a8983a7a8fcc1a623e65f488440b97bed4c3485 answers_sha256=694e2da4fcd7424321387917be7bdb57408ee497327c48e166eeb6da163e5c7d unknown_commands=0
2026-12-02 19:31:21 UTC  DONE  all conditions hold
2026-12-02 19:42:55 UTC  DONE  all conditions hold
```
