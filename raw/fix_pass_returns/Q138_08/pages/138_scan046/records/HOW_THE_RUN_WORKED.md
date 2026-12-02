# How the run worked: Q138_08_138_046

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q138_08_138_046

Page: cote 138, scan 46. Written by tools/done.py from out/progress.log, 2026-12-02 13:27:31 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 6 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 1 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 2 |

| confidence | places |
|---|---|
| high | 3 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:07:44 UTC  PLACES  places=6 pictures=2 his=0 placed_by_map=10
2026-12-02 13:08:44 UTC  CROP  P02 P02_c01.jpg scan_box=220,150,549,241 size=700x194
2026-12-02 13:08:45 UTC  CROP  P03 P03_c01.jpg scan_box=220,240,582,323 size=700x160
2026-12-02 13:08:45 UTC  CROP  P04 P04_c01.jpg scan_box=994,229,1484,344 size=700x164
2026-12-02 13:08:45 UTC  CROP  P05 P05_c01.jpg scan_box=223,324,754,433 size=700x144
2026-12-02 13:08:45 UTC  CROP  P09 P09_c01.jpg scan_box=743,532,854,636 size=700x656
2026-12-02 13:08:46 UTC  CROP  P10 P10_c01.jpg scan_box=452,645,668,774 size=700x418
2026-12-02 13:10:36 UTC  READINGS  places=6 letters=11 seen_sha256=a062f0eec059e966319880e02dc1b9fb6895338defbc18ed83f5df2cdd6a1002
2026-12-02 13:13:00 UTC  APPLY  places=6 changed=5 page_sha256=b192103a00b4b6ae7c70a884b5483469c7c48f319916b1a98bbdbc629b2de892 answers_sha256=a596d7297e706cb90db373405d79d0bd1a9d5cc9e91d61be16d9a83af789965c unknown_commands=0
2026-12-02 13:13:00 UTC  DONE  all conditions hold
2026-12-02 13:27:31 UTC  DONE  all conditions hold
```
