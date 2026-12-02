# How the run worked: Q118_02_118_016

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q118_02_118_016

Page: cote 118, scan 16. Written by tools/done.py from out/progress.log, 2026-12-02 09:24:56 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 4 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 4 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

4 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 2 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:02:04 UTC  PLACES  places=4 pictures=1 his=0 placed_by_map=7
2026-12-02 09:02:28 UTC  CROP  P01 P01_c01.jpg scan_box=1461,66,1650,162 size=700x356
2026-12-02 09:02:28 UTC  CROP  P03 P03_c01.jpg scan_box=269,170,938,269 size=700x104
2026-12-02 09:02:28 UTC  CROP  P04 P04_c01.jpg scan_box=1162,130,1357,253 size=700x442
2026-12-02 09:02:50 UTC  CROP  P07 P07_c01.jpg scan_box=133,2295,445,2429 size=700x301 on=page.jpg
2026-12-02 09:03:17 UTC  READINGS  places=4 letters=8 seen_sha256=34d06baa560f1a55e7114f29e9728886383b9e188e123fe5e903fa1c6841cb68
2026-12-02 09:04:01 UTC  APPLY  places=4 changed=1 page_sha256=ccb9290520281aa3b4f0e93ba7e61b404f67c7729aef3eb0ecf0c21ee8c7974c answers_sha256=9c955dce0853cec53012cfac39991d5d576ae5bb5876699d08fa3b2a590f1201 unknown_commands=0
2026-12-02 09:04:01 UTC  DONE  all conditions hold
2026-12-02 09:24:56 UTC  DONE  all conditions hold
```
