# How the run worked: P79_16_79_199

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_16_79_199

Page: cote 79, scan 199. Written by tools/done.py from out/progress.log, 2026-12-02 08:36:16 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 31 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 7 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 13 |
| low | 3 |
| medium | 5 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 12 |

Changed without a close-up: none.

## The log

```
2026-12-01 18:40:40 UTC  PLACES  places=21 pictures=7 his=0 placed_by_map=24
2026-12-01 18:41:33 UTC  CROP  P02 P02_c01.jpg scan_box=442,299,509,357 size=700x606
2026-12-01 18:41:34 UTC  CROP  P03 P03_c01.jpg scan_box=668,417,998,508 size=700x193
2026-12-01 18:41:34 UTC  CROP  P03 P03_c02.jpg scan_box=1050,413,1504,501 size=700x136
2026-12-01 18:41:35 UTC  CROP  P04 P04_c01.jpg scan_box=635,586,984,676 size=700x181
2026-12-01 18:41:36 UTC  CROP  P04 P04_c02.jpg scan_box=1127,567,1571,642 size=700x118
2026-12-01 18:41:37 UTC  CROP  P05 P05_c01.jpg scan_box=445,698,548,796 size=700x666
2026-12-01 18:41:37 UTC  CROP  P06 P06_c01.jpg scan_box=644,707,987,806 size=700x202
2026-12-01 18:41:38 UTC  CROP  P06 P06_c02.jpg scan_box=1053,686,1331,783 size=700x244
2026-12-01 18:41:38 UTC  CROP  P07 P07_c01.jpg scan_box=269,814,650,916 size=700x187
2026-12-01 18:41:38 UTC  CROP  P08 P08_c01.jpg scan_box=654,901,1027,965 size=700x120
2026-12-01 18:41:39 UTC  CROP  P08 P08_c02.jpg scan_box=663,953,1179,1022 size=700x94
2026-12-01 18:41:39 UTC  CROP  P09 P09_c01.jpg scan_box=268,1048,596,1108 size=700x128
2026-12-01 18:41:39 UTC  CROP  P10 P10_c01.jpg scan_box=837,1011,1144,1074 size=700x144
2026-12-01 18:41:40 UTC  CROP  P12 P12_c01.jpg scan_box=1414,980,1617,1068 size=700x303
2026-12-01 18:41:40 UTC  CROP  P13 P13_c01.jpg scan_box=439,1111,514,1178 size=700x625
2026-12-01 18:41:40 UTC  CROP  P14 P14_c01.jpg scan_box=627,1160,1061,1241 size=700x131
2026-12-01 18:41:41 UTC  CROP  P14 P14_c02.jpg scan_box=1098,1134,1574,1232 size=700x144
2026-12-01 18:41:42 UTC  CROP  P15 P15_c01.jpg scan_box=652,1318,1060,1406 size=700x151
2026-12-01 18:41:43 UTC  CROP  P15 P15_c02.jpg scan_box=1216,1283,1513,1357 size=700x174
2026-12-01 18:41:43 UTC  CROP  P16 P16_c01.jpg scan_box=613,1488,985,1582 size=700x177
2026-12-01 18:41:44 UTC  CROP  P17 P17_c01.jpg scan_box=532,1652,745,1740 size=700x289
2026-12-01 18:41:44 UTC  CROP  P17 P17_c02.jpg scan_box=974,1601,1312,1702 size=700x209
2026-12-01 18:41:45 UTC  CROP  P19 P19_c01.jpg scan_box=494,1782,1115,1880 size=700x110
2026-12-01 18:41:45 UTC  CROP  P20 P20_c01.jpg scan_box=679,1830,996,1914 size=700x185
2026-12-01 18:41:46 UTC  CROP  P21 P21_c01.jpg scan_box=546,1915,886,2005 size=700x185
2026-12-01 18:41:46 UTC  CROP  P22 P22_c01.jpg scan_box=1051,1892,1132,1966 size=700x640
2026-12-01 18:41:47 UTC  CROP  P23 P23_c01.jpg scan_box=1276,1873,1446,1951 size=700x321
2026-12-01 18:41:47 UTC  CROP  P24 P24_c01.jpg scan_box=623,2066,1058,2140 size=700x119
2026-12-01 18:41:47 UTC  CROP  P24 P24_c02.jpg scan_box=595,2136,1044,2278 size=700x221
2026-12-01 18:41:48 UTC  CROP  P25 P25_c01.jpg scan_box=18,475,284,744 size=692x700
2026-12-01 18:41:49 UTC  CROP  P25 P25_c02.jpg scan_box=18,656,387,1101 size=580x700
2026-12-01 18:42:52 UTC  READINGS  places=21 letters=42 seen_sha256=d2652ee48c7bc81c12abdc57c362653c3730a0dce667d420d4392ab4a5620d1c
2026-12-01 18:43:22 UTC  CROP  P05 P05_c02.jpg scan_box=234,674,569,793 size=700x249
2026-12-02 08:09:00 UTC  APPLY  places=21 changed=9 page_sha256=e291856e419018e5c5fb6be3f0d272150e44d64c53b215fe506843f7b1815fb3 answers_sha256=ec895c12066e76dc9d0905da221d428529798a7d0bc010bab1f9efee7068558d unknown_commands=0
2026-12-02 08:09:01 UTC  DONE  all conditions hold
2026-12-02 08:36:16 UTC  DONE  all conditions hold
```
