# How the run worked: Q156x4s_04_156-4_038

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x4s_04_156-4_038

Page: cote 156-4, scan 38. Written by tools/done.py from out/progress.log, 2026-12-02 15:49:31 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 11 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 3 |
| SENSE | 3 |
| SKELETON | 1 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 7 |
| low | 1 |
| medium | 7 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:43:11 UTC  PLACES  places=15 pictures=5 his=0 placed_by_map=31
2026-12-02 15:44:46 UTC  CROP  P01 P01_c01.jpg scan_box=400,139,525,221 size=700x459
2026-12-02 15:44:47 UTC  CROP  P02 P02_c01.jpg scan_box=1243,112,1355,191 size=700x494
2026-12-02 15:44:47 UTC  CROP  P03 P03_c01.jpg scan_box=574,218,664,310 size=685x700
2026-12-02 15:44:48 UTC  CROP  P04 P04_c01.jpg scan_box=666,213,880,319 size=700x347
2026-12-02 15:44:48 UTC  CROP  P05 P05_c01.jpg scan_box=485,338,833,427 size=700x179
2026-12-02 15:44:49 UTC  CROP  P06 P06_c01.jpg scan_box=811,532,951,606 size=700x370
2026-12-02 15:44:49 UTC  CROP  P12 P12_c01.jpg scan_box=668,1103,1125,1191 size=700x135
2026-12-02 15:44:50 UTC  CROP  P13 P13_c01.jpg scan_box=1069,1252,1336,1356 size=700x273
2026-12-02 15:44:50 UTC  CROP  P15 P15_c01.jpg scan_box=1328,1309,1509,1451 size=700x549
2026-12-02 15:44:51 UTC  CROP  P18 P18_c01.jpg scan_box=613,1816,864,1906 size=700x251
2026-12-02 15:44:51 UTC  CROP  P19 P19_c01.jpg scan_box=1187,1812,1310,1879 size=700x381
2026-12-02 15:44:51 UTC  CROP  P22 P22_c01.jpg scan_box=476,1992,617,2083 size=700x452
2026-12-02 15:44:52 UTC  CROP  P24 P24_c01.jpg scan_box=1268,1930,1547,2025 size=700x238
2026-12-02 15:44:52 UTC  CROP  P27 P27_c01.jpg scan_box=1414,2050,1517,2148 size=700x666
2026-12-02 15:44:53 UTC  CROP  P31 P31_c01.jpg scan_box=1489,2249,1658,2331 size=700x340
2026-12-02 15:45:49 UTC  CROP  X01 X01_c01.jpg scan_box=726,2093,896,2153 size=700x247 on=G05
2026-12-02 15:45:50 UTC  CROP  X02 X02_c01.jpg scan_box=1046,2147,1226,2209 size=700x241 on=G05
2026-12-02 15:46:29 UTC  READINGS  places=15 letters=19 seen_sha256=d7d46cd3fcdf664a294b46dcd942dffe8a67e9ece81ff2940cadca5db590a81a
2026-12-02 15:48:18 UTC  CROP  P26 P26_c01.jpg scan_box=979,2066,1274,2142 size=700x180 on=G05
2026-12-02 15:48:19 UTC  CROP  X03 X03_c01.jpg scan_box=1278,2145,1486,2202 size=700x192 on=G05
2026-12-02 15:49:31 UTC  APPLY  places=15 changed=15 page_sha256=87f00340fc6b1496997a16a7c1f04873d79ae4df021cd1864c5067cced38db1f answers_sha256=b8015f144d545a346f30c4faba4d7c8c4c2b5161bc845c518e3ce9f85e955de7 unknown_commands=0
2026-12-02 15:49:31 UTC  DONE  all conditions hold
```
