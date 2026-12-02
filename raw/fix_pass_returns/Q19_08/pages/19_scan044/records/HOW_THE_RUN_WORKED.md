# How the run worked: Q19_08_19_044

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q19_08_19_044

Page: cote 19, scan 44. Written by tools/done.py from out/progress.log, 2026-12-02 12:51:35 UTC.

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
| a letter | 2 |

| decided by | places |
|---|---|
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:27:03 UTC  PLACES  places=2 pictures=1 his=0 placed_by_map=2
2026-12-02 12:27:26 UTC  CROP  P01 P01_c01.jpg scan_box=1485,72,1697,143 size=700x234
2026-12-02 12:27:27 UTC  CROP  P02 P02_c01.jpg scan_box=408,241,670,361 size=700x321 on=page.jpg
2026-12-02 12:27:51 UTC  READINGS  places=2 letters=4 seen_sha256=f7f6ab86972da9ff64c19195543099080c52d3b73301fe797fb53da27167db10
2026-12-02 12:28:21 UTC  APPLY  places=2 changed=1 page_sha256=028916f4b16305bb9d33e9737762928eeb159210abc5932ff1735266368afa78 answers_sha256=393d40cdaa5390884d2ead33a230e02426ff319bf237326d5782b333b6fef898 unknown_commands=0
2026-12-02 12:28:21 UTC  DONE  all conditions hold
2026-12-02 12:51:35 UTC  DONE  all conditions hold
```
