# How the run worked: Q137_12_137_056

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q137_12_137_056

Page: cote 137, scan 56. Written by tools/done.py from out/progress.log, 2026-12-03 14:24:52 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 27 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 32 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

27 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 9 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SKELETON | 8 |
| STROKE | 14 |

| confidence | places |
|---|---|
| high | 23 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 18 |
| kept, on a close-up | 11 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:15:48 UTC  PLACES  places=27 pictures=5 his=0 placed_by_map=31
2026-12-03 14:17:23 UTC  CROP  P01 P01_c01.jpg scan_box=839,58,911,128 size=700x681
2026-12-03 14:17:23 UTC  CROP  P02 P02_c01.jpg scan_box=644,157,740,251 size=700x685
2026-12-03 14:17:23 UTC  CROP  P02 P02_c02.jpg scan_box=831,156,1035,245 size=700x305
2026-12-03 14:17:23 UTC  CROP  P03 P03_c01.jpg scan_box=742,241,1020,335 size=700x237
2026-12-03 14:17:23 UTC  CROP  P04 P04_c01.jpg scan_box=578,349,655,414 size=700x591
2026-12-03 14:17:24 UTC  CROP  P05 P05_c01.jpg scan_box=534,476,639,552 size=700x507
2026-12-03 14:17:24 UTC  CROP  P06 P06_c01.jpg scan_box=740,483,1035,558 size=700x178
2026-12-03 14:17:24 UTC  CROP  P07 P07_c01.jpg scan_box=288,650,365,723 size=700x664
2026-12-03 14:17:24 UTC  CROP  P09 P09_c01.jpg scan_box=710,777,900,841 size=700x236
2026-12-03 14:17:24 UTC  CROP  P10 P10_c01.jpg scan_box=1089,754,1233,831 size=700x374
2026-12-03 14:17:24 UTC  CROP  P11 P11_c01.jpg scan_box=807,846,931,923 size=700x435
2026-12-03 14:17:25 UTC  CROP  P11 P11_c02.jpg scan_box=992,842,1192,941 size=700x346
2026-12-03 14:17:25 UTC  CROP  P12 P12_c01.jpg scan_box=707,946,839,1012 size=700x350
2026-12-03 14:17:25 UTC  CROP  P13 P13_c01.jpg scan_box=898,993,1314,1085 size=700x155
2026-12-03 14:17:25 UTC  CROP  P14 P14_c01.jpg scan_box=311,1200,517,1290 size=700x306
2026-12-03 14:17:25 UTC  CROP  P14 P14_c02.jpg scan_box=906,1184,1269,1332 size=700x285
2026-12-03 14:17:25 UTC  CROP  P15 P15_c01.jpg scan_box=456,1331,916,1413 size=700x125
2026-12-03 14:17:25 UTC  CROP  P16 P16_c01.jpg scan_box=639,1442,733,1507 size=700x484
2026-12-03 14:17:26 UTC  CROP  P17 P17_c01.jpg scan_box=575,1526,675,1591 size=700x455
2026-12-03 14:17:26 UTC  CROP  P18 P18_c01.jpg scan_box=1104,1459,1496,1542 size=700x148
2026-12-03 14:17:26 UTC  CROP  P20 P20_c01.jpg scan_box=564,1682,731,1756 size=700x310
2026-12-03 14:17:26 UTC  CROP  P22 P22_c01.jpg scan_box=1213,1614,1358,1690 size=700x367
2026-12-03 14:17:26 UTC  CROP  P23 P23_c01.jpg scan_box=350,1785,575,1858 size=700x227 on=G05
2026-12-03 14:17:26 UTC  CROP  P24 P24_c01.jpg scan_box=686,1740,756,1818 size=628x700
2026-12-03 14:17:26 UTC  CROP  P26 P26_c01.jpg scan_box=1333,1692,1440,1766 size=700x484
2026-12-03 14:17:27 UTC  CROP  P27 P27_c01.jpg scan_box=627,1916,911,2008 size=700x227
2026-12-03 14:17:27 UTC  CROP  P28 P28_c01.jpg scan_box=1196,1908,1470,2044 size=700x347
2026-12-03 14:17:27 UTC  CROP  P31 P31_c01.jpg scan_box=1164,2072,1281,2155 size=700x497
2026-12-03 14:17:27 UTC  CROP  P32 P32_c01.jpg scan_box=1282,2138,1443,2201 size=700x274 on=G05
2026-12-03 14:18:45 UTC  CROP  P13 P13_c02.jpg scan_box=1001,1020,1158,1086 size=700x294
2026-12-03 14:18:46 UTC  CROP  P20 P20_c02.jpg scan_box=496,1685,611,1765 size=700x487
2026-12-03 14:18:46 UTC  CROP  P28 P28_c02.jpg scan_box=1205,1937,1279,1999 size=700x586
2026-12-03 14:19:49 UTC  READINGS  places=27 letters=51 seen_sha256=4443eca14afec57d31d42fb1e6be7c12e3809a9fb5c9daee47ca40adb74ab99c
2026-12-03 14:22:56 UTC  CROP  X01 X01_c01.jpg scan_box=497,1690,613,1763 size=700x441 on=G04
2026-12-03 14:22:57 UTC  CROP  X03 X03_c01.jpg scan_box=654,2084,803,2163 size=700x371 on=G05
2026-12-03 14:22:57 UTC  CROP  X02 X02_c01.jpg scan_box=1203,1908,1459,2063 size=700x424 on=G05
2026-12-03 14:24:51 UTC  APPLY  places=27 changed=18 page_sha256=149147de32670749f33795b40998f0961e5e2b5db9d86e73c5dcaf51ccae3319 answers_sha256=c4f63ea1168785385f3ebbeb4e6475437eb83fbb91dc1e3378279f7d83c5bd31 unknown_commands=0
2026-12-03 14:24:52 UTC  DONE  all conditions hold
```
