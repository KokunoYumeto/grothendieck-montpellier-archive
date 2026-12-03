# How the run worked: Q156x7_13_156-7_073

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x7_13_156-7_073

Page: cote 156-7, scan 73. Written by tools/done.py from out/progress.log, 2026-12-03 12:05:21 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 12 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 4 |
| SENSE | 3 |
| SKELETON | 7 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 12 |
| low | 1 |
| medium | 8 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 18 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:00:38 UTC  PLACES  places=21 pictures=5 his=0 placed_by_map=25
2026-12-03 12:01:37 UTC  CROP  P01 P01_c01.jpg scan_box=934,61,1405,138 size=700x114
2026-12-03 12:01:37 UTC  CROP  P02 P02_c01.jpg scan_box=1418,64,1658,132 size=700x198
2026-12-03 12:01:37 UTC  CROP  P02 P02_c02.jpg scan_box=265,160,380,221 size=700x371
2026-12-03 12:01:37 UTC  CROP  P03 P03_c01.jpg scan_box=933,115,1088,186 size=700x321
2026-12-03 12:01:37 UTC  CROP  P05 P05_c01.jpg scan_box=355,231,578,327 size=700x301
2026-12-03 12:01:37 UTC  CROP  P06 P06_c01.jpg scan_box=856,225,1044,306 size=700x302
2026-12-03 12:01:37 UTC  CROP  P07 P07_c01.jpg scan_box=294,357,615,424 size=700x146
2026-12-03 12:01:38 UTC  CROP  P09 P09_c01.jpg scan_box=1498,311,1629,384 size=700x390
2026-12-03 12:01:38 UTC  CROP  P10 P10_c01.jpg scan_box=573,543,944,650 size=700x202
2026-12-03 12:01:38 UTC  CROP  P12 P12_c01.jpg scan_box=287,864,383,960 size=700x700
2026-12-03 12:01:38 UTC  CROP  P13 P13_c01.jpg scan_box=507,864,806,956 size=700x215
2026-12-03 12:01:38 UTC  CROP  P15 P15_c01.jpg scan_box=895,938,1429,1041 size=700x135 on=G03
2026-12-03 12:01:38 UTC  CROP  P16 P16_c01.jpg scan_box=1090,1049,1276,1128 size=700x297
2026-12-03 12:01:38 UTC  CROP  P18 P18_c01.jpg scan_box=310,1308,633,1413 size=700x228
2026-12-03 12:01:39 UTC  CROP  P19 P19_c01.jpg scan_box=417,1418,586,1494 size=700x315 on=G04
2026-12-03 12:01:39 UTC  CROP  P21 P21_c01.jpg scan_box=1114,1319,1294,1425 size=700x412
2026-12-03 12:01:39 UTC  CROP  P22 P22_c01.jpg scan_box=311,1613,496,1689 size=700x288
2026-12-03 12:01:39 UTC  CROP  P23 P23_c01.jpg scan_box=685,1737,940,1837 size=700x275
2026-12-03 12:01:39 UTC  CROP  P24 P24_c01.jpg scan_box=1248,1907,1590,2009 size=700x209
2026-12-03 12:01:40 UTC  CROP  P25 P25_c01.jpg scan_box=1303,2091,1525,2169 size=700x246
2026-12-03 12:02:48 UTC  READINGS  places=21 letters=36 seen_sha256=3bdd4c38dfb5be6b4b845570d00e17cd37d041aec3497d50c4be4c7fa71ae14d
2026-12-03 12:03:46 UTC  CROP  P01 P01_c02.jpg scan_box=1171,61,1405,126 size=700x194
2026-12-03 12:03:46 UTC  CROP  X01 X01_c01.jpg scan_box=961,69,1169,130 size=700x205 on=G01
2026-12-03 12:03:46 UTC  CROP  P14 P14_c01.jpg scan_box=305,965,482,1055 size=700x356 on=G03
2026-12-03 12:03:46 UTC  CROP  P04 P04_c01.jpg scan_box=1433,123,1663,204 size=700x247
2026-12-03 12:05:21 UTC  APPLY  places=21 changed=18 page_sha256=ca46ff287fa1e4bdba743a6c499b93b4c953f186a3e0634fe67bc32bea2793b0 answers_sha256=fb8ed136208b6d076858eea00e05fbb543a6c41890de4800f6ef73256990e992 unknown_commands=0
2026-12-03 12:05:21 UTC  DONE  all conditions hold
```
