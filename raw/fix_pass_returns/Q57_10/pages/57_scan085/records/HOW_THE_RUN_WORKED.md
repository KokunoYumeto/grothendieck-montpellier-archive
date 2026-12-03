# How the run worked: Q57_10_57_085

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_10_57_085

Page: cote 57, scan 85. Written by tools/done.py from out/progress.log, 2026-12-03 15:27:41 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 2 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 6 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 4 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:09:07 UTC  PLACES  places=10 pictures=6 his=0 placed_by_map=18
2026-12-03 15:10:16 UTC  CROP  P03 P03_c01.jpg scan_box=462,155,551,240 size=700x669
2026-12-03 15:10:16 UTC  CROP  P05 P05_c01.jpg scan_box=1507,111,1668,216 size=700x457
2026-12-03 15:10:17 UTC  CROP  P06 P06_c01.jpg scan_box=479,292,720,366 size=700x215
2026-12-03 15:10:17 UTC  CROP  P06 P06_c02.jpg scan_box=453,357,561,432 size=700x486
2026-12-03 15:10:17 UTC  CROP  P07 P07_c01.jpg scan_box=237,558,528,651 size=700x224
2026-12-03 15:10:17 UTC  CROP  P08 P08_c01.jpg scan_box=0,664,593,839 size=700x207 on=page.jpg
2026-12-03 15:10:18 UTC  CROP  P08 P08_c02.jpg scan_box=370,734,576,833 size=700x336
2026-12-03 15:10:18 UTC  CROP  P09 P09_c01.jpg scan_box=1184,840,1341,919 size=700x352
2026-12-03 15:10:18 UTC  CROP  P10 P10_c01.jpg scan_box=409,965,587,1145 size=692x700
2026-12-03 15:10:18 UTC  CROP  P10 P10_c02.jpg scan_box=661,963,787,1063 size=700x556
2026-12-03 15:10:18 UTC  CROP  P14 P14_c01.jpg scan_box=356,1499,534,1605 size=700x417
2026-12-03 15:10:19 UTC  CROP  P14 P14_c02.jpg scan_box=678,1629,819,1748 size=700x591
2026-12-03 15:12:06 UTC  READINGS  places=10 letters=20 seen_sha256=1e209dfa4d9450bf24a1c326c1240958c0964a13b28474135b282ce479948ff9
2026-12-03 15:13:33 UTC  CROP  P14 P14_c03.jpg scan_box=836,1495,1245,1592 size=700x166
2026-12-03 15:13:33 UTC  CROP  P12 P12_c01.jpg scan_box=383,1355,697,1439 size=700x187
2026-12-03 15:14:48 UTC  APPLY  places=10 changed=5 page_sha256=5bed2a55abe064143d6480051a887a8b33a53c351ae8a4114cf4bdbe1aa55d35 answers_sha256=d34e9b84656267d6197595c47aa0177574e4d4ffa0cc71562400cf72218ae447 unknown_commands=0
2026-12-03 15:14:48 UTC  DONE  all conditions hold
2026-12-03 15:27:41 UTC  DONE  all conditions hold
```
