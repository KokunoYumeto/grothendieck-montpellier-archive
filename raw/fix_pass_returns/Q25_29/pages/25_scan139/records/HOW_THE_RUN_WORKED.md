# How the run worked: Q25_29_25_139

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q25_29_25_139

Page: cote 25, scan 139. Written by tools/done.py from out/progress.log, 2026-12-03 14:06:46 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 2 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 4 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

2 places listed.

| by choice | places |
|---|---|
| mine | 2 |

| decided by | places |
|---|---|
| INK | 2 |

| confidence | places |
|---|---|
| high | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:05:38 UTC  PLACES  places=2 pictures=1 his=0 placed_by_map=5
2026-12-03 14:05:57 UTC  CROP  P02 P02_c01.jpg scan_box=627,246,1196,288 size=700x52
2026-12-03 14:05:57 UTC  CROP  P03 P03_c01.jpg scan_box=192,311,327,357 size=700x239
2026-12-03 14:05:58 UTC  CROP  P05 P05_c01.jpg scan_box=863,382,942,420 size=700x337
2026-12-03 14:05:58 UTC  CROP  P04 P04_c01.jpg scan_box=192,382,445,424 size=700x116
2026-12-03 14:06:12 UTC  READINGS  places=2 letters=2 seen_sha256=488813239a75a204cd76c4ebc3c758e23c15a172b57a4be802f329382800b87b
2026-12-03 14:06:46 UTC  APPLY  places=2 changed=2 page_sha256=f4e7425bf508401232963f8b5f90dcadf7eb02484d5d02fa5227e4780bed4b5f answers_sha256=887a57d695f06c1d3c9f56644c39d15236203eb8d49c058d5a06c114724484c5 unknown_commands=0
2026-12-03 14:06:46 UTC  DONE  all conditions hold
```
