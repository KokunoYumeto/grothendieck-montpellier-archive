# How the run worked: Q157x4_04_157-4_021

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_04_157-4_021

Page: cote 157-4, scan 21. Written by tools/done.py from out/progress.log, 2026-12-03 16:04:47 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 5 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 3 |
| low | 3 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| changed, without a close-up | 1 |
| kept, on a close-up | 2 |

Changed without a close-up: P01 (none (G01 x0.75)).

## The log

```
2026-12-03 15:53:26 UTC  PLACES  places=11 pictures=5 his=0 placed_by_map=26
2026-12-03 15:55:34 UTC  CROP  P06 P06_c01.jpg scan_box=418,259,992,379 size=700x146
2026-12-03 15:55:34 UTC  CROP  P06 P06_c02.jpg scan_box=1077,255,1593,376 size=700x164
2026-12-03 15:55:34 UTC  CROP  P10 P10_c01.jpg scan_box=356,650,611,758 size=700x296
2026-12-03 15:55:34 UTC  CROP  P13 P13_c01.jpg scan_box=547,754,742,853 size=700x355
2026-12-03 15:55:34 UTC  CROP  P15 P15_c01.jpg scan_box=1180,817,1267,897 size=700x644
2026-12-03 15:55:35 UTC  CROP  P16 P16_c01.jpg scan_box=571,911,797,1031 size=700x372
2026-12-03 15:55:35 UTC  CROP  P17 P17_c01.jpg scan_box=675,1016,1050,1151 size=700x252
2026-12-03 15:55:35 UTC  CROP  P17 P17_c02.jpg scan_box=1263,980,1589,1100 size=700x258
2026-12-03 15:55:36 UTC  CROP  P19 P19_c01.jpg scan_box=1283,1112,1678,1304 size=700x340 on=page.jpg
2026-12-03 15:55:36 UTC  CROP  P24 P24_c01.jpg scan_box=565,1891,1168,1972 size=700x94
2026-12-03 15:55:36 UTC  CROP  P25 P25_c01.jpg scan_box=579,1931,1131,2056 size=700x159
2026-12-03 15:55:36 UTC  CROP  P26 P26_c01.jpg scan_box=310,2034,1023,2263 size=700x225
2026-12-03 15:55:36 UTC  CROP  P26 P26_c02.jpg scan_box=1006,1981,1663,2225 size=700x260
2026-12-03 15:57:20 UTC  READINGS  places=11 letters=11 seen_sha256=61e0b61aa78b4c3287dc15fdc933ed5985729b8f8c64d8d5048faa0689766230
2026-12-03 16:00:32 UTC  CROP  X01 X01_c01.jpg scan_box=1289,762,1639,876 size=700x228 on=G02
2026-12-03 16:00:32 UTC  CROP  P20 P20_c01.jpg scan_box=284,1343,381,1467 size=548x700 on=G03
2026-12-03 16:00:33 UTC  CROP  P23 P23_c01.jpg scan_box=1037,1807,1152,1900 size=700x566 on=G05
2026-12-03 16:04:03 UTC  APPLY  places=11 changed=10 page_sha256=f35e6363238c7024e7a3ff3b90615d72b5eb51e4e094018417d6694e95055996 answers_sha256=88e44d9131d133bb047ac8de84465df255249b60396704f0d990adeffbc59d3b unknown_commands=0
2026-12-03 16:04:03 UTC  DONE  all conditions hold
2026-12-03 16:04:47 UTC  DONE  all conditions hold
```
