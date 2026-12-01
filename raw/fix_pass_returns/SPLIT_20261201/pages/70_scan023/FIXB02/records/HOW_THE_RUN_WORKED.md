# How the run worked: FIXB02_70_023

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXB02_70_023

Page: cote 70, scan 23. Written by tools/done.py from out/progress.log, 2026-12-01 15:38:35 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 1 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 15:34:39 UTC  PLACES  places=7 pictures=4 his=0 placed_by_map=6
2026-12-01 15:35:04 UTC  CROP  P01 P01_c01.jpg scan_box=163,39,586,143 size=700x172
2026-12-01 15:35:04 UTC  CROP  P01 P01_c02.jpg scan_box=606,52,1176,190 size=700x169
2026-12-01 15:35:04 UTC  CROP  P01 P01_c03.jpg scan_box=1102,51,1594,174 size=700x175
2026-12-01 15:35:04 UTC  CROP  P02 P02_c01.jpg scan_box=175,182,500,297 size=700x248
2026-12-01 15:35:04 UTC  CROP  P02 P02_c02.jpg scan_box=419,218,831,300 size=700x139
2026-12-01 15:35:04 UTC  CROP  P03 P03_c01.jpg scan_box=160,297,599,385 size=700x140
2026-12-01 15:35:05 UTC  CROP  P03 P03_c02.jpg scan_box=600,295,1204,412 size=700x136
2026-12-01 15:35:05 UTC  CROP  P03 P03_c03.jpg scan_box=1222,310,1629,411 size=700x174
2026-12-01 15:35:05 UTC  CROP  P03 P03_c04.jpg scan_box=618,501,1181,610 size=700x136
2026-12-01 15:35:05 UTC  CROP  P03 P03_c05.jpg scan_box=1185,498,1605,597 size=700x165
2026-12-01 15:35:05 UTC  CROP  P04 P04_c01.jpg scan_box=146,686,882,782 size=700x91
2026-12-01 15:35:05 UTC  CROP  P04 P04_c02.jpg scan_box=849,683,1656,777 size=700x82
2026-12-01 15:35:05 UTC  CROP  P04 P04_c03.jpg scan_box=559,782,1362,872 size=700x78
2026-12-01 15:35:05 UTC  CROP  P04 P04_c04.jpg scan_box=1272,777,1672,1001 size=700x392
2026-12-01 15:35:05 UTC  CROP  P05 P05_c01.jpg scan_box=300,1038,1053,1169 size=700x122
2026-12-01 15:35:05 UTC  CROP  P05 P05_c02.jpg scan_box=980,1032,1670,1174 size=700x144
2026-12-01 15:35:05 UTC  CROP  P05 P05_c03.jpg scan_box=654,1174,1419,1287 size=700x103
2026-12-01 15:35:05 UTC  CROP  P06 P06_c01.jpg scan_box=266,1349,773,1446 size=700x134
2026-12-01 15:35:05 UTC  CROP  P06 P06_c02.jpg scan_box=745,1337,1412,1442 size=700x110
2026-12-01 15:35:05 UTC  CROP  P06 P06_c03.jpg scan_box=385,1494,518,1567 size=700x384
2026-12-01 15:35:05 UTC  CROP  P07 P07_c01.jpg scan_box=1125,195,1560,435 size=700x386 on=page.jpg
2026-12-01 15:36:12 UTC  READINGS  places=7 letters=13 seen_sha256=ed22390142caf6b3c450e9dca49b19bf41047b978c827e2ad74c5e5ad059d5b7
2026-12-01 15:38:19 UTC  APPLY  places=7 changed=6 page_sha256=381e7bde896c4fdcbf2db273e1bb903709d975d1c545569f053c13c59b39523b answers_sha256=8bb13ebb8c7193f88fd87684cd68a152e56d582a894375296564ac6242f8aa5a unknown_commands=0
2026-12-01 15:38:20 UTC  DONE  all conditions hold
2026-12-01 15:38:35 UTC  DONE  all conditions hold
```
