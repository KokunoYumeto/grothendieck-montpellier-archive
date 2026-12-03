# How the run worked: Q157x3_05_157-3_022

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_05_157-3_022

Page: cote 157-3, scan 22. Written by tools/done.py from out/progress.log, 2026-12-03 15:48:31 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 1 |

| decided by | places |
|---|---|
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 5 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:43:55 UTC  PLACES  places=7 pictures=4 his=0 placed_by_map=15
2026-12-03 15:44:38 UTC  CROP  P01 P01_c01.jpg scan_box=1308,96,1597,195 size=700x240
2026-12-03 15:44:38 UTC  CROP  P02 P02_c01.jpg scan_box=910,185,1038,270 size=700x465
2026-12-03 15:44:38 UTC  CROP  P04 P04_c01.jpg scan_box=732,325,868,447 size=700x628
2026-12-03 15:44:39 UTC  CROP  P04 P04_c02.jpg scan_box=1153,309,1311,409 size=700x443
2026-12-03 15:44:39 UTC  CROP  P05 P05_c01.jpg scan_box=1081,533,1203,649 size=700x666
2026-12-03 15:44:39 UTC  CROP  P06 P06_c01.jpg scan_box=1459,511,1631,603 size=700x374
2026-12-03 15:44:39 UTC  CROP  P10 P10_c01.jpg scan_box=760,1245,905,1340 size=700x459
2026-12-03 15:44:40 UTC  CROP  P11 P11_c01.jpg scan_box=809,1386,953,1491 size=700x510
2026-12-03 15:45:29 UTC  CROP  P10 P10_c02.jpg scan_box=604,1278,760,1372 size=700x422
2026-12-03 15:45:29 UTC  CROP  P11 P11_c02.jpg scan_box=553,1426,812,1522 size=700x259
2026-12-03 15:46:01 UTC  READINGS  places=7 letters=7 seen_sha256=611054a222d39d811f077b3941babeb160ac3bcb1c28ce12b8dcc6e8d0f62dc6
2026-12-03 15:47:09 UTC  CROP  P02 P02_c02.jpg scan_box=1274,660,1393,734 size=700x435 on=G01
2026-12-03 15:47:09 UTC  CROP  X01 X01_c01.jpg scan_box=566,2200,758,2308 size=700x394 on=page.jpg
2026-12-03 15:48:31 UTC  APPLY  places=7 changed=7 page_sha256=df12281188903b4970c15d3861571613216b393cdff77c9bed6bd809ad543b9c answers_sha256=51448b824514352ee64dae344c21ab864a0ec017fe97c95963e678e3ee473eb7 unknown_commands=0
2026-12-03 15:48:31 UTC  DONE  all conditions hold
```
