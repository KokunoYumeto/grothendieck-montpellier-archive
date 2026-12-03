# How the run worked: Q157x2_69_157-2_346

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_69_157-2_346

Page: cote 157-2, scan 346. Written by tools/done.py from out/progress.log, 2026-12-03 15:59:44 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 4 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:44:01 UTC  PLACES  places=10 pictures=5 his=0 placed_by_map=34
2026-12-03 15:45:28 UTC  CROP  P07 P07_c01.jpg scan_box=1015,380,1099,484 size=565x700
2026-12-03 15:45:28 UTC  CROP  P08 P08_c01.jpg scan_box=773,472,988,543 size=700x231
2026-12-03 15:45:29 UTC  CROP  P09 P09_c01.jpg scan_box=424,544,676,678 size=700x372
2026-12-03 15:45:30 UTC  CROP  P09 P09_c02.jpg scan_box=425,693,703,776 size=700x209
2026-12-03 15:45:30 UTC  CROP  P13 P13_c01.jpg scan_box=1047,863,1156,934 size=700x456
2026-12-03 15:45:30 UTC  CROP  P16 P16_c01.jpg scan_box=1150,955,1258,1038 size=700x538
2026-12-03 15:45:31 UTC  CROP  P26 P26_c01.jpg scan_box=1009,1404,1067,1467 size=644x700
2026-12-03 15:45:31 UTC  CROP  P27 P27_c01.jpg scan_box=784,1512,1111,1620 size=700x231
2026-12-03 15:45:31 UTC  CROP  P29 P29_c01.jpg scan_box=736,1774,870,1894 size=700x627
2026-12-03 15:45:31 UTC  CROP  P29 P29_c02.jpg scan_box=854,1779,1046,1883 size=700x379
2026-12-03 15:45:32 UTC  CROP  P30 P30_c01.jpg scan_box=736,1885,1059,1988 size=700x223
2026-12-03 15:45:32 UTC  CROP  P31 P31_c01.jpg scan_box=1086,1948,1291,2049 size=700x345
2026-12-03 15:45:32 UTC  CROP  P31 P31_c02.jpg scan_box=1252,1943,1650,2109 size=700x292
2026-12-03 15:48:02 UTC  READINGS  places=10 letters=10 seen_sha256=08b9b9d574e517a6b3ed1f7bc1e571c46d5f43b570ae5b46ec4f2e4214783ca2
2026-12-03 15:49:34 UTC  CROP  P30 P30_c02.jpg scan_box=827,1894,925,1944 size=700x357
2026-12-03 15:49:34 UTC  CROP  P19 P19_c01.jpg scan_box=900,1059,1015,1143 size=700x511 on=G03
2026-12-03 15:49:35 UTC  CROP  X01 X01_c01.jpg scan_box=559,972,640,1036 size=700x553 on=G03
2026-12-03 15:49:35 UTC  CROP  X02 X02_c01.jpg scan_box=1164,1068,1252,1135 size=700x533 on=G03
2026-12-03 15:51:26 UTC  APPLY  places=10 changed=9 page_sha256=7d94ed932a555d3bafe9f3c058903946b8e6c7b5d7823dd05d4c612a5b21f9a1 answers_sha256=ad7ae08088858670406b2b0fd1d4259c4732a7584d8c918d784673e66c04119c unknown_commands=0
2026-12-03 15:51:26 UTC  DONE  all conditions hold
2026-12-03 15:58:49 UTC  APPLY  places=10 changed=9 page_sha256=86b9d3d74099d7bc6bed95c06a45a69c4c062e9eb12d950d4df230193fe544ac answers_sha256=42dcf6b148357797af8fdc26443811c4f9c901e6d4707d0a94e8612ff9b68d17 unknown_commands=0
2026-12-03 15:58:49 UTC  DONE  all conditions hold
2026-12-03 15:59:44 UTC  DONE  all conditions hold
```
