# How the run worked: Q133_05_133_037

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q133_05_133_037

Page: cote 133, scan 37. Written by tools/done.py from out/progress.log, 2026-12-02 20:16:57 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 5 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 8 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 20:04:14 UTC  PLACES  places=14 pictures=5 his=0 placed_by_map=14
2026-12-02 20:05:52 UTC  CROP  P01 P01_c01.jpg scan_box=1020,60,1185,112 size=700x221
2026-12-02 20:05:52 UTC  CROP  P02 P02_c01.jpg scan_box=451,164,856,242 size=700x135
2026-12-02 20:05:53 UTC  CROP  P02 P02_c02.jpg scan_box=853,176,1175,363 size=700x407
2026-12-02 20:05:53 UTC  CROP  P03 P03_c01.jpg scan_box=558,395,624,451 size=700x594
2026-12-02 20:05:53 UTC  CROP  P04 P04_c01.jpg scan_box=537,477,889,559 size=700x163
2026-12-02 20:05:53 UTC  CROP  P04 P04_c02.jpg scan_box=901,454,1226,562 size=700x233
2026-12-02 20:05:53 UTC  CROP  P06 P06_c01.jpg scan_box=243,753,656,844 size=700x154
2026-12-02 20:05:53 UTC  CROP  P06 P06_c02.jpg scan_box=654,749,1191,843 size=700x123
2026-12-02 20:05:54 UTC  CROP  P06 P06_c03.jpg scan_box=362,850,757,928 size=700x138
2026-12-02 20:05:54 UTC  CROP  P07 P07_c01.jpg scan_box=1035,866,1200,929 size=700x267
2026-12-02 20:05:54 UTC  CROP  P09 P09_c01.jpg scan_box=856,1014,1401,1075 size=700x78
2026-12-02 20:05:54 UTC  CROP  P11 P11_c01.jpg scan_box=555,1332,930,1419 size=700x162
2026-12-02 20:05:54 UTC  CROP  P12 P12_c01.jpg scan_box=722,1395,1126,1485 size=700x156
2026-12-02 20:05:54 UTC  CROP  P12 P12_c02.jpg scan_box=1077,1387,1501,1471 size=700x139
2026-12-02 20:05:55 UTC  CROP  P13 P13_c01.jpg scan_box=1245,1440,1512,1517 size=700x202
2026-12-02 20:05:55 UTC  CROP  P14 P14_c01.jpg scan_box=70,1760,534,1862 size=700x154
2026-12-02 20:05:55 UTC  CROP  P14 P14_c02.jpg scan_box=398,1633,754,1944 size=700x612
2026-12-02 20:05:55 UTC  CROP  P14 P14_c03.jpg scan_box=600,1581,955,1990 size=608x700
2026-12-02 20:05:55 UTC  CROP  P15 P15_c01.jpg scan_box=1245,324,1514,653 size=572x700 on=page.jpg
2026-12-02 20:07:19 UTC  CROP  P09 P09_c02.jpg scan_box=494,1015,895,1090 size=700x131
2026-12-02 20:07:19 UTC  CROP  X01 X01_c01.jpg scan_box=1212,967,1432,1033 size=700x210 on=G03
2026-12-02 20:07:19 UTC  CROP  X02 X02_c01.jpg scan_box=471,1250,547,1325 size=700x691 on=G04
2026-12-02 20:08:05 UTC  READINGS  places=14 letters=27 seen_sha256=8ad1dad2129cf3f3fdee20134a046f49560febb58940dac8e38beb14b82e6b9e
2026-12-02 20:09:29 UTC  CROP  P16 P16_c01.jpg scan_box=1245,1425,1512,1521 size=700x252 on=G05
2026-12-02 20:09:30 UTC  CROP  P17 P17_c01.jpg scan_box=63,1772,171,1854 size=700x531 on=G05
2026-12-02 20:09:30 UTC  CROP  P13 P13_c02.jpg scan_box=327,1496,963,1608 size=700x123
2026-12-02 20:09:30 UTC  CROP  X03 X03_c01.jpg scan_box=147,99,656,184 size=700x117 on=page.jpg
2026-12-02 20:11:19 UTC  CROP  X04 X04_c01.jpg scan_box=886,1028,1399,1146 size=700x161 on=G03
2026-12-02 20:13:55 UTC  APPLY  places=14 changed=15 page_sha256=8e7d25b1125af4b354a18cbfe4e8cd634fc71ed9946fbea36228b54d222c3273 answers_sha256=fa7bcae779ce46567316d0d811f8c31243bd3eeb37981ab251809676c58e309a unknown_commands=0
2026-12-02 20:13:55 UTC  DONE  all conditions hold
2026-12-02 20:16:57 UTC  DONE  all conditions hold
```
