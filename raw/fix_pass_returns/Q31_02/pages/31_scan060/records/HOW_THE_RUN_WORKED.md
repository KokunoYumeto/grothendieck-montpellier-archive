# How the run worked: Q31_02_31_060

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q31_02_31_060

Page: cote 31, scan 60. Written by tools/done.py from out/progress.log, 2026-12-02 12:05:30 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 2 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| SKELETON | 8 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 14 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 11 |
| kept, without a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:29:20 UTC  PLACES  places=21 pictures=5 his=0 placed_by_map=26
2026-12-02 11:30:24 UTC  CROP  P03 P03_c01.jpg scan_box=1286,420,1398,501 size=700x506
2026-12-02 11:30:24 UTC  CROP  P04 P04_c01.jpg scan_box=354,502,475,568 size=700x382
2026-12-02 11:30:24 UTC  CROP  P06 P06_c01.jpg scan_box=348,595,459,672 size=700x486
2026-12-02 11:30:25 UTC  CROP  P07 P07_c01.jpg scan_box=360,558,810,655 size=700x151
2026-12-02 11:30:25 UTC  CROP  P09 P09_c01.jpg scan_box=1264,702,1635,811 size=700x206
2026-12-02 11:30:26 UTC  CROP  P12 P12_c01.jpg scan_box=636,982,831,1074 size=700x330
2026-12-02 11:30:26 UTC  CROP  P16 P16_c01.jpg scan_box=446,1672,554,1733 size=700x395
2026-12-02 11:30:27 UTC  CROP  P18 P18_c01.jpg scan_box=893,1762,1172,1865 size=700x258
2026-12-02 11:30:27 UTC  CROP  P19 P19_c01.jpg scan_box=1334,1874,1506,1940 size=700x269
2026-12-02 11:30:28 UTC  CROP  P20 P20_c01.jpg scan_box=611,1949,700,2025 size=700x598
2026-12-02 11:30:28 UTC  CROP  P21 P21_c01.jpg scan_box=950,1950,1177,1994 size=700x136
2026-12-02 11:30:29 UTC  CROP  P22 P22_c01.jpg scan_box=539,2002,716,2064 size=700x245
2026-12-02 11:30:29 UTC  CROP  P23 P23_c01.jpg scan_box=968,1972,1289,2051 size=700x172
2026-12-02 11:30:30 UTC  CROP  P26 P26_c01.jpg scan_box=772,2049,1238,2116 size=700x101
2026-12-02 11:32:10 UTC  READINGS  places=21 letters=42 seen_sha256=d78f36347bbdd7794928d5386cb161c5b2547b5aac6e8feadd603968d7d963dd
2026-12-02 11:33:49 UTC  CROP  X01 X01_c01.jpg scan_box=454,1346,586,1412 size=700x350 on=G03
2026-12-02 11:33:49 UTC  CROP  X02 X02_c01.jpg scan_box=848,1455,1656,1562 size=700x93 on=page.jpg
2026-12-02 11:33:50 UTC  CROP  P08 P08_c01.jpg scan_box=1291,610,1455,687 size=700x329
2026-12-02 11:33:50 UTC  CROP  P23 P23_c02.jpg scan_box=1099,1950,1295,2006 size=700x200
2026-12-02 11:35:09 UTC  CROP  X02 X02_c02.jpg scan_box=1307,1478,1637,1547 size=700x146 on=page.jpg
2026-12-02 11:35:09 UTC  CROP  X03 X03_c01.jpg scan_box=219,181,580,318 size=700x266 on=page.jpg
2026-12-02 11:37:26 UTC  APPLY  places=21 changed=5 page_sha256=649a59161f6e7f4501b19ec4b53475cf9f70127a042463e93691dc82741c1582 answers_sha256=00f1605a84aa6e3eb140d548a9ca1596a7cb4013554d0918604ab8530ff36c67 unknown_commands=0
2026-12-02 11:37:26 UTC  DONE  all conditions hold
2026-12-02 12:05:30 UTC  DONE  all conditions hold
```
