# How the run worked: Q10s_12_10_174

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q10s_12_10_174

Page: cote 10, scan 174. Written by tools/done.py from out/progress.log, 2026-12-02 16:38:12 UTC.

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
| a letter | 1 |
| mine | 7 |
| open | 13 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 4 |
| PLAIN | 1 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 17 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| changed, without a close-up | 1 |
| kept, on a close-up | 9 |
| kept, without a close-up | 1 |

Changed without a close-up: P08 (none (G03 x1.00)).

## The log

```
2026-12-02 16:23:43 UTC  PLACES  places=21 pictures=8 his=0 placed_by_map=26
2026-12-02 16:25:07 UTC  CROP  P01 P01_c01.jpg scan_box=1427,66,1642,129 size=700x205
2026-12-02 16:25:07 UTC  CROP  P02 P02_c01.jpg scan_box=874,109,1205,195 size=700x182
2026-12-02 16:25:07 UTC  CROP  P03 P03_c01.jpg scan_box=1212,201,1280,258 size=700x587
2026-12-02 16:25:07 UTC  CROP  P06 P06_c01.jpg scan_box=765,472,1438,537 size=700x68
2026-12-02 16:25:08 UTC  CROP  P07 P07_c01.jpg scan_box=980,580,1655,674 size=700x97
2026-12-02 16:25:08 UTC  CROP  P09 P09_c01.jpg scan_box=465,767,586,827 size=700x347
2026-12-02 16:25:08 UTC  CROP  P10 P10_c01.jpg scan_box=1002,836,1308,912 size=700x174
2026-12-02 16:25:08 UTC  CROP  P11 P11_c01.jpg scan_box=1332,842,1504,910 size=700x277
2026-12-02 16:25:08 UTC  CROP  P12 P12_c01.jpg scan_box=470,914,767,1003 size=700x210
2026-12-02 16:25:08 UTC  CROP  P13 P13_c01.jpg scan_box=1158,995,1566,1083 size=700x151
2026-12-02 16:25:08 UTC  CROP  P14 P14_c01.jpg scan_box=606,1116,1190,1234 size=700x141
2026-12-02 16:25:09 UTC  CROP  P16 P16_c01.jpg scan_box=943,1428,1156,1509 size=700x266
2026-12-02 16:25:09 UTC  CROP  P17 P17_c01.jpg scan_box=1120,1419,1430,1501 size=700x185
2026-12-02 16:25:09 UTC  CROP  P17 P17_c02.jpg scan_box=555,1511,927,1595 size=700x158
2026-12-02 16:25:09 UTC  CROP  P18 P18_c01.jpg scan_box=801,1589,1266,1695 size=700x160
2026-12-02 16:25:09 UTC  CROP  P21 P21_c01.jpg scan_box=959,1878,1317,1969 size=700x178
2026-12-02 16:25:09 UTC  CROP  P26 P26_c01.jpg scan_box=1563,2033,1672,2140 size=700x687
2026-12-02 16:25:10 UTC  CROP  P28 P28_c01.jpg scan_box=22,1312,275,1976 size=267x700 on=page.jpg
2026-12-02 16:25:10 UTC  CROP  P28 P28_c02.jpg scan_box=49,686,263,1350 size=226x700 on=page.jpg
2026-12-02 16:25:10 UTC  CROP  P29 P29_c01.jpg scan_box=244,907,576,1385 size=486x700 on=page.jpg
2026-12-02 16:25:10 UTC  CROP  P30 P30_c01.jpg scan_box=205,1552,595,2105 size=494x700 on=page.jpg
2026-12-02 16:26:28 UTC  CROP  P01 P01_c02.jpg scan_box=1183,44,1642,129 size=700x130
2026-12-02 16:26:28 UTC  CROP  P29 P29_c02.jpg scan_box=415,1075,507,1163 size=700x670 on=page.jpg
2026-12-02 16:26:29 UTC  CROP  P30 P30_c02.jpg scan_box=320,1769,385,1850 size=562x700 on=page.jpg
2026-12-02 16:28:12 UTC  READINGS  places=21 letters=23 seen_sha256=9121ffdc946506a3de4588dbd6f9d04064bd8fe4b27081cc32502abf4ef9fba2
2026-12-02 16:30:49 UTC  CROP  X01 X01_c01.jpg scan_box=531,114,920,194 size=700x144 on=G01
2026-12-02 16:30:49 UTC  CROP  X02 X02_c01.jpg scan_box=971,1338,1613,1433 size=700x104 on=G05
2026-12-02 16:36:50 UTC  APPLY  places=21 changed=11 page_sha256=1ea631ac3e5d8aa1d323d9f6cca5d48ee81739599f489ca194f1b6b7a265c061 answers_sha256=ee230b594d86f0aad8057c3ee4485bd8e71799bc26df0729259e8ad7dec016f8 unknown_commands=0
2026-12-02 16:36:50 UTC  DONE  all conditions hold
2026-12-02 16:38:12 UTC  DONE  all conditions hold
```
