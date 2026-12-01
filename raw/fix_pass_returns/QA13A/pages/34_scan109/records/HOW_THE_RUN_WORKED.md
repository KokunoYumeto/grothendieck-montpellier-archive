# How the run worked: QA13A_34_109

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run QA13A_34_109

Page: cote 34, scan 109. Written by tools/done.py from out/progress.log, 2026-12-01 12:50:12 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 30 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 1 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 5 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 3 |
| medium | 7 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 12:36:30 UTC  PLACES  places=10 pictures=4 his=0 placed_by_map=10
2026-12-01 12:36:44 UTC  CROP  P01 P01_c01.jpg scan_box=237,36,741,142 size=700x147
2026-12-01 12:36:44 UTC  CROP  P01 P01_c02.jpg scan_box=1008,127,1397,247 size=700x216
2026-12-01 12:36:44 UTC  CROP  P01 P01_c03.jpg scan_box=257,314,420,428 size=700x490
2026-12-01 12:36:44 UTC  CROP  P01 P01_c04.jpg scan_box=712,305,1577,386 size=700x66
2026-12-01 12:36:45 UTC  CROP  P01 P01_c05.jpg scan_box=265,371,950,455 size=700x86
2026-12-01 12:36:45 UTC  CROP  P01 P01_c06.jpg scan_box=969,376,1476,457 size=700x112
2026-12-01 12:36:45 UTC  CROP  P01 P01_c07.jpg scan_box=700,606,1642,681 size=700x56
2026-12-01 12:36:45 UTC  CROP  P02 P02_c01.jpg scan_box=584,822,868,902 size=700x197
2026-12-01 12:36:45 UTC  CROP  P02 P02_c02.jpg scan_box=890,825,1228,897 size=700x149
2026-12-01 12:38:46 UTC  CROP  P03 P03_c01.jpg scan_box=295,925,913,973 size=700x54
2026-12-01 12:38:46 UTC  CROP  P04 P04_c01.jpg scan_box=315,1080,458,1168 size=700x431
2026-12-01 12:38:46 UTC  CROP  P04 P04_c02.jpg scan_box=582,1073,881,1178 size=700x246
2026-12-01 12:38:46 UTC  CROP  P04 P04_c03.jpg scan_box=1045,1062,1378,1172 size=700x231
2026-12-01 12:38:46 UTC  CROP  P05 P05_c01.jpg scan_box=1111,1178,1341,1238 size=700x183
2026-12-01 12:38:53 UTC  CROP  P06 P06_c01.jpg scan_box=815,1239,1362,1328 size=700x114
2026-12-01 12:38:53 UTC  CROP  P07 P07_c01.jpg scan_box=1315,1412,1532,1506 size=700x303
2026-12-01 12:38:54 UTC  CROP  P08 P08_c01.jpg scan_box=905,1517,1397,1590 size=700x104
2026-12-01 12:38:54 UTC  CROP  P09 P09_c01.jpg scan_box=619,1586,886,1690 size=700x273
2026-12-01 12:38:54 UTC  CROP  P09 P09_c02.jpg scan_box=1005,1583,1296,1688 size=700x253
2026-12-01 12:38:54 UTC  CROP  P10 P10_c01.jpg scan_box=621,1755,912,1852 size=700x233
2026-12-01 12:38:54 UTC  CROP  P10 P10_c02.jpg scan_box=1053,1751,1340,1836 size=700x207
2026-12-01 12:39:40 UTC  CROP  P01 P01_c08.jpg scan_box=227,195,1435,306 size=700x64
2026-12-01 12:39:40 UTC  CROP  P01 P01_c09.jpg scan_box=458,591,951,673 size=700x116
2026-12-01 12:39:41 UTC  CROP  P01 P01_c10.jpg scan_box=1116,536,1547,638 size=700x166
2026-12-01 12:39:41 UTC  CROP  P01 P01_c11.jpg scan_box=106,645,328,772 size=700x400
2026-12-01 12:39:41 UTC  CROP  P01 P01_c12.jpg scan_box=837,648,1650,730 size=700x71
2026-12-01 12:39:41 UTC  CROP  P06 P06_c02.jpg scan_box=820,1265,1339,1321 size=700x76
2026-12-01 12:39:41 UTC  CROP  P08 P08_c02.jpg scan_box=1305,1510,1395,1576 size=700x513
2026-12-01 12:39:54 UTC  CROP  P01 P01_c13.jpg scan_box=258,311,829,419 size=700x132
2026-12-01 12:39:54 UTC  CROP  P01 P01_c14.jpg scan_box=1351,355,1632,466 size=700x277
2026-12-01 12:40:18 UTC  READINGS  places=10 letters=18 seen_sha256=4b69e9ef13212283f3abef4bc1951146b5215cc39f0343193079df22de29019f
2026-12-01 12:42:01 UTC  APPLY  places=10 changed=8 page_sha256=db6032a193c4c3432a52382a51c29f73bc38787b0c2bee70ce95cbded09258ec answers_sha256=6707fdb021a1da616ea8e6d6ab88995a8e0241a4027dacba6520d90c6d66471d unknown_commands=0
2026-12-01 12:42:15 UTC  DONE  all conditions hold
2026-12-01 12:44:42 UTC  DONE  all conditions hold
2026-12-01 12:49:53 UTC  APPLY  places=10 changed=8 page_sha256=db6032a193c4c3432a52382a51c29f73bc38787b0c2bee70ce95cbded09258ec answers_sha256=125bb3fc2000446b2cb3ba7169e3de1315445c30c1c3c13d807f5c3a0b6bc4a6 unknown_commands=0
2026-12-01 12:49:54 UTC  DONE  all conditions hold
2026-12-01 12:50:12 UTC  DONE  all conditions hold
```
