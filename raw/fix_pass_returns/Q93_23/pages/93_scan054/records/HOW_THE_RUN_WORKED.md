# How the run worked: Q93_23_93_054

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_23_93_054

Page: cote 93, scan 54. Written by tools/done.py from out/progress.log, 2026-12-03 08:25:33 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 3 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 5 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

3 places listed.

| by choice | places |
|---|---|
| mine | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:22:30 UTC  PLACES  places=3 pictures=3 his=0 placed_by_map=5
2026-12-03 08:23:43 UTC  CROP  P01 P01_c01.jpg scan_box=425,380,557,436 size=700x297
2026-12-03 08:23:43 UTC  CROP  P03 P03_c01.jpg scan_box=440,745,570,809 size=700x345
2026-12-03 08:23:43 UTC  CROP  P05 P05_c01.jpg scan_box=455,959,678,1021 size=700x195
2026-12-03 08:23:43 UTC  CROP  P02 P02_c01.jpg scan_box=1242,389,1382,439 size=700x250
2026-12-03 08:23:44 UTC  CROP  P04 P04_c01.jpg scan_box=947,905,1149,948 size=700x149
2026-12-03 08:24:19 UTC  READINGS  places=3 letters=5 seen_sha256=2e6400825695354bfba3337d274bd9e96e6d2e0db961de2726f038b2c1e92902
2026-12-03 08:25:33 UTC  APPLY  places=3 changed=3 page_sha256=57ae2b66b162a5a2d647a61f6c2cc893046394a7ca7ae1b436140f81deff5b90 answers_sha256=67bd02cab42a5316908a99e2ce63ddac189464431b9dec9c20f2a0a0fb4da127 unknown_commands=0
2026-12-03 08:25:33 UTC  DONE  all conditions hold
```
