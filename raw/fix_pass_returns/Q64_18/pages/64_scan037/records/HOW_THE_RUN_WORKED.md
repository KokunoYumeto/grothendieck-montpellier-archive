# How the run worked: Q64_18_64_037

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q64_18_64_037

Page: cote 64, scan 37. Written by tools/done.py from out/progress.log, 2026-12-03 17:00:42 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 1 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 3 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:55:41 UTC  PLACES  places=6 pictures=5 his=0 placed_by_map=9
2026-12-03 16:56:19 UTC  CROP  P02 P02_c01.jpg scan_box=656,341,869,458 size=700x385
2026-12-03 16:56:19 UTC  CROP  P02 P02_c02.jpg scan_box=887,445,1122,541 size=700x286
2026-12-03 16:56:19 UTC  CROP  P04 P04_c01.jpg scan_box=540,646,944,728 size=700x142
2026-12-03 16:56:19 UTC  CROP  P04 P04_c02.jpg scan_box=548,724,1001,866 size=700x219
2026-12-03 16:56:20 UTC  CROP  P05 P05_c01.jpg scan_box=1098,1099,1291,1261 size=700x588
2026-12-03 16:56:20 UTC  CROP  P05 P05_c02.jpg scan_box=1143,1267,1535,1341 size=700x132
2026-12-03 16:56:20 UTC  CROP  P06 P06_c01.jpg scan_box=592,1464,688,1603 size=483x700
2026-12-03 16:56:20 UTC  CROP  P06 P06_c02.jpg scan_box=1277,1530,1516,1711 size=700x530
2026-12-03 16:56:21 UTC  CROP  P07 P07_c01.jpg scan_box=1424,1817,1634,1887 size=700x233
2026-12-03 16:56:21 UTC  CROP  P08 P08_c01.jpg scan_box=1352,1885,1567,1955 size=700x228
2026-12-03 16:56:46 UTC  CROP  P04 P04_c03.jpg scan_box=1375,669,1679,781 size=700x258 on=page.jpg
2026-12-03 16:57:31 UTC  READINGS  places=6 letters=11 seen_sha256=a444e2fa8447596e81ff6f49af5fe5831712b89cf851d1aa10c4ef26a03c8331
2026-12-03 17:00:42 UTC  APPLY  places=6 changed=4 page_sha256=34af578381235f96669a4ab193542940ef1bee6f1f2ffd4eb740698be88acf67 answers_sha256=ed69353c198919b2062bdfa1cbcbc4e1bf592ccf13887be16058c921479b0469 unknown_commands=0
2026-12-03 17:00:42 UTC  DONE  all conditions hold
```
