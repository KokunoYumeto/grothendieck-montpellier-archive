# How the run worked: Q157x3_25_157-3_123

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_25_157-3_123

Page: cote 157-3, scan 123. Written by tools/done.py from out/progress.log, 2026-12-03 17:07:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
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
| INK | 1 |
| SENSE | 3 |
| SKELETON | 3 |

| confidence | places |
|---|---|
| high | 2 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:02:21 UTC  PLACES  places=7 pictures=3 his=0 placed_by_map=17
2026-12-03 17:03:06 UTC  CROP  P02 P02_c01.jpg scan_box=306,675,416,769 size=700x598
2026-12-03 17:03:06 UTC  CROP  P06 P06_c01.jpg scan_box=514,1127,728,1191 size=700x209
2026-12-03 17:03:06 UTC  CROP  P07 P07_c01.jpg scan_box=813,1079,1039,1163 size=700x260
2026-12-03 17:03:06 UTC  CROP  P08 P08_c01.jpg scan_box=534,1183,656,1268 size=700x488
2026-12-03 17:03:07 UTC  CROP  P09 P09_c01.jpg scan_box=1453,1139,1553,1208 size=700x483
2026-12-03 17:03:07 UTC  CROP  P12 P12_c01.jpg scan_box=497,1280,697,1351 size=700x248
2026-12-03 17:03:07 UTC  CROP  P16 P16_c01.jpg scan_box=775,2050,902,2121 size=700x391
2026-12-03 17:04:16 UTC  READINGS  places=7 letters=7 seen_sha256=ada78cc2735d977c4d9da58602072b33c359ec3314dcc5b4706afc2570ba3801
2026-12-03 17:05:48 UTC  CROP  X01 X01_c01.jpg scan_box=636,83,868,191 size=700x326 on=page.jpg
2026-12-03 17:05:48 UTC  CROP  X02 X02_c01.jpg scan_box=350,191,557,299 size=700x365 on=page.jpg
2026-12-03 17:07:08 UTC  APPLY  places=7 changed=6 page_sha256=6fe390e6e3e79c43eb4ccf36957da16e16eb1c1651d020ee1b8bb2dfd612b815 answers_sha256=0c01aba218dfe8cfdad3a6940abe4f28dedab5d0dacc4b3382f129f4e8ffc19a unknown_commands=0
2026-12-03 17:07:08 UTC  DONE  all conditions hold
```
