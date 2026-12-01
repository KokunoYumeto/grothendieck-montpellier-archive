# How the run worked: FIXA07_43_023

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA07_43_023

Page: cote 43, scan 23. Written by tools/done.py from out/progress.log, 2026-12-01 10:58:15 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 5 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 3 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 3 |
| medium | 7 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 10:33:58 UTC  PLACES  places=10 pictures=4 his=0 placed_by_map=0
2026-12-01 10:34:20 UTC  CROP  P01 P01_c01.jpg scan_box=1040,41,1387,129 size=700x178 on=page.jpg
2026-12-01 10:34:21 UTC  CROP  P02 P02_c01.jpg scan_box=255,172,335,264 size=609x700
2026-12-01 10:34:22 UTC  CROP  P03 P03_c01.jpg scan_box=427,135,631,221 size=700x295
2026-12-01 10:34:23 UTC  CROP  P04 P04_c01.jpg scan_box=765,190,982,257 size=700x216
2026-12-01 10:34:24 UTC  CROP  P05 P05_c01.jpg scan_box=1025,185,1342,268 size=700x183
2026-12-01 10:34:35 UTC  CROP  P06 P06_c01.jpg scan_box=338,608,608,698 size=700x233
2026-12-01 10:34:36 UTC  CROP  P07 P07_c01.jpg scan_box=217,916,541,1069 size=700x331 on=page.jpg
2026-12-01 10:34:37 UTC  CROP  P08 P08_c01.jpg scan_box=183,1104,312,1222 size=700x640 on=G03
2026-12-01 10:34:38 UTC  CROP  P08 P08_c02.jpg scan_box=515,1106,687,1225 size=700x484 on=G03
2026-12-01 10:34:39 UTC  CROP  P09 P09_c01.jpg scan_box=140,1293,712,1632 size=700x415 on=page.jpg
2026-12-01 10:34:48 UTC  CROP  P09 P09_c02.jpg scan_box=662,1323,975,1544 size=700x494 on=page.jpg
2026-12-01 10:34:49 UTC  CROP  P09 P09_c03.jpg scan_box=1013,1312,1364,1563 size=700x501 on=page.jpg
2026-12-01 10:34:50 UTC  CROP  P09 P09_c04.jpg scan_box=213,1605,701,1761 size=700x224 on=page.jpg
2026-12-01 10:34:51 UTC  CROP  P09 P09_c05.jpg scan_box=712,1601,979,1837 size=700x619 on=page.jpg
2026-12-01 10:34:52 UTC  CROP  P09 P09_c06.jpg scan_box=1024,1601,1470,1875 size=700x430 on=page.jpg
2026-12-01 10:35:05 UTC  CROP  P10 P10_c01.jpg scan_box=777,1938,947,2048 size=700x453
2026-12-01 10:35:06 UTC  CROP  P10 P10_c02.jpg scan_box=1153,1938,1314,2047 size=700x474
2026-12-01 10:35:07 UTC  CROP  P07 P07_c02.jpg scan_box=171,753,484,921 size=700x376 on=page.jpg
2026-12-01 10:35:08 UTC  CROP  P05 P05_c02.jpg scan_box=80,426,293,620 size=700x638 on=page.jpg
2026-12-01 10:35:36 UTC  READINGS  places=10 letters=19 seen_sha256=52535300d87f4e3d95b97937fe6dba27cdfe7d005fddb651de8ae1cdc7fe3553
2026-12-01 10:35:55 UTC  CROP  P05 P05_c03.jpg scan_box=957,188,1351,265 size=700x137
2026-12-01 10:35:56 UTC  CROP  P04 P04_c02.jpg scan_box=733,175,1117,259 size=700x153
2026-12-01 10:35:57 UTC  CROP  P03 P03_c02.jpg scan_box=437,153,613,199 size=700x183
2026-12-01 10:35:58 UTC  CROP  P09 P09_c07.jpg scan_box=723,1685,975,1833 size=700x411 on=page.jpg
2026-12-01 10:36:44 UTC  APPLY  places=10 changed=7 page_sha256=4e0e7bc6424f6e50a8feacdc4ea1378dd81189123a996ef4bb0ae530b8bf8a0a answers_sha256=1babb118ab4629bf4f7bf47139d8fc0ffe690821c866e2bce285f383f32cc78f unknown_commands=0
2026-12-01 10:36:59 UTC  DONE  all conditions hold
2026-12-01 10:56:56 UTC  DONE  all conditions hold
2026-12-01 10:58:15 UTC  DONE  all conditions hold
```
