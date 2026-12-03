# How the run worked: Q14_16_14_117

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q14_16_14_117

Page: cote 14, scan 117. Written by tools/done.py from out/progress.log, 2026-12-03 08:47:09 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 2 |

| decided by | places |
|---|---|
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 7 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:40:59 UTC  PLACES  places=7 pictures=3 his=0 placed_by_map=7
2026-12-03 08:41:52 UTC  CROP  P01 P01_c01.jpg scan_box=262,188,429,330 size=700x595
2026-12-03 08:41:52 UTC  CROP  P02 P02_c01.jpg scan_box=169,375,434,556 size=700x478
2026-12-03 08:41:53 UTC  CROP  P02 P02_c02.jpg scan_box=311,598,646,672 size=700x155
2026-12-03 08:41:53 UTC  CROP  P03 P03_c01.jpg scan_box=313,729,664,811 size=700x164
2026-12-03 08:41:53 UTC  CROP  P03 P03_c02.jpg scan_box=676,725,1162,812 size=700x125
2026-12-03 08:41:53 UTC  CROP  P04 P04_c01.jpg scan_box=303,889,475,1024 size=700x549
2026-12-03 08:41:53 UTC  CROP  P04 P04_c02.jpg scan_box=968,859,1171,1002 size=700x493
2026-12-03 08:41:53 UTC  CROP  P05 P05_c01.jpg scan_box=425,1100,839,1173 size=700x123
2026-12-03 08:41:54 UTC  CROP  P06 P06_c01.jpg scan_box=840,1095,991,1175 size=700x371
2026-12-03 08:41:54 UTC  CROP  P08 P08_c01.jpg scan_box=1327,228,1675,352 size=700x249 on=G02
2026-12-03 08:41:54 UTC  CROP  X01 X01_c01.jpg scan_box=1336,1151,1499,1223 size=700x309 on=G03
2026-12-03 08:42:33 UTC  CROP  P08 P08_c02.jpg scan_box=22,22,118,126 size=646x700 on=page.jpg
2026-12-03 08:43:20 UTC  READINGS  places=7 letters=14 seen_sha256=0e1906e8f490d1adef78fc225642786f6a59aa569c676f8ec787202747a4aca4
2026-12-03 08:44:44 UTC  CROP  P05 P05_c02.jpg scan_box=424,1107,584,1170 size=700x276
2026-12-03 08:46:37 UTC  APPLY  places=7 changed=3 page_sha256=9aca5202345f8b0160727f78342da5ea5c45278f702741bf2030e4bcf9a92c5f answers_sha256=d3b1977117ab68d8678201c7b88144b80898cd338250880daa7e83a3633f04b3 unknown_commands=0
2026-12-03 08:46:37 UTC  DONE  all conditions hold
2026-12-03 08:47:09 UTC  DONE  all conditions hold
```
