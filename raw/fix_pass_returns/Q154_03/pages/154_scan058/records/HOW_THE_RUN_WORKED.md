# How the run worked: Q154_03_154_058

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q154_03_154_058

Page: cote 154, scan 58. Written by tools/done.py from out/progress.log, 2026-12-03 08:48:03 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 5 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 1 |
| open | 3 |

| decided by | places |
|---|---|
| PAGE | 3 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 2 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:33:54 UTC  PLACES  places=5 pictures=1 his=0 placed_by_map=1
2026-12-03 08:35:06 UTC  CROP  P01 P01_c01.jpg scan_box=161,1830,1498,2205 size=700x196 on=G01
2026-12-03 08:35:06 UTC  CROP  P01 P01_c02.jpg scan_box=2148,1526,2928,1981 size=700x408 on=G01
2026-12-03 08:35:06 UTC  CROP  P02 P02_c01.jpg scan_box=1071,244,1571,614 size=700x518 on=G01
2026-12-03 08:35:06 UTC  CROP  P03 P03_c01.jpg scan_box=1346,1207,1785,1790 size=527x700 on=G01
2026-12-03 08:35:06 UTC  CROP  P04 P04_c01.jpg scan_box=1372,1631,1660,2043 size=489x700 on=G01
2026-12-03 08:36:40 UTC  READINGS  places=5 letters=8 seen_sha256=f076ed58a5e9463ad83a037e33fc25a260445261977e7e75dd84f4ad7b001c65
2026-12-03 08:37:39 UTC  CROP  P01 P01_c03.jpg scan_box=129,59,1151,367 size=700x211 on=G01
2026-12-03 08:37:39 UTC  CROP  P01 P01_c04.jpg scan_box=127,929,1463,1523 size=700x311 on=G01
2026-12-03 08:40:54 UTC  APPLY  places=5 changed=4 page_sha256=48f5081fb02f8d0c9d152f3e7772e7e223ceec2cd560919fa43644866ed62890 answers_sha256=94bb4d897969c745e797be4f2c2ce67b68bf2c81fe5a6b71feedc19dba2d0366 unknown_commands=0
2026-12-03 08:40:54 UTC  DONE  all conditions hold
2026-12-03 08:48:03 UTC  APPLY  places=5 changed=4 page_sha256=3d9bb0bb4577fef7705de511d0e8bcf47ac03dab877d5d77167139fa6f86f4f7 answers_sha256=93b662ad7cfd33dbc41704f843279e4ae0dd96442a8c9159462c6ea4b2c965ac unknown_commands=0
2026-12-03 08:48:03 UTC  DONE  all conditions hold
```
