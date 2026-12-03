# How the run worked: Q156x9_22_156-9_113

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x9_22_156-9_113

Page: cote 156-9, scan 113. Written by tools/done.py from out/progress.log, 2026-12-03 15:12:49 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 2 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 2 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:01:26 UTC  PLACES  places=7 pictures=4 his=0 placed_by_map=5
2026-12-03 15:02:35 UTC  CROP  P01 P01_c01.jpg scan_box=185,263,531,767 size=481x700
2026-12-03 15:02:35 UTC  CROP  P01 P01_c02.jpg scan_box=278,426,460,581 size=700x596
2026-12-03 15:02:35 UTC  CROP  P02 P02_c01.jpg scan_box=143,807,486,1188 size=630x700
2026-12-03 15:02:36 UTC  CROP  P03 P03_c01.jpg scan_box=668,786,748,881 size=589x700
2026-12-03 15:02:36 UTC  CROP  P04 P04_c01.jpg scan_box=945,793,1033,894 size=610x700
2026-12-03 15:02:36 UTC  CROP  P05 P05_c01.jpg scan_box=630,905,997,1149 size=700x465
2026-12-03 15:02:36 UTC  CROP  P05 P05_c02.jpg scan_box=989,934,1531,1155 size=700x285
2026-12-03 15:02:36 UTC  CROP  P06 P06_c01.jpg scan_box=399,1192,893,1291 size=700x140
2026-12-03 15:02:37 UTC  CROP  P06 P06_c02.jpg scan_box=923,1186,1336,1284 size=700x166
2026-12-03 15:02:37 UTC  CROP  P07 P07_c01.jpg scan_box=709,1262,1210,1469 size=700x289 on=G03
2026-12-03 15:04:23 UTC  CROP  P05 P05_c03.jpg scan_box=761,975,915,1073 size=700x445
2026-12-03 15:05:26 UTC  READINGS  places=7 letters=14 seen_sha256=512980185ae5965fadbfdca728393ba55d865b4f328bf416fcd71c264a7f7ed1
2026-12-03 15:12:08 UTC  APPLY  places=7 changed=6 page_sha256=edca3913526543338d00d827233eda725905e8d54cad8fa91206325c27104b43 answers_sha256=d619360251d284a39c5b6a2063e884b5959dbbba4e4bdbd1c77c98638967b711 unknown_commands=0
2026-12-03 15:12:08 UTC  DONE  all conditions hold
2026-12-03 15:12:49 UTC  DONE  all conditions hold
```
