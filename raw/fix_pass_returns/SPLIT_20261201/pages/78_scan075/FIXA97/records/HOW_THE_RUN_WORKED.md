# How the run worked: FIXA97_78_075

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA97_78_075

Page: cote 78, scan 75. Written by tools/done.py from out/progress.log, 2026-12-01 15:43:48 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 4 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 9 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 15:10:33 UTC  PLACES  places=13 pictures=5 his=0 placed_by_map=13
2026-12-01 15:10:52 UTC  CROP  P04 P04_c01.jpg scan_box=238,284,342,390 size=687x700
2026-12-01 15:10:53 UTC  CROP  P06 P06_c01.jpg scan_box=590,462,777,548 size=700x322
2026-12-01 15:10:55 UTC  CROP  P09 P09_c01.jpg scan_box=562,926,879,1008 size=700x181
2026-12-01 15:10:56 UTC  CROP  P10 P10_c01.jpg scan_box=1171,1011,1289,1082 size=700x421
2026-12-01 15:10:56 UTC  CROP  P14 P14_c01.jpg scan_box=1111,1422,1613,1506 size=700x117
2026-12-01 15:10:57 UTC  CROP  P16 P16_c01.jpg scan_box=640,1557,823,1670 size=700x432
2026-12-01 15:10:58 UTC  CROP  P18 P18_c01.jpg scan_box=648,1790,987,1896 size=700x219
2026-12-01 15:11:00 UTC  CROP  P19 P19_c01.jpg scan_box=836,1731,1381,1806 size=700x96
2026-12-01 15:11:00 UTC  CROP  P21 P21_c01.jpg scan_box=572,2137,1037,2242 size=700x158
2026-12-01 15:11:31 UTC  READINGS  places=13 letters=23 seen_sha256=0c97a74feab8cc65908206e2e07aa06c588e84b9088a8cdac437fdc70751547f
2026-12-01 15:11:47 UTC  CROP  P01 P01_c01.jpg scan_box=163,38,468,118 size=700x184
2026-12-01 15:11:48 UTC  CROP  P07 P07_c01.jpg scan_box=871,748,1159,842 size=700x228
2026-12-01 15:11:49 UTC  CROP  P14 P14_c02.jpg scan_box=1301,1423,1625,1517 size=700x203
2026-12-01 15:12:44 UTC  APPLY  places=13 changed=6 page_sha256=0fbff3746b461a611c86d3957b74b471c03be2784dafcf4b2a44d18669f0c5c3 answers_sha256=00409dc4d0aee5391ba72cd08d2b483fdd1a2723b295303f0e27f37e9989d267 unknown_commands=0
2026-12-01 15:12:47 UTC  DONE  all conditions hold
2026-12-01 15:43:48 UTC  DONE  all conditions hold
```
