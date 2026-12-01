# How the run worked: P70_08_70_096

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P70_08_70_096

Page: cote 70, scan 96. Written by tools/done.py from out/progress.log, 2026-12-01 18:35:35 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 6 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 12 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 3.

## The log

```
2026-12-01 18:30:31 UTC  PLACES  places=19 pictures=6 his=0 placed_by_map=18
2026-12-01 18:31:41 UTC  CROP  P01 P01_c01.jpg scan_box=415,70,592,165 size=700x376
2026-12-01 18:31:41 UTC  CROP  P02 P02_c01.jpg scan_box=477,140,783,217 size=700x176
2026-12-01 18:31:42 UTC  CROP  P02 P02_c02.jpg scan_box=786,143,1137,226 size=700x166
2026-12-01 18:31:42 UTC  CROP  P03 P03_c01.jpg scan_box=599,231,717,311 size=700x475
2026-12-01 18:31:42 UTC  CROP  P04 P04_c01.jpg scan_box=1190,239,1320,310 size=700x382
2026-12-01 18:31:43 UTC  CROP  P05 P05_c01.jpg scan_box=735,337,844,414 size=700x494
2026-12-01 18:31:43 UTC  CROP  P06 P06_c01.jpg scan_box=529,521,796,655 size=700x351
2026-12-01 18:31:43 UTC  CROP  P07 P07_c01.jpg scan_box=248,665,421,737 size=700x291
2026-12-01 18:31:44 UTC  CROP  P08 P08_c01.jpg scan_box=821,663,886,719 size=700x603
2026-12-01 18:31:44 UTC  CROP  P09 P09_c01.jpg scan_box=597,762,848,953 size=700x533
2026-12-01 18:31:45 UTC  CROP  P09 P09_c02.jpg scan_box=1043,1011,1378,1115 size=700x217
2026-12-01 18:31:46 UTC  CROP  P10 P10_c01.jpg scan_box=276,1361,365,1423 size=700x488
2026-12-01 18:31:47 UTC  CROP  P11 P11_c01.jpg scan_box=600,1560,864,1629 size=700x183
2026-12-01 18:31:48 UTC  CROP  P12 P12_c01.jpg scan_box=472,1604,594,1685 size=700x465
2026-12-01 18:31:48 UTC  CROP  P13 P13_c01.jpg scan_box=602,1673,785,1726 size=700x203
2026-12-01 18:31:49 UTC  CROP  P14 P14_c01.jpg scan_box=1175,1619,1381,1701 size=700x279
2026-12-01 18:31:49 UTC  CROP  P15 P15_c01.jpg scan_box=1361,1596,1616,1702 size=700x291
2026-12-01 18:31:49 UTC  CROP  P16 P16_c01.jpg scan_box=259,1746,885,1857 size=700x124
2026-12-01 18:31:49 UTC  CROP  P17 P17_c01.jpg scan_box=1226,1834,1371,1943 size=700x526
2026-12-01 18:31:50 UTC  CROP  P17 P17_c02.jpg scan_box=522,1863,825,1949 size=700x199
2026-12-01 18:31:50 UTC  CROP  P18 P18_c01.jpg scan_box=447,1963,1044,2095 size=700x155
2026-12-01 18:31:51 UTC  CROP  P20 P20_c01.jpg scan_box=1517,1854,1665,1959 size=700x497 on=G05
2026-12-01 18:33:01 UTC  READINGS  places=19 letters=35 seen_sha256=73ec904e259a35a82e7779115f341c8c8c7464336206c1e80510142e5dbc425f
2026-12-01 18:34:01 UTC  CROP  P09 P09_c03.jpg scan_box=731,1012,878,1093 size=700x386
2026-12-01 18:35:35 UTC  APPLY  places=19 changed=13 page_sha256=8c29241b810206b623f77bdc8830a0f25dec054d1c4ae128e0811d4b895b4a26 answers_sha256=d551b7843e0b9fa729e994a9d9e04d9048045bb9112d7c3a9de4da4568ee082b unknown_commands=0
2026-12-01 18:35:35 UTC  DONE  all conditions hold
```
