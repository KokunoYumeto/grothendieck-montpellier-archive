# How the run worked: Q157x1_11_157-1_056

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_11_157-1_056

Page: cote 157-1, scan 56. Written by tools/done.py from out/progress.log, 2026-12-03 15:53:48 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 1 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 7 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 8 |
| SKELETON | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 5 |
| low | 5 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:36:41 UTC  PLACES  places=15 pictures=5 his=0 placed_by_map=33
2026-12-03 15:38:14 UTC  CROP  P01 P01_c01.jpg scan_box=472,104,633,184 size=700x348
2026-12-03 15:38:14 UTC  CROP  P05 P05_c01.jpg scan_box=1504,114,1666,204 size=700x389
2026-12-03 15:38:15 UTC  CROP  P06 P06_c01.jpg scan_box=1006,261,1143,352 size=700x465
2026-12-03 15:38:15 UTC  CROP  P07 P07_c01.jpg scan_box=332,362,572,441 size=700x230
2026-12-03 15:38:16 UTC  CROP  P11 P11_c01.jpg scan_box=381,589,489,665 size=700x493
2026-12-03 15:38:17 UTC  CROP  P12 P12_c01.jpg scan_box=548,592,787,644 size=700x152
2026-12-03 15:38:17 UTC  CROP  P13 P13_c01.jpg scan_box=857,662,969,740 size=700x488
2026-12-03 15:38:17 UTC  CROP  P15 P15_c01.jpg scan_box=279,940,371,1040 size=644x700
2026-12-03 15:38:18 UTC  CROP  P20 P20_c01.jpg scan_box=142,1304,257,1421 size=688x700
2026-12-03 15:38:18 UTC  CROP  P21 P21_c01.jpg scan_box=384,1335,503,1411 size=700x447
2026-12-03 15:38:18 UTC  CROP  P22 P22_c01.jpg scan_box=153,1412,342,1525 size=700x419
2026-12-03 15:38:19 UTC  CROP  P26 P26_c01.jpg scan_box=580,1849,751,1959 size=700x450
2026-12-03 15:38:19 UTC  CROP  P28 P28_c01.jpg scan_box=502,2094,659,2205 size=700x495
2026-12-03 15:38:19 UTC  CROP  P28 P28_c02.jpg scan_box=828,2081,913,2188 size=556x700
2026-12-03 15:38:20 UTC  CROP  P32 P32_c01.jpg scan_box=600,2296,868,2363 size=700x175
2026-12-03 15:38:20 UTC  CROP  P34 P34_c01.jpg scan_box=7,403,223,842 size=344x700 on=page.jpg
2026-12-03 15:38:21 UTC  CROP  P34 P34_c02.jpg scan_box=7,35,223,451 size=363x700 on=page.jpg
2026-12-03 15:41:31 UTC  READINGS  places=15 letters=15 seen_sha256=249a5e0f9c1ab5914f0c0f97f942f02653bdecedcd2524a1a3988bdbd43580e0
2026-12-03 15:44:49 UTC  CROP  X01 X01_c01.jpg scan_box=593,195,690,278 size=700x599 on=G01
2026-12-03 15:44:49 UTC  CROP  X02 X02_c01.jpg scan_box=521,2296,616,2363 size=700x494 on=G05
2026-12-03 15:44:49 UTC  CROP-REFUSED  P29 used=19 cap=19
2026-12-03 15:49:55 UTC  APPLY  places=15 changed=13 page_sha256=96ad6059968a9e492d4adf3a0e645afcb3855e009d07fe4d96202863f8bcbc88 answers_sha256=a233b803b05673f93903b8aea667bf4b3db74ea94505839bad4747cb436af812 unknown_commands=0
2026-12-03 15:49:55 UTC  DONE  all conditions hold
2026-12-03 15:53:48 UTC  DONE  all conditions hold
```
