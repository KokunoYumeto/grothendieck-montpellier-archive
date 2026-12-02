# How the run worked: Q14_01_14_047

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q14_01_14_047

Page: cote 14, scan 47. Written by tools/done.py from out/progress.log, 2026-12-02 13:25:02 UTC.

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
| a letter | 1 |
| mine | 2 |

| decided by | places |
|---|---|
| SENSE | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:01:26 UTC  PLACES  places=3 pictures=1 his=0 placed_by_map=3
2026-12-02 13:01:54 UTC  CROP  P01 P01_c01.jpg scan_box=383,973,486,1035 size=700x421
2026-12-02 13:01:54 UTC  CROP  P02 P02_c01.jpg scan_box=1197,985,1256,1042 size=700x676
2026-12-02 13:01:54 UTC  CROP  P03 P03_c01.jpg scan_box=984,1034,1136,1099 size=700x299
2026-12-02 13:01:54 UTC  CROP  P03 P03_c02.jpg scan_box=1131,1037,1255,1101 size=700x361
2026-12-02 13:02:07 UTC  READINGS  places=3 letters=6 seen_sha256=991f4e482bca99bababca9a7da4b3a181def20bd53a14cb928fcbc6a7fa3512e
2026-12-02 13:02:47 UTC  CROP  P03 P03_c03.jpg scan_box=1126,1038,1230,1110 size=700x485
2026-12-02 13:03:32 UTC  APPLY  places=3 changed=2 page_sha256=c8acbe3ebe367a165a3b37f8865f383b9152fbcf7e98cf1e918b5083753f6e20 answers_sha256=cd5e18a64ca4457b24895d3ccac9bd14bf3b4272909bd8678ed5df0fa04cdca6 unknown_commands=0
2026-12-02 13:03:32 UTC  DONE  all conditions hold
2026-12-02 13:25:02 UTC  DONE  all conditions hold
```
