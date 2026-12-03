# How the run worked: Q156x6_08_156-6_069

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x6_08_156-6_069

Page: cote 156-6, scan 69. Written by tools/done.py from out/progress.log, 2026-12-03 12:14:05 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 34 place pictures, 8 `_his` pictures |
| step 2, cut with crop.py | 31 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

34 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 19 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 9 |
| PAGE | 2 |
| SENSE | 4 |
| SKELETON | 9 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 31 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 22 |
| changed, without a close-up | 2 |
| kept, on a close-up | 9 |
| kept, without a close-up | 2 |

Changed without a close-up: P15 (none (G03 x0.70)), P34 (none (G04 x0.70)).

## The log

```
2026-12-03 11:43:04 UTC  PLACES  places=34 pictures=5 his=8 placed_by_map=45
2026-12-03 11:44:29 UTC  CROP  P02 P02_c01.jpg scan_box=860,149,1129,236 size=700x226
2026-12-03 11:44:30 UTC  CROP  P05 P05_c01.jpg scan_box=505,456,596,540 size=700x646
2026-12-03 11:44:30 UTC  CROP  P08 P08_c01.jpg scan_box=448,560,1009,682 size=700x152
2026-12-03 11:44:30 UTC  CROP  P09 P09_c01.jpg scan_box=1169,654,1257,732 size=700x620
2026-12-03 11:44:30 UTC  CROP  P11 P11_c01.jpg scan_box=880,699,1162,845 size=700x362
2026-12-03 11:44:30 UTC  CROP  P12 P12_c01.jpg scan_box=991,742,1163,827 size=700x346
2026-12-03 11:44:31 UTC  CROP  P14 P14_c01.jpg scan_box=1376,844,1550,948 size=700x418
2026-12-03 11:44:31 UTC  CROP  P16 P16_c01.jpg scan_box=1142,933,1209,995 size=700x648 on=G02
2026-12-03 11:44:31 UTC  CROP  P20 P20_c01.jpg scan_box=1159,1164,1220,1237 size=585x700
2026-12-03 11:44:31 UTC  CROP  P21 P21_c01.jpg scan_box=596,1335,808,1420 size=700x281
2026-12-03 11:44:31 UTC  CROP  P22 P22_c01.jpg scan_box=264,1389,620,1567 size=700x350
2026-12-03 11:44:31 UTC  CROP  P23 P23_c01.jpg scan_box=267,1597,553,1673 size=700x186
2026-12-03 11:44:32 UTC  CROP  P24 P24_c01.jpg scan_box=556,1554,711,1649 size=700x429
2026-12-03 11:44:32 UTC  CROP  P25 P25_c01.jpg scan_box=1154,1490,1357,1597 size=700x369
2026-12-03 11:44:32 UTC  CROP  P26 P26_c01.jpg scan_box=1375,1474,1587,1577 size=700x340
2026-12-03 11:44:32 UTC  CROP  P27 P27_c01.jpg scan_box=279,1668,382,1763 size=700x646
2026-12-03 11:44:32 UTC  CROP  P28 P28_c01.jpg scan_box=597,1641,767,1744 size=700x424
2026-12-03 11:44:32 UTC  CROP  P28 P28_c02.jpg scan_box=829,1618,1012,1724 size=700x405
2026-12-03 11:44:33 UTC  CROP  P29 P29_c01.jpg scan_box=567,1793,660,1855 size=700x467
2026-12-03 11:44:33 UTC  CROP  P30 P30_c01.jpg scan_box=731,1765,1025,1864 size=700x236
2026-12-03 11:44:33 UTC  CROP  P32 P32_c01.jpg scan_box=242,1877,388,1973 size=700x460
2026-12-03 11:44:33 UTC  CROP  P32 P32_c02.jpg scan_box=453,1859,600,1952 size=700x443
2026-12-03 11:44:33 UTC  CROP  P33 P33_c01.jpg scan_box=974,1820,1244,1932 size=700x290
2026-12-03 11:44:34 UTC  CROP  P35 P35_c01.jpg scan_box=801,2046,907,2123 size=700x508 on=G05
2026-12-03 11:44:34 UTC  CROP  P36 P36_c01.jpg scan_box=833,2043,913,2109 size=700x578 on=G05
2026-12-03 11:44:34 UTC  CROP  P37 P37_c01.jpg scan_box=1464,1972,1550,2058 size=700x700
2026-12-03 11:44:34 UTC  CROP  P39 P39_c01.jpg scan_box=1390,2088,1669,2191 size=700x258
2026-12-03 11:44:34 UTC  CROP  P40 P40_c01.jpg scan_box=662,2229,784,2295 size=700x379
2026-12-03 11:44:34 UTC  CROP  P41 P41_c01.jpg scan_box=919,2198,1013,2287 size=700x663
2026-12-03 11:44:35 UTC  CROP  P43 P43_c01.jpg scan_box=252,2278,592,2347 size=700x142
2026-12-03 11:44:35 UTC  CROP  P44 P44_c01.jpg scan_box=1078,2263,1179,2330 size=700x464
2026-12-03 11:45:56 UTC  READINGS  places=34 letters=62 seen_sha256=c9fda4629ee01145c687a2c1a7becff1dcdc0347aaac3fa2896f2ded4c9dfb44
2026-12-03 11:46:54 UTC  CROP  P14 P14_c02.jpg scan_box=1345,845,1656,953 size=700x243 on=G02
2026-12-03 11:46:54 UTC  CROP  P44 P44_c02.jpg scan_box=1205,2257,1285,2320 size=700x551
2026-12-03 11:46:55 UTC  CROP  X01 X01_c01.jpg scan_box=615,1443,868,1528 size=700x235 on=G04
2026-12-03 11:47:56 UTC  CROP  P06 P06_c01.jpg scan_box=836,410,1207,497 size=700x164
2026-12-03 11:50:28 UTC  APPLY  places=34 changed=24 page_sha256=68b6eea9dba84dc8a9080abb8782968c51a38718c819dbaf272b3aa1f2a853c2 answers_sha256=3b852362fe58ba147dcad5dbe74b94690a43c35dd732993123730db047b22df6 unknown_commands=0
2026-12-03 11:50:28 UTC  DONE  all conditions hold
2026-12-03 12:14:05 UTC  DONE  all conditions hold
```
