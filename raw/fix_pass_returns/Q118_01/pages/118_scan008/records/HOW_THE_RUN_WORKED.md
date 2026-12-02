# How the run worked: Q118_01_118_008

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q118_01_118_008

Page: cote 118, scan 8. Written by tools/done.py from out/progress.log, 2026-12-02 19:38:27 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 3 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 4 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

3 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 1 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 2 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:30:15 UTC  PLACES  places=3 pictures=1 his=0 placed_by_map=3
2026-12-02 19:37:03 UTC  CROP  P01 P01_c01.jpg scan_box=305,1044,413,1133 size=700x577
2026-12-02 19:37:04 UTC  CROP  P01 P01_c02.jpg scan_box=414,1033,557,1119 size=700x421
2026-12-02 19:37:04 UTC  CROP  P02 P02_c01.jpg scan_box=443,1131,742,1258 size=700x297
2026-12-02 19:37:05 UTC  CROP  P03 P03_c01.jpg scan_box=163,1144,260,1424 size=242x700 on=page.jpg
2026-12-02 19:37:37 UTC  READINGS  places=3 letters=5 seen_sha256=d46ccc2f1e87c7aa80cfa0ab3cca5df9a4e5921be2ebdf9a2a272ca4449ab815
2026-12-02 19:38:27 UTC  APPLY  places=3 changed=2 page_sha256=c243405724f2ea9f13348159316376bc41645357d1c37bfebb3c976ed67d1978 answers_sha256=64a5c185150a6223081bd7b9f0fa5ea4dd16582aa1a5538df67f1cbd7921a23e unknown_commands=0
2026-12-02 19:38:27 UTC  DONE  all conditions hold
```
