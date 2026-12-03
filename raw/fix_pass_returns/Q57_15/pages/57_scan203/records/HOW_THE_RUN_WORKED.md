# How the run worked: Q57_15_57_203

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_15_57_203

Page: cote 57, scan 203. Written by tools/done.py from out/progress.log, 2026-12-03 11:50:06 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 27 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

27 places listed.

| by choice | places |
|---|---|
| a letter | 17 |
| mine | 3 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 6 |
| SKELETON | 7 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 18 |
| low | 3 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 17 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 11:43:15 UTC  PLACES  places=27 pictures=6 his=0 placed_by_map=37
2026-12-03 11:44:49 UTC  CROP  P01 P01_c01.jpg scan_box=1307,87,1412,173 size=700x573
2026-12-03 11:44:49 UTC  CROP  P04 P04_c01.jpg scan_box=282,294,380,386 size=700x657
2026-12-03 11:44:50 UTC  CROP  P05 P05_c01.jpg scan_box=1165,296,1287,375 size=700x453
2026-12-03 11:44:50 UTC  CROP  P08 P08_c01.jpg scan_box=300,407,862,481 size=700x92
2026-12-03 11:44:50 UTC  CROP  P12 P12_c01.jpg scan_box=1260,595,1353,643 size=700x361
2026-12-03 11:44:50 UTC  CROP  P13 P13_c01.jpg scan_box=1088,761,1276,853 size=700x343
2026-12-03 11:44:50 UTC  CROP  P14 P14_c01.jpg scan_box=360,917,499,1006 size=700x448
2026-12-03 11:44:50 UTC  CROP  P15 P15_c01.jpg scan_box=704,912,820,988 size=700x459
2026-12-03 11:44:50 UTC  CROP  P16 P16_c01.jpg scan_box=1208,873,1547,974 size=700x209
2026-12-03 11:44:51 UTC  CROP  P17 P17_c01.jpg scan_box=396,985,506,1062 size=700x490
2026-12-03 11:44:51 UTC  CROP  P18 P18_c01.jpg scan_box=655,981,884,1052 size=700x217
2026-12-03 11:44:51 UTC  CROP  P20 P20_c01.jpg scan_box=1168,974,1449,1040 size=700x164
2026-12-03 11:44:51 UTC  CROP  P21 P21_c01.jpg scan_box=339,1046,469,1086 size=700x215
2026-12-03 11:44:51 UTC  CROP  P23 P23_c01.jpg scan_box=1048,1057,1369,1154 size=700x212
2026-12-03 11:44:52 UTC  CROP  P25 P25_c01.jpg scan_box=960,1345,1065,1443 size=700x653
2026-12-03 11:44:52 UTC  CROP  P26 P26_c01.jpg scan_box=880,1472,1166,1529 size=700x140
2026-12-03 11:44:52 UTC  CROP  P27 P27_c01.jpg scan_box=1395,1445,1464,1518 size=662x700
2026-12-03 11:44:52 UTC  CROP  P28 P28_c01.jpg scan_box=1247,1545,1561,1622 size=700x172
2026-12-03 11:44:53 UTC  CROP  P29 P29_c01.jpg scan_box=836,1632,947,1676 size=700x277
2026-12-03 11:44:53 UTC  CROP  P30 P30_c01.jpg scan_box=1181,1720,1641,1801 size=700x123
2026-12-03 11:44:53 UTC  CROP  P35 P35_c01.jpg scan_box=538,2021,686,2088 size=700x317
2026-12-03 11:44:53 UTC  CROP  P37 P37_c01.jpg scan_box=1054,2019,1332,2083 size=700x161
2026-12-03 11:44:53 UTC  CROP  P40 P40_c01.jpg scan_box=25,1591,371,1956 size=664x700
2026-12-03 11:45:56 UTC  READINGS  places=27 letters=54 seen_sha256=7de824ba761024cd0b98a89979fc224cde16cdae90a0305382c3b0d63dda10db
2026-12-03 11:48:01 UTC  CROP  P04 P04_c02.jpg scan_box=1462,195,1562,269 size=700x518
2026-12-03 11:48:01 UTC  CROP  P34 P34_c01.jpg scan_box=1188,1935,1241,1994 size=629x700
2026-12-03 11:48:01 UTC  CROP  X01 X01_c01.jpg scan_box=1443,1545,1556,1623 size=700x483 on=G04
2026-12-03 11:50:06 UTC  APPLY  places=27 changed=8 page_sha256=9bdb100dda7ba3276cf1405904b6272288dab5d3657a67e116f68c5a9d736405 answers_sha256=cd76f519c7ce01e99329cadf5d7b779dae8d0bfeadcff3300325256b8799a498 unknown_commands=0
2026-12-03 11:50:06 UTC  DONE  all conditions hold
```
