# How the run worked: Q156x7_17_156-7_094

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x7_17_156-7_094

Page: cote 156-7, scan 94. Written by tools/done.py from out/progress.log, 2026-12-03 14:45:42 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 4 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 12 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 6 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 14 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 16 |
| changed, without a close-up | 1 |
| kept, on a close-up | 5 |

Changed without a close-up: P02 (none (G01 x0.80)).

## The log

```
2026-12-03 14:35:43 UTC  PLACES  places=20 pictures=3 his=4 placed_by_map=26
2026-12-03 14:37:37 UTC  CROP  P01 P01_c01.jpg scan_box=232,248,557,357 size=700x235
2026-12-03 14:37:37 UTC  CROP  P03 P03_c01.jpg scan_box=1490,261,1666,347 size=700x342
2026-12-03 14:37:37 UTC  CROP  P05 P05_c01.jpg scan_box=1207,419,1313,504 size=700x561
2026-12-03 14:37:37 UTC  CROP  P07 P07_c01.jpg scan_box=624,663,737,738 size=700x465
2026-12-03 14:37:37 UTC  CROP  P08 P08_c01.jpg scan_box=243,750,878,885 size=700x149
2026-12-03 14:37:37 UTC  CROP  P09 P09_c01.jpg scan_box=229,973,631,1104 size=700x228
2026-12-03 14:37:37 UTC  CROP  P10 P10_c01.jpg scan_box=519,1039,887,1184 size=700x276
2026-12-03 14:37:38 UTC  CROP  P10 P10_c02.jpg scan_box=906,1017,1588,1151 size=700x138
2026-12-03 14:37:38 UTC  CROP  P11 P11_c01.jpg scan_box=746,1146,1076,1289 size=700x303
2026-12-03 14:37:38 UTC  CROP  P12 P12_c01.jpg scan_box=401,1262,537,1369 size=700x551
2026-12-03 14:37:38 UTC  CROP  P13 P13_c01.jpg scan_box=668,1387,970,1481 size=700x218
2026-12-03 14:37:38 UTC  CROP  P14 P14_c01.jpg scan_box=255,1467,591,1593 size=700x262
2026-12-03 14:37:38 UTC  CROP  P14 P14_c02.jpg scan_box=952,1323,1647,1454 size=700x132
2026-12-03 14:37:39 UTC  CROP  P17 P17_c01.jpg scan_box=860,1516,960,1631 size=609x700
2026-12-03 14:37:39 UTC  CROP  P18 P18_c01.jpg scan_box=1064,1519,1271,1616 size=700x328
2026-12-03 14:37:39 UTC  CROP  P19 P19_c01.jpg scan_box=703,1657,818,1733 size=700x463
2026-12-03 14:37:39 UTC  CROP  P20 P20_c01.jpg scan_box=1106,1682,1523,1849 size=700x280
2026-12-03 14:37:39 UTC  CROP  P22 P22_c01.jpg scan_box=1149,1858,1585,1966 size=700x173
2026-12-03 14:37:39 UTC  CROP  P23 P23_c01.jpg scan_box=927,1960,1101,2071 size=700x447
2026-12-03 14:37:39 UTC  CROP  P24 P24_c01.jpg scan_box=1175,1982,1284,2052 size=700x450
2026-12-03 14:37:40 UTC  CROP  P26 P26_c01.jpg scan_box=449,2248,594,2324 size=700x367
2026-12-03 14:37:40 UTC  CROP  X01 X01_c01.jpg scan_box=721,423,967,554 size=700x373 on=G01
2026-12-03 14:37:40 UTC  CROP  X02 X02_c01.jpg scan_box=1403,557,1646,696 size=700x400 on=G01
2026-12-03 14:39:34 UTC  READINGS  places=20 letters=36 seen_sha256=29beee75ef6a4ec4c8215a7291aa72e7e53efab89c797d6dd6be39519f47ead3
2026-12-03 14:45:42 UTC  APPLY  places=20 changed=17 page_sha256=3b73f345a614ef0db5cf179033546afa7df75de4e94522f91b74ee5c4dfe7207 answers_sha256=d214831ac7be1bd500bfe618d495e7133ac10e9047b68b5b53393420010740f3 unknown_commands=0
2026-12-03 14:45:42 UTC  DONE  all conditions hold
```
