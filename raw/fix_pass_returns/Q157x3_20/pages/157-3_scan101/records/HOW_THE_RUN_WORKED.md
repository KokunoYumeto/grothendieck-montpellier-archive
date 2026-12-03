# How the run worked: Q157x3_20_157-3_101

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_20_157-3_101

Page: cote 157-3, scan 101. Written by tools/done.py from out/progress.log, 2026-12-03 15:55:12 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 6 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:49:21 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=15
2026-12-03 15:50:27 UTC  CROP  P01 P01_c01.jpg scan_box=495,184,761,395 size=700x555
2026-12-03 15:50:27 UTC  CROP  P02 P02_c01.jpg scan_box=708,414,1179,516 size=700x152
2026-12-03 15:50:28 UTC  CROP  P05 P05_c01.jpg scan_box=672,634,944,749 size=700x296
2026-12-03 15:50:28 UTC  CROP  P05 P05_c02.jpg scan_box=1418,600,1663,727 size=700x363
2026-12-03 15:50:28 UTC  CROP  P07 P07_c01.jpg scan_box=571,1098,995,1197 size=700x163
2026-12-03 15:50:28 UTC  CROP  P07 P07_c02.jpg scan_box=1062,1022,1549,1135 size=700x162
2026-12-03 15:50:29 UTC  CROP  P08 P08_c01.jpg scan_box=400,1222,635,1316 size=700x280
2026-12-03 15:50:29 UTC  CROP  P09 P09_c01.jpg scan_box=1028,1152,1146,1244 size=700x546
2026-12-03 15:50:29 UTC  CROP  P10 P10_c01.jpg scan_box=654,1293,773,1379 size=700x506
2026-12-03 15:50:30 UTC  CROP  P12 P12_c01.jpg scan_box=1198,1484,1638,1628 size=700x229 on=G04
2026-12-03 15:51:46 UTC  READINGS  places=8 letters=8 seen_sha256=71e10c8ffb91b1d7ebb9a4055a2f5ec314792d69b0d0c579ea2c77b3a37136fa
2026-12-03 15:53:35 UTC  CROP  P09 P09_c02.jpg scan_box=1026,1141,1385,1256 size=700x224
2026-12-03 15:53:35 UTC  CROP  P12 P12_c02.jpg scan_box=1261,1505,1340,1614 size=507x700 on=G04
2026-12-03 15:54:55 UTC  APPLY  places=8 changed=8 page_sha256=5f66992d6e295a39b3e5dea58786396973711e99fab7b2a0290bad871a3e0744 answers_sha256=35549efbdd27ebead2c38babcebbc467ae31a9885ef6aecac04c20adbd52070a unknown_commands=0
2026-12-03 15:54:55 UTC  DONE  all conditions hold
2026-12-03 15:55:12 UTC  DONE  all conditions hold
```
