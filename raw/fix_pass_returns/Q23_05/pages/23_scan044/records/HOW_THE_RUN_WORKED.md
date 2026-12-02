# How the run worked: Q23_05_23_044

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q23_05_23_044

Page: cote 23, scan 44. Written by tools/done.py from out/progress.log, 2026-12-02 19:37:49 UTC.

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
| a letter | 3 |
| open | 1 |

| decided by | places |
|---|---|
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| kept, on a close-up | 2 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:29:32 UTC  PLACES  places=4 pictures=2 his=0 placed_by_map=7
2026-12-02 19:29:46 UTC  CROP  P02 P02_c01.jpg scan_box=361,166,448,226 size=700x483
2026-12-02 19:29:47 UTC  CROP  P07 P07_c01.jpg scan_box=1155,1302,1388,1421 size=700x358
2026-12-02 19:30:00 UTC  READINGS  places=4 letters=8 seen_sha256=86d159635eb90be9a45e40d030799b9a457f173829ef3b2413af71f07496a802
2026-12-02 19:30:21 UTC  APPLY  places=4 changed=0 page_sha256=a7209b5424d52c83e3ed9d1d6eb0e027a0bdfe8b4a497ceab1f7d36f7b4c489b answers_sha256=73eddc85693e85199c609776ecfabd079ffa97113dffd4dd8b1d72c3e53fffc5 unknown_commands=0
2026-12-02 19:30:21 UTC  DONE  all conditions hold
2026-12-02 19:37:49 UTC  DONE  all conditions hold
```
