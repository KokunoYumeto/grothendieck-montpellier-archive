# How the run worked: Q156x2_01_156-2_003

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x2_01_156-2_003

Page: cote 156-2, scan 3. Written by tools/done.py from out/progress.log, 2026-12-03 11:57:57 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 8 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 5 |
| SKELETON | 3 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 17 |
| low | 4 |
| medium | 1 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-03 11:52:38 UTC  PLACES  places=22 pictures=6 his=0 placed_by_map=26
2026-12-03 11:53:16 UTC  CROP  P01 P01_c01.jpg scan_box=1036,133,1340,240 size=700x246
2026-12-03 11:53:16 UTC  CROP  P02 P02_c01.jpg scan_box=1475,161,1664,241 size=700x296
2026-12-03 11:53:16 UTC  CROP  P05 P05_c01.jpg scan_box=764,559,997,645 size=700x258
2026-12-03 11:53:17 UTC  CROP  P07 P07_c01.jpg scan_box=429,652,647,777 size=700x401
2026-12-03 11:53:17 UTC  CROP  P08 P08_c01.jpg scan_box=641,636,1015,747 size=700x208
2026-12-03 11:53:17 UTC  CROP  P09 P09_c01.jpg scan_box=396,798,507,897 size=700x624
2026-12-03 11:53:17 UTC  CROP  P10 P10_c01.jpg scan_box=909,800,1131,896 size=700x303
2026-12-03 11:53:17 UTC  CROP  P11 P11_c01.jpg scan_box=242,959,425,1031 size=700x275
2026-12-03 11:53:17 UTC  CROP  P12 P12_c01.jpg scan_box=630,1012,874,1182 size=700x488
2026-12-03 11:53:18 UTC  CROP  P12 P12_c02.jpg scan_box=964,991,1383,1151 size=700x267
2026-12-03 11:53:18 UTC  CROP  P14 P14_c01.jpg scan_box=1005,1300,1143,1415 size=700x583
2026-12-03 11:53:18 UTC  CROP  P16 P16_c01.jpg scan_box=386,1466,511,1556 size=700x504
2026-12-03 11:53:18 UTC  CROP  P17 P17_c01.jpg scan_box=637,1445,760,1534 size=700x507
2026-12-03 11:53:18 UTC  CROP  P19 P19_c01.jpg scan_box=1195,1743,1607,1864 size=700x206
2026-12-03 11:53:18 UTC  CROP  P20 P20_c01.jpg scan_box=432,1857,650,1938 size=700x260
2026-12-03 11:53:18 UTC  CROP  P21 P21_c01.jpg scan_box=1394,1822,1634,1942 size=700x350
2026-12-03 11:53:19 UTC  CROP  P22 P22_c01.jpg scan_box=1067,1921,1546,1993 size=700x105
2026-12-03 11:53:19 UTC  CROP  P23 P23_c01.jpg scan_box=679,1973,910,2049 size=700x230
2026-12-03 11:53:19 UTC  CROP  P24 P24_c01.jpg scan_box=1269,1963,1662,2057 size=700x167
2026-12-03 11:53:19 UTC  CROP  P25 P25_c01.jpg scan_box=935,1988,1650,2116 size=700x125
2026-12-03 11:53:19 UTC  CROP  P26 P26_c01.jpg scan_box=670,2274,1113,2340 size=700x104
2026-12-03 11:53:19 UTC  CROP  P27 P27_c01.jpg scan_box=15,99,243,295 size=700x602 on=page.jpg
2026-12-03 11:53:20 UTC  CROP  P28 P28_c01.jpg scan_box=1,1892,186,2116 size=578x700
2026-12-03 11:53:20 UTC  CROP  P29 P29_c01.jpg scan_box=15,1646,446,2021 size=700x609 on=page.jpg
2026-12-03 11:54:17 UTC  CROP  P24 P24_c02.jpg scan_box=1443,1968,1666,2049 size=700x254
2026-12-03 11:54:17 UTC  CROP  P26 P26_c02.jpg scan_box=884,2197,1126,2340 size=700x414
2026-12-03 11:54:52 UTC  READINGS  places=22 letters=44 seen_sha256=801d080b9c022656f8a2a1852b42c44298338069358fd545dadfcf0864861a72
2026-12-03 11:57:56 UTC  APPLY  places=22 changed=11 page_sha256=3993a7fe75b54fdb607a81e7f036c9f3c5f4918769b8c68e8959a5f445cb7659 answers_sha256=43c0c5ae79be022e029fa49627f58e0c38d08eedb0371686367dd530538bbec3 unknown_commands=0
2026-12-03 11:57:57 UTC  DONE  all conditions hold
```
