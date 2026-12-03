# How the run worked: Q29_04_29_191

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q29_04_29_191

Page: cote 29, scan 191. Written by tools/done.py from out/progress.log, 2026-12-03 12:35:50 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 37 place pictures, 4 `_his` pictures |
| step 2, cut with crop.py | 39 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

37 places listed.

| by choice | places |
|---|---|
| a letter | 24 |
| open | 13 |

| decided by | places |
|---|---|
| INK | 10 |
| PAGE | 3 |
| SENSE | 2 |
| SKELETON | 7 |
| STROKE | 15 |

| confidence | places |
|---|---|
| high | 24 |
| low | 2 |
| medium | 11 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 31 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:27:00 UTC  PLACES  places=37 pictures=5 his=4 placed_by_map=65
2026-12-03 12:28:14 UTC  CROP  P01 P01_c01.jpg scan_box=362,54,769,127 size=700x126
2026-12-03 12:28:14 UTC  CROP  P01 P01_c02.jpg scan_box=747,53,1072,124 size=700x153
2026-12-03 12:28:14 UTC  CROP  P02 P02_c01.jpg scan_box=209,176,367,235 size=700x261
2026-12-03 12:28:15 UTC  CROP  P03 P03_c01.jpg scan_box=679,165,1022,253 size=700x180
2026-12-03 12:28:15 UTC  CROP  P04 P04_c01.jpg scan_box=1461,180,1595,261 size=700x423
2026-12-03 12:28:15 UTC  CROP  P05 P05_c01.jpg scan_box=736,236,966,306 size=700x213
2026-12-03 12:28:15 UTC  CROP  P08 P08_c01.jpg scan_box=576,356,904,436 size=700x171 on=G02
2026-12-03 12:28:15 UTC  CROP  P11 P11_c01.jpg scan_box=576,440,810,507 size=700x200
2026-12-03 12:28:15 UTC  CROP  P13 P13_c01.jpg scan_box=1329,440,1406,510 size=700x636
2026-12-03 12:28:16 UTC  CROP  P14 P14_c01.jpg scan_box=1364,441,1648,514 size=700x180
2026-12-03 12:28:16 UTC  CROP  P18 P18_c01.jpg scan_box=980,489,1060,560 size=700x621
2026-12-03 12:28:16 UTC  CROP  P19 P19_c01.jpg scan_box=1065,492,1114,560 size=504x700
2026-12-03 12:28:16 UTC  CROP  P20 P20_c01.jpg scan_box=1429,503,1604,583 size=700x320
2026-12-03 12:28:16 UTC  CROP  P24 P24_c01.jpg scan_box=605,713,767,833 size=700x519
2026-12-03 12:28:16 UTC  CROP  P24 P24_c02.jpg scan_box=1076,851,1665,937 size=700x102
2026-12-03 12:28:16 UTC  CROP  P25 P25_c01.jpg scan_box=215,817,769,952 size=700x171
2026-12-03 12:28:17 UTC  CROP  P27 P27_c01.jpg scan_box=217,947,619,1050 size=700x179
2026-12-03 12:28:17 UTC  CROP  P30 P30_c01.jpg scan_box=223,1031,515,1096 size=700x156
2026-12-03 12:28:17 UTC  CROP  P32 P32_c01.jpg scan_box=1320,982,1645,1055 size=700x157
2026-12-03 12:28:17 UTC  CROP  P33 P33_c01.jpg scan_box=340,1077,575,1152 size=700x223
2026-12-03 12:28:17 UTC  CROP  P35 P35_c01.jpg scan_box=1109,1073,1407,1150 size=700x181
2026-12-03 12:29:17 UTC  CROP  P16 P16_c01.jpg scan_box=848,503,917,578 size=644x700
2026-12-03 12:29:17 UTC  CROP  P20 P20_c02.jpg scan_box=187,581,450,658 size=700x205
2026-12-03 12:29:17 UTC  CROP  P24 P24_c03.jpg scan_box=678,847,1127,950 size=700x161
2026-12-03 12:29:17 UTC  CROP  P25 P25_c02.jpg scan_box=813,799,1114,876 size=700x179
2026-12-03 12:29:17 UTC  CROP  P37 P37_c01.jpg scan_box=1341,1171,1539,1283 size=700x396 on=G04
2026-12-03 12:29:18 UTC  CROP  P38 P38_c01.jpg scan_box=996,1255,1417,1363 size=700x180
2026-12-03 12:29:18 UTC  CROP  P40 P40_c01.jpg scan_box=221,1412,889,1556 size=700x151
2026-12-03 12:29:18 UTC  CROP  P47 P47_c01.jpg scan_box=215,1684,386,1749 size=700x266
2026-12-03 12:29:18 UTC  CROP  P51 P51_c01.jpg scan_box=304,1707,427,1798 size=700x518 on=G05
2026-12-03 12:29:18 UTC  CROP  P57 P57_c01.jpg scan_box=472,1905,527,1963 size=664x700
2026-12-03 12:29:18 UTC  CROP  P58 P58_c01.jpg scan_box=811,1872,991,1956 size=700x327
2026-12-03 12:29:19 UTC  CROP  P62 P62_c01.jpg scan_box=1289,1941,1670,2027 size=700x158
2026-12-03 12:29:19 UTC  CROP  P65 P65_c01.jpg scan_box=1549,2052,1664,2125 size=700x444
2026-12-03 12:29:19 UTC  CROP  P66 P66_c01.jpg scan_box=19,289,234,475 size=700x606 on=G01
2026-12-03 12:29:19 UTC  CROP  P67 P67_c01.jpg scan_box=15,769,205,1066 size=448x700 on=G02
2026-12-03 12:29:19 UTC  CROP  P68 P68_c01.jpg scan_box=20,1632,228,1771 size=700x468 on=G05
2026-12-03 12:29:19 UTC  CROP  P69 P69_c01.jpg scan_box=16,1765,218,1902 size=700x475 on=G05
2026-12-03 12:29:20 UTC  CROP  P70 P70_c01.jpg scan_box=14,1948,270,2126 size=700x487 on=G05
2026-12-03 12:30:46 UTC  READINGS  places=37 letters=74 seen_sha256=6048b3a13349c20351483cd534101caf0587f2bab558f39941f8e1acab9f6da3
2026-12-03 12:32:31 UTC  CROP  P24 P24_c04.jpg scan_box=1159,869,1671,956 size=700x119
2026-12-03 12:32:31 UTC  CROP  P62 P62_c02.jpg scan_box=1438,1955,1671,2055 size=700x300
2026-12-03 12:32:31 UTC  CROP  X01 X01_c01.jpg scan_box=290,820,394,873 size=700x357 on=G03
2026-12-03 12:32:32 UTC  CROP  P66 P66_c02.jpg scan_box=19,320,210,386 size=700x242 on=G01
2026-12-03 12:35:49 UTC  APPLY  places=37 changed=3 page_sha256=6436b51c79596a5020f9bdb913fb6c3b968a840591b6239b7ee9fe42d1fe464e answers_sha256=48610f71e6d3648e4b6a74818834a4ab1c464dda790f97e7f01a2d94c3212242 unknown_commands=0
2026-12-03 12:35:50 UTC  DONE  all conditions hold
```
