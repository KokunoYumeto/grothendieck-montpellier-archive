# How the run worked: Q156x1_05_156-1_022

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x1_05_156-1_022

Page: cote 156-1, scan 22. Written by tools/done.py from out/progress.log, 2026-12-03 19:25:18 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 5 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 5 |
| medium | 2 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 19:19:44 UTC  PLACES  places=7 pictures=3 his=0 placed_by_map=11
2026-12-03 19:20:34 UTC  CROP  P01 P01_c01.jpg scan_box=1085,278,1391,414 size=700x311
2026-12-03 19:20:35 UTC  CROP  P01 P01_c02.jpg scan_box=744,956,1002,1070 size=700x309
2026-12-03 19:20:35 UTC  CROP  P03 P03_c01.jpg scan_box=297,1184,981,1345 size=700x165
2026-12-03 19:20:35 UTC  CROP  P04 P04_c01.jpg scan_box=1270,1153,1516,1292 size=700x396
2026-12-03 19:20:35 UTC  CROP  P05 P05_c01.jpg scan_box=784,1418,1142,1502 size=700x164
2026-12-03 19:20:35 UTC  CROP  P07 P07_c01.jpg scan_box=1307,1601,1436,1671 size=700x380
2026-12-03 19:20:35 UTC  CROP  P09 P09_c01.jpg scan_box=1188,1942,1523,2011 size=700x144
2026-12-03 19:20:36 UTC  CROP  P09 P09_c02.jpg scan_box=984,2005,1450,2096 size=700x137
2026-12-03 19:20:36 UTC  CROP  P10 P10_c01.jpg scan_box=1008,2098,1135,2167 size=700x380
2026-12-03 19:22:14 UTC  READINGS  places=7 letters=14 seen_sha256=10776d2f2d47a71126a0cb46e28c0822907a1cd2dbc4e3dd2c83fb3536a65a82
2026-12-03 19:25:18 UTC  APPLY  places=7 changed=6 page_sha256=f813809ae67e4a230ebe7f0db38462088da8ced7d9369a395dfa312bef2906ab answers_sha256=5e34bf4e47085a1ef91f547bc37566bf5610416f6f5bd4b348dc9b1515eeae43 unknown_commands=0
2026-12-03 19:25:18 UTC  DONE  all conditions hold
```
