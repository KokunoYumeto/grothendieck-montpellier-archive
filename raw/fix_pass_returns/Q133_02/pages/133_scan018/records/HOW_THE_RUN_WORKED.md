# How the run worked: Q133_02_133_018

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q133_02_133_018

Page: cote 133, scan 18. Written by tools/done.py from out/progress.log, 2026-12-02 13:28:06 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 2 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 3 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

2 places listed.

| by choice | places |
|---|---|
| a letter | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:00:09 UTC  PLACES  places=2 pictures=2 his=0 placed_by_map=2
2026-12-02 13:00:53 UTC  CROP  P01 P01_c01.jpg scan_box=952,72,1097,152 size=700x386
2026-12-02 13:00:53 UTC  CROP  P01 P01_c02.jpg scan_box=1265,71,1387,150 size=700x453
2026-12-02 13:00:53 UTC  CROP  P02 P02_c01.jpg scan_box=270,1215,479,1338 size=700x412
2026-12-02 13:01:22 UTC  READINGS  places=2 letters=4 seen_sha256=60fc1ef9590c37bb6c0dc2610c322e47e3d0b226df499512a184bca4c8842c67
2026-12-02 13:02:15 UTC  APPLY  places=2 changed=2 page_sha256=e8e9524f6c372380ed29bfb0daa213b8916d48426b36b97c0dd06eafd18966ce answers_sha256=ed531695f2c4230415050d5a47bfe0c7909f7120240c00188b2cb4aef024d100 unknown_commands=0
2026-12-02 13:02:15 UTC  DONE  all conditions hold
2026-12-02 13:28:06 UTC  DONE  all conditions hold
```
