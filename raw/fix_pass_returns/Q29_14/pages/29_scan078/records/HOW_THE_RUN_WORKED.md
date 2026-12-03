# How the run worked: Q29_14_29_078

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q29_14_29_078

Page: cote 29, scan 78. Written by tools/done.py from out/progress.log, 2026-12-03 15:34:15 UTC.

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
| a letter | 1 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 1 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:31:46 UTC  PLACES  places=2 pictures=2 his=0 placed_by_map=2
2026-12-03 15:32:52 UTC  CROP  P01 P01_c01.jpg scan_box=1336,262,1494,312 size=700x222
2026-12-03 15:32:53 UTC  CROP  P02 P02_c01.jpg scan_box=1248,458,1708,565 size=700x163
2026-12-03 15:33:39 UTC  READINGS  places=2 letters=4 seen_sha256=6ead29ca19cfff836b19cb24712042942e6241245bbf6b1fab8160505a885007
2026-12-03 15:34:15 UTC  APPLY  places=2 changed=0 page_sha256=c84e02da6eda2498108e26c975633597ce12e67532865a8e7282bbdb19e551e6 answers_sha256=f9c327402340a3730a7d637aca99336e895234afd51348434577bd051f46b4c7 unknown_commands=0
2026-12-03 15:34:15 UTC  DONE  all conditions hold
```
