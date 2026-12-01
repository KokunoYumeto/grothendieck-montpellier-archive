# How the run worked: FIXA38_79_090

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA38_79_090

Page: cote 79, scan 90. Written by tools/done.py from out/progress.log, 2026-12-01 15:42:14 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 35 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 1 |
| open | 3 |

| decided by | places |
|---|---|
| STROKE | 15 |

| confidence | places |
|---|---|
| high | 9 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 15:24:55 UTC  PLACES  places=15 pictures=5 his=0 placed_by_map=14
2026-12-01 15:25:18 UTC  CROP  P01 P01_c01.jpg scan_box=815,49,1066,139 size=700x251
2026-12-01 15:25:20 UTC  CROP  P01 P01_c02.jpg scan_box=1395,117,1673,214 size=700x244
2026-12-01 15:25:20 UTC  CROP  P01 P01_c03.jpg scan_box=845,193,1072,285 size=700x284
2026-12-01 15:25:21 UTC  CROP  P01 P01_c04.jpg scan_box=1121,270,1556,354 size=700x135
2026-12-01 15:25:22 UTC  CROP  P01 P01_c05.jpg scan_box=514,371,675,465 size=700x409
2026-12-01 15:25:23 UTC  CROP  P01 P01_c06.jpg scan_box=1251,340,1501,449 size=700x305
2026-12-01 15:25:23 UTC  CROP  P01 P01_c07.jpg scan_box=811,532,913,635 size=693x700
2026-12-01 15:25:24 UTC  CROP  P02 P02_c01.jpg scan_box=1080,685,1272,796 size=700x405
2026-12-01 15:25:24 UTC  CROP  P03 P03_c01.jpg scan_box=270,872,415,966 size=700x454
2026-12-01 15:25:26 UTC  CROP  P04 P04_c01.jpg scan_box=372,832,566,911 size=700x285
2026-12-01 15:25:28 UTC  CROP  P05 P05_c01.jpg scan_box=630,935,807,1053 size=700x467
2026-12-01 15:25:30 UTC  CROP  P05 P05_c02.jpg scan_box=893,928,1494,1046 size=700x137
2026-12-01 15:25:32 UTC  CROP  P05 P05_c03.jpg scan_box=634,1051,820,1168 size=700x440
2026-12-01 15:25:33 UTC  CROP  P05 P05_c04.jpg scan_box=899,1052,1521,1165 size=700x127
2026-12-01 15:25:34 UTC  CROP  P05 P05_c05.jpg scan_box=901,1151,1515,1243 size=700x105
2026-12-01 15:25:34 UTC  CROP  P07 P07_c01.jpg scan_box=435,1317,574,1422 size=700x529
2026-12-01 15:25:36 UTC  CROP  P08 P08_c01.jpg scan_box=589,1294,815,1394 size=700x310
2026-12-01 15:25:38 UTC  CROP  P09 P09_c01.jpg scan_box=942,1397,1063,1488 size=700x526
2026-12-01 15:25:40 UTC  CROP  P11 P11_c01.jpg scan_box=541,1514,668,1612 size=700x540
2026-12-01 15:25:42 UTC  CROP  P12 P12_c01.jpg scan_box=785,1473,1051,1587 size=700x300
2026-12-01 15:25:44 UTC  CROP  P14 P14_c01.jpg scan_box=993,1674,1106,1770 size=700x595
2026-12-01 15:25:44 UTC  CROP  P15 P15_c01.jpg scan_box=898,1764,1037,1866 size=700x514
2026-12-01 15:25:46 UTC  CROP  P16 P16_c01.jpg scan_box=665,2036,937,2134 size=700x252
2026-12-01 15:25:47 UTC  CROP  P17 P17_c01.jpg scan_box=368,2248,634,2332 size=700x221
2026-12-01 15:25:47 UTC  CROP  P18 P18_c01.jpg scan_box=27,1133,346,1388 size=700x560
2026-12-01 15:25:48 UTC  CROP  P18 P18_c02.jpg scan_box=16,1387,309,1742 size=578x700
2026-12-01 15:25:48 UTC  CROP  P18 P18_c03.jpg scan_box=51,1689,374,2069 size=595x700
2026-12-01 15:26:06 UTC  CROP  P18 P18_c04.jpg scan_box=338,952,694,1387 size=573x700 on=page.jpg
2026-12-01 15:26:07 UTC  CROP  P18 P18_c05.jpg scan_box=302,1160,765,1714 size=585x700 on=page.jpg
2026-12-01 15:26:09 UTC  CROP  P18 P18_c06.jpg scan_box=382,1355,745,1770 size=612x700 on=page.jpg
2026-12-01 15:26:09 UTC  CROP  P04 P04_c02.jpg scan_box=371,816,582,935 size=700x395
2026-12-01 15:26:10 UTC  CROP  P08 P08_c02.jpg scan_box=471,1317,678,1435 size=700x399 on=G03
2026-12-01 15:26:10 UTC  CROP  P05 P05_c06.jpg scan_box=392,932,633,1238 size=551x700
2026-12-01 15:26:11 UTC  CROP  P05 P05_c07.jpg scan_box=619,1052,735,1148 size=700x579
2026-12-01 15:26:11 UTC  CROP  P01 P01_c08.jpg scan_box=1435,347,1489,417 size=540x700
2026-12-01 15:29:34 UTC  READINGS  places=15 letters=23 seen_sha256=4c5f5a108abe2fe106504e7c07102a9796f0c6c1e19cf8cb9e0f46aa3eb36882
2026-12-01 15:30:11 UTC  CROP  P05 P05_c08.jpg scan_box=514,1154,808,1296 size=700x338
2026-12-01 15:32:56 UTC  APPLY-STOPPED  row P04: decided_by is 'HAND P04_c02 matches the joined opening parenthesis and i of P01_c02. The sole stroke after M leads continuously underneath to the insertion point. | Capital Pi, opening parent
2026-12-01 15:33:05 UTC  APPLY  places=15 changed=4 page_sha256=ae1351cef9f199349c592ac30c66653e2e7f95f0c2dd5a9af70d4a088407d9b3 answers_sha256=55c6214f2ee9a33bed74286bccec9fd0f05d8bf08ce4a03ec88b14f77b10c464 unknown_commands=0
2026-12-01 15:33:07 UTC  DONE  all conditions hold
2026-12-01 15:42:14 UTC  DONE  all conditions hold
```
