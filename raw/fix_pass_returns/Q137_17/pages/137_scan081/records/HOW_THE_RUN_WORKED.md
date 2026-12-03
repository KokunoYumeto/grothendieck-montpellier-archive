# How the run worked: Q137_17_137_081

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q137_17_137_081

Page: cote 137, scan 81. Written by tools/done.py from out/progress.log, 2026-12-03 12:11:53 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 10 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 4 |
| PLAIN | 1 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 15 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:04:43 UTC  PLACES  places=22 pictures=6 his=0 placed_by_map=22
2026-12-03 12:06:00 UTC  CROP  P01 P01_c01.jpg scan_box=577,184,1038,265 size=700x123
2026-12-03 12:06:00 UTC  CROP  P02 P02_c01.jpg scan_box=860,257,972,314 size=700x356
2026-12-03 12:06:01 UTC  CROP  P03 P03_c01.jpg scan_box=442,376,867,446 size=700x115
2026-12-03 12:06:01 UTC  CROP  P04 P04_c01.jpg scan_box=562,562,710,666 size=700x492 on=page.jpg
2026-12-03 12:06:01 UTC  CROP  P05 P05_c01.jpg scan_box=728,544,1320,669 size=700x148 on=page.jpg
2026-12-03 12:06:01 UTC  CROP  P06 P06_c01.jpg scan_box=131,764,655,848 size=700x112
2026-12-03 12:06:01 UTC  CROP  P08 P08_c01.jpg scan_box=189,850,502,926 size=700x170
2026-12-03 12:06:01 UTC  CROP  P10 P10_c01.jpg scan_box=280,929,701,1006 size=700x128
2026-12-03 12:06:01 UTC  CROP  P11 P11_c01.jpg scan_box=690,935,915,1028 size=700x289 on=G02
2026-12-03 12:06:02 UTC  CROP  P12 P12_c01.jpg scan_box=1055,981,1349,1057 size=700x181 on=G02
2026-12-03 12:06:02 UTC  CROP  P13 P13_c01.jpg scan_box=443,1089,773,1159 size=700x148
2026-12-03 12:06:02 UTC  CROP  P13 P13_c02.jpg scan_box=873,1086,1090,1167 size=700x261
2026-12-03 12:06:02 UTC  CROP  P14 P14_c01.jpg scan_box=698,1351,988,1432 size=700x196 on=G03
2026-12-03 12:06:02 UTC  CROP  P15 P15_c01.jpg scan_box=489,1518,701,1593 size=700x248
2026-12-03 12:06:02 UTC  CROP  P16 P16_c01.jpg scan_box=571,1514,648,1570 size=700x509
2026-12-03 12:06:03 UTC  CROP  P16 P16_c02.jpg scan_box=864,1485,1001,1573 size=700x450
2026-12-03 12:06:03 UTC  CROP  P17 P17_c01.jpg scan_box=624,1769,753,1855 size=700x467
2026-12-03 12:06:03 UTC  CROP  P17 P17_c02.jpg scan_box=378,1867,526,1959 size=700x435
2026-12-03 12:06:03 UTC  CROP  P17 P17_c03.jpg scan_box=717,1875,887,1967 size=700x379
2026-12-03 12:06:03 UTC  CROP  P17 P17_c04.jpg scan_box=631,1957,775,2041 size=700x408
2026-12-03 12:06:03 UTC  CROP  P19 P19_c01.jpg scan_box=674,2069,847,2125 size=700x227
2026-12-03 12:06:04 UTC  CROP  P20 P20_c01.jpg scan_box=851,2079,920,2128 size=700x497
2026-12-03 12:06:04 UTC  CROP  P21 P21_c01.jpg scan_box=269,2128,568,2193 size=700x152
2026-12-03 12:06:04 UTC  CROP  P22 P22_c01.jpg scan_box=590,2127,786,2184 size=700x204
2026-12-03 12:06:04 UTC  CROP  P23 P23_c01.jpg scan_box=827,2121,1004,2183 size=700x245
2026-12-03 12:06:04 UTC  CROP  P24 P24_c01.jpg scan_box=14,772,385,1009 size=700x447 on=G02
2026-12-03 12:06:04 UTC  CROP  P25 P25_c01.jpg scan_box=5,927,321,1205 size=700x616 on=G02
2026-12-03 12:08:16 UTC  READINGS  places=22 letters=40 seen_sha256=0c93d92485813d22b26eb11356463179cad1ac1ca4243c95d4d5db8189a12369
2026-12-03 12:09:44 UTC  CROP  X01 X01_c01.jpg scan_box=1226,1184,1379,1251 size=700x307 on=G02
2026-12-03 12:11:53 UTC  APPLY  places=22 changed=15 page_sha256=ad4a70b652162e829455e81a86d0785a9aa63d98337316a90774cc13fc7dfeaa answers_sha256=48ff4a691d394aab5ab98e619ef5b4bd438e382000fdf96a285f4b170a1d157d unknown_commands=0
2026-12-03 12:11:53 UTC  DONE  all conditions hold
```
