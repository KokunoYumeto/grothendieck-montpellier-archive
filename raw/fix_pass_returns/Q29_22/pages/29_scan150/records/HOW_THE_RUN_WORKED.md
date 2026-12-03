# How the run worked: Q29_22_29_150

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q29_22_29_150

Page: cote 29, scan 150. Written by tools/done.py from out/progress.log, 2026-12-03 20:49:43 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| SKELETON | 4 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:37:13 UTC  PLACES  places=6 pictures=4 his=0 placed_by_map=7
2026-12-03 20:37:28 UTC  CROP  P01 P01_c01.jpg scan_box=190,156,288,239 size=700x593
2026-12-03 20:37:28 UTC  CROP  P02 P02_c01.jpg scan_box=582,325,671,405 size=700x629 on=G01
2026-12-03 20:37:28 UTC  CROP  P03 P03_c01.jpg scan_box=643,1733,888,1798 size=700x186 on=G04
2026-12-03 20:37:28 UTC  CROP  P04 P04_c01.jpg scan_box=1121,1582,1390,1643 size=700x159
2026-12-03 20:37:29 UTC  CROP  P05 P05_c01.jpg scan_box=257,1579,512,1646 size=700x184
2026-12-03 20:37:29 UTC  CROP  P06 P06_c01.jpg scan_box=253,1320,536,1434 size=700x282 on=G02
2026-12-03 20:37:29 UTC  CROP  P07 P07_c01.jpg scan_box=957,1248,1175,1344 size=700x308 on=page.jpg
2026-12-03 20:37:38 UTC  CROP  P07 P07_c02.jpg scan_box=1075,1244,1412,1351 size=700x222 on=page.jpg
2026-12-03 20:37:50 UTC  READINGS  places=6 letters=12 seen_sha256=8c36b373006dce93e8e76f3f7440185a4f1585ab64370ef0073181d6b22bbcf0
2026-12-03 20:38:15 UTC  APPLY  places=6 changed=0 page_sha256=6c493d53acf30e311e1fffa2a83968a9590135e1b7cd1ab130d0dda27bd3cd0a answers_sha256=64614294a3153de71127ffa089b70df5f43a9b3b8402e988b244580c5e50736c unknown_commands=0
2026-12-03 20:38:15 UTC  DONE  all conditions hold
2026-12-03 20:49:43 UTC  DONE  all conditions hold
```
