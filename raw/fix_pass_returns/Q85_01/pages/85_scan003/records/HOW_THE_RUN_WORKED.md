# How the run worked: Q85_01_85_003

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q85_01_85_003

Page: cote 85, scan 3. Written by tools/done.py from out/progress.log, 2026-12-02 09:01:23 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 24 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 28 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

24 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 9 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 2 |
| SENSE | 3 |
| SKELETON | 5 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 12 |
| low | 2 |
| medium | 10 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:25:37 UTC  PLACES  places=24 pictures=5 his=0 placed_by_map=25
2026-12-02 08:26:24 UTC  CROP  P01 P01_c01.jpg scan_box=252,46,768,144 size=700x133
2026-12-02 08:26:24 UTC  CROP  P02 P02_c01.jpg scan_box=1126,70,1204,124 size=700x485
2026-12-02 08:26:24 UTC  CROP  P03 P03_c01.jpg scan_box=317,136,397,215 size=700x691
2026-12-02 08:26:24 UTC  CROP  P03 P03_c02.jpg scan_box=445,145,878,234 size=700x144
2026-12-02 08:26:24 UTC  CROP  P04 P04_c01.jpg scan_box=295,319,552,397 size=700x212
2026-12-02 08:26:25 UTC  CROP  P05 P05_c01.jpg scan_box=1060,367,1327,463 size=700x252
2026-12-02 08:26:25 UTC  CROP  P06 P06_c01.jpg scan_box=321,496,612,589 size=700x224
2026-12-02 08:26:25 UTC  CROP  P07 P07_c01.jpg scan_box=878,477,935,546 size=578x700
2026-12-02 08:26:25 UTC  CROP  P09 P09_c01.jpg scan_box=552,613,743,674 size=700x224
2026-12-02 08:26:25 UTC  CROP  P11 P11_c01.jpg scan_box=754,1120,938,1211 size=700x346
2026-12-02 08:26:25 UTC  CROP  P12 P12_c01.jpg scan_box=304,1476,492,1602 size=700x469
2026-12-02 08:26:25 UTC  CROP  P13 P13_c01.jpg scan_box=1064,1423,1326,1570 size=700x393
2026-12-02 08:26:26 UTC  CROP  P14 P14_c01.jpg scan_box=313,1594,410,1686 size=700x664
2026-12-02 08:26:26 UTC  CROP  P15 P15_c01.jpg scan_box=717,1571,1198,1682 size=700x162
2026-12-02 08:26:26 UTC  CROP  P16 P16_c01.jpg scan_box=1273,1535,1448,1644 size=700x436
2026-12-02 08:26:26 UTC  CROP  P17 P17_c01.jpg scan_box=311,1697,576,1814 size=700x309
2026-12-02 08:26:26 UTC  CROP  P18 P18_c01.jpg scan_box=908,1790,1088,1915 size=700x486
2026-12-02 08:26:26 UTC  CROP  P19 P19_c01.jpg scan_box=1206,1796,1340,1862 size=700x345
2026-12-02 08:26:26 UTC  CROP  P20 P20_c01.jpg scan_box=323,1913,452,2013 size=700x543
2026-12-02 08:26:27 UTC  CROP  P21 P21_c01.jpg scan_box=471,1940,1319,2088 size=700x122
2026-12-02 08:26:27 UTC  CROP  P22 P22_c01.jpg scan_box=457,2139,1425,2262 size=700x89
2026-12-02 08:26:27 UTC  CROP  P23 P23_c01.jpg scan_box=388,2226,646,2289 size=700x171
2026-12-02 08:26:27 UTC  CROP  P24 P24_c01.jpg scan_box=856,2202,1127,2276 size=700x191
2026-12-02 08:26:27 UTC  CROP  P25 P25_c01.jpg scan_box=1227,2247,1383,2326 size=700x354
2026-12-02 08:26:27 UTC  CROP  P26 P26_c01.jpg scan_box=47,1612,332,2217 size=330x700
2026-12-02 08:26:27 UTC  CROP  P26 P26_c02.jpg scan_box=43,1052,320,1645 size=327x700
2026-12-02 08:26:28 UTC  CROP  P26 P26_c03.jpg scan_box=43,484,316,1076 size=323x700
2026-12-02 08:26:28 UTC  CROP  P26 P26_c04.jpg scan_box=47,52,296,516 size=376x700
2026-12-02 08:28:51 UTC  READINGS  places=24 letters=47 seen_sha256=134cf00fb994d07b0c840de4629ecbc8f512a1ef0ee363761d2058d23237d970
2026-12-02 08:31:40 UTC  APPLY  places=24 changed=14 page_sha256=8be1c9ed076e4a9d4e26f9ac74cc324339f8f48a6b299b155e0f2eaa8a89677a answers_sha256=73bf931be85548ac30b85e1c2f0be8c706d888500cc1e87a9978c7717e993866 unknown_commands=0
2026-12-02 08:31:40 UTC  DONE  all conditions hold
2026-12-02 08:52:53 UTC  APPLY  places=24 changed=15 page_sha256=cfd84c5e9d2092246ceb3efa83ca64df5860eaf15e4cf2d8dafaffd9ca840d45 answers_sha256=b1763855350a5f90ae212f91d85bd77738412b1cacf202fdfbf0144386dd3a93 unknown_commands=0
2026-12-02 08:52:53 UTC  DONE  all conditions hold
2026-12-02 08:55:47 UTC  DONE  all conditions hold
2026-12-02 09:01:23 UTC  DONE  all conditions hold
```
