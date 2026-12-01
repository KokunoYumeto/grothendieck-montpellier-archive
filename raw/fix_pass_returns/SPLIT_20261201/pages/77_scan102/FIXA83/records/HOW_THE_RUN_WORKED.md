# How the run worked: FIXA83_77_102

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA83_77_102

Page: cote 77, scan 102. Written by tools/done.py from out/progress.log, 2026-12-01 15:28:57 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 36 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 2 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| SKELETON | 4 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 7 |
| medium | 5 |

Flags (out/flags.tsv): 3.

## The log

```
2026-12-01 15:25:09 UTC  PLACES  places=12 pictures=4 his=0 placed_by_map=12
2026-12-01 15:25:22 UTC  CROP  P02 P02_c01.jpg scan_box=274,62,494,156 size=700x299
2026-12-01 15:25:22 UTC  CROP  P02 P02_c02.jpg scan_box=508,52,716,157 size=700x353
2026-12-01 15:25:22 UTC  CROP  P03 P03_c01.jpg scan_box=497,117,804,230 size=700x258
2026-12-01 15:25:22 UTC  CROP  P03 P03_c02.jpg scan_box=1011,84,1498,234 size=700x216
2026-12-01 15:25:22 UTC  CROP  P03 P03_c03.jpg scan_box=222,326,557,418 size=700x192
2026-12-01 15:25:22 UTC  CROP  P03 P03_c04.jpg scan_box=580,326,984,435 size=700x189
2026-12-01 15:25:22 UTC  CROP  P03 P03_c05.jpg scan_box=256,439,703,529 size=700x141
2026-12-01 15:25:22 UTC  CROP  P03 P03_c06.jpg scan_box=790,406,1302,519 size=700x154
2026-12-01 15:25:22 UTC  CROP  P03 P03_c07.jpg scan_box=242,519,871,649 size=700x145
2026-12-01 15:25:22 UTC  CROP  P04 P04_c01.jpg scan_box=288,680,426,779 size=700x502
2026-12-01 15:25:22 UTC  CROP  P04 P04_c02.jpg scan_box=478,635,808,773 size=700x293
2026-12-01 15:25:23 UTC  CROP  P04 P04_c03.jpg scan_box=823,656,1133,753 size=700x219
2026-12-01 15:25:40 UTC  CROP  P04 P04_c04.jpg scan_box=1130,637,1460,751 size=700x242
2026-12-01 15:25:40 UTC  CROP  P04 P04_c05.jpg scan_box=388,822,573,956 size=700x507
2026-12-01 15:25:40 UTC  CROP  P04 P04_c06.jpg scan_box=557,830,834,923 size=700x235
2026-12-01 15:25:40 UTC  CROP  P05 P05_c01.jpg scan_box=382,1012,617,1129 size=700x349
2026-12-01 15:25:40 UTC  CROP  P05 P05_c02.jpg scan_box=559,986,871,1109 size=700x276
2026-12-01 15:25:40 UTC  CROP  P06 P06_c01.jpg scan_box=271,1103,733,1186 size=700x126
2026-12-01 15:25:40 UTC  CROP  P08 P08_c01.jpg scan_box=1041,1093,1184,1181 size=700x431
2026-12-01 15:25:40 UTC  CROP  P09 P09_c01.jpg scan_box=579,1148,1022,1242 size=700x149
2026-12-01 15:25:40 UTC  CROP  P09 P09_c02.jpg scan_box=986,1128,1235,1234 size=700x298
2026-12-01 15:25:40 UTC  CROP  P09 P09_c03.jpg scan_box=1120,1237,1551,1321 size=700x136
2026-12-01 15:25:40 UTC  CROP  P09 P09_c04.jpg scan_box=289,1320,666,1405 size=700x158
2026-12-01 15:25:40 UTC  CROP  P09 P09_c05.jpg scan_box=574,1320,1019,1407 size=700x137
2026-12-01 15:25:58 UTC  CROP  P06 P06_c02.jpg scan_box=599,1104,739,1173 size=700x345
2026-12-01 15:25:58 UTC  CROP  P08 P08_c02.jpg scan_box=1041,1097,1378,1184 size=700x181
2026-12-01 15:25:58 UTC  CROP  P09 P09_c06.jpg scan_box=289,1403,738,1530 size=700x198
2026-12-01 15:25:58 UTC  CROP  P10 P10_c01.jpg scan_box=328,1514,760,1640 size=700x204
2026-12-01 15:25:58 UTC  CROP  P10 P10_c02.jpg scan_box=892,1479,1519,1596 size=700x131
2026-12-01 15:25:58 UTC  CROP  P10 P10_c03.jpg scan_box=919,1571,1162,1652 size=700x233
2026-12-01 15:25:58 UTC  CROP  P11 P11_c01.jpg scan_box=391,1689,853,1781 size=700x139
2026-12-01 15:25:58 UTC  CROP  P13 P13_c01.jpg scan_box=822,1736,1103,1874 size=700x344
2026-12-01 15:25:58 UTC  CROP  P13 P13_c02.jpg scan_box=1022,1730,1238,1842 size=700x363
2026-12-01 15:25:58 UTC  CROP  P13 P13_c03.jpg scan_box=1202,1720,1471,1831 size=700x289
2026-12-01 15:25:58 UTC  CROP  P15 P15_c01.jpg scan_box=810,1862,1118,1948 size=700x195
2026-12-01 15:25:58 UTC  CROP  P16 P16_c01.jpg scan_box=1339,1867,1604,1952 size=700x225
2026-12-01 15:26:58 UTC  READINGS  places=12 letters=22 seen_sha256=de4eb37411e5dcff6a2b7f9802785d1d89a2c6506c85710326896f6613f15e30
2026-12-01 15:28:56 UTC  APPLY  places=12 changed=4 page_sha256=7ede5524d9367d10edc2f0ac68918dffe5aeb935123ca034db8ff07d19c946cc answers_sha256=303bb12ae79928832d0d7bf66779a5d2e4f5a7d60676ec80c57092eb656ae430 unknown_commands=0
2026-12-01 15:28:57 UTC  DONE  all conditions hold
```
