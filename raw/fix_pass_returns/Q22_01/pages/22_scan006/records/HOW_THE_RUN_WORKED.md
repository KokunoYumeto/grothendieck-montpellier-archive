# How the run worked: Q22_01_22_006

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q22_01_22_006

Page: cote 22, scan 6. Written by tools/done.py from out/progress.log, 2026-12-02 12:59:34 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 20 |
| mine | 1 |

| decided by | places |
|---|---|
| SENSE | 2 |
| STROKE | 19 |

| confidence | places |
|---|---|
| high | 20 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 20 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:35:36 UTC  PLACES  places=21 pictures=9 his=0 placed_by_map=19
2026-12-02 12:36:36 UTC  CROP  P01 P01_c01.jpg scan_box=1078,519,1170,562 size=700x327
2026-12-02 12:36:36 UTC  CROP  P02 P02_c01.jpg scan_box=650,672,696,709 size=700x563
2026-12-02 12:36:36 UTC  CROP  P03 P03_c01.jpg scan_box=785,671,832,709 size=700x566
2026-12-02 12:36:37 UTC  CROP  P04 P04_c01.jpg scan_box=391,707,478,752 size=700x362
2026-12-02 12:36:37 UTC  CROP  P04 P04_c02.jpg scan_box=469,707,560,753 size=700x354
2026-12-02 12:36:37 UTC  CROP  P05 P05_c01.jpg scan_box=1259,747,1364,791 size=700x293
2026-12-02 12:36:37 UTC  CROP  P06 P06_c01.jpg scan_box=1061,896,1164,943 size=700x319
2026-12-02 12:36:37 UTC  CROP  P07 P07_c01.jpg scan_box=663,1057,775,1115 size=700x362
2026-12-02 12:36:38 UTC  CROP  P07 P07_c02.jpg scan_box=993,1068,1094,1105 size=700x256
2026-12-02 12:36:38 UTC  CROP  P08 P08_c01.jpg scan_box=546,1123,775,1184 size=700x186
2026-12-02 12:36:38 UTC  CROP  P08 P08_c02.jpg scan_box=992,1133,1095,1171 size=700x258
2026-12-02 12:36:38 UTC  CROP  P09 P09_c01.jpg scan_box=663,1204,711,1245 size=700x598
2026-12-02 12:36:38 UTC  CROP  P10 P10_c01.jpg scan_box=981,1204,1033,1245 size=700x552
2026-12-02 12:36:39 UTC  CROP  P11 P11_c01.jpg scan_box=764,1328,865,1372 size=700x305
2026-12-02 12:36:39 UTC  CROP  P12 P12_c01.jpg scan_box=378,1404,425,1445 size=700x611
2026-12-02 12:36:39 UTC  CROP  P13 P13_c01.jpg scan_box=769,1400,819,1445 size=700x630
2026-12-02 12:36:39 UTC  CROP  P14 P14_c01.jpg scan_box=412,1488,455,1525 size=700x602
2026-12-02 12:36:39 UTC  CROP  P15 P15_c01.jpg scan_box=732,1488,778,1525 size=700x563
2026-12-02 12:36:40 UTC  CROP  P16 P16_c01.jpg scan_box=804,1573,904,1617 size=700x308
2026-12-02 12:36:40 UTC  CROP  P17 P17_c01.jpg scan_box=329,1638,375,1682 size=700x670
2026-12-02 12:36:40 UTC  CROP  P18 P18_c01.jpg scan_box=1111,1637,1159,1681 size=700x642
2026-12-02 12:36:40 UTC  CROP  P19 P19_c01.jpg scan_box=352,1708,453,1760 size=700x360
2026-12-02 12:36:41 UTC  CROP  P20 P20_c01.jpg scan_box=46,1299,289,1415 size=700x334
2026-12-02 12:36:41 UTC  CROP  P22 P22_c01.jpg scan_box=200,1846,262,1924 size=556x700
2026-12-02 12:37:52 UTC  READINGS  places=21 letters=42 seen_sha256=9e159b56ac1b0505d801f9d1e9445fda33e006eedb1ee029168e03d3b2ec1a05
2026-12-02 12:38:39 UTC  CROP  X01 X01_c01.jpg scan_box=404,1323,648,1373 size=700x143 on=G05
2026-12-02 12:39:31 UTC  CROP  P08 P08_c03.jpg scan_box=549,1148,672,1183 size=700x199
2026-12-02 12:41:12 UTC  APPLY  places=21 changed=2 page_sha256=4c5697c52d9827c1afb9c8c0e259bd6879d0cc2aef0ea7d8292b4e34324f0a04 answers_sha256=1e4bf1139e10d86b0b4e80cd3c6009f63e38797b8f89c54e640d9558763c2510 unknown_commands=0
2026-12-02 12:41:12 UTC  DONE  all conditions hold
2026-12-02 12:59:34 UTC  DONE  all conditions hold
```
