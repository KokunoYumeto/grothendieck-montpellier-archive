# How the run worked: Q123_01_123_005

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q123_01_123_005

Page: cote 123, scan 5. Written by tools/done.py from out/progress.log, 2026-12-03 11:51:56 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 30 place pictures, 2 `_his` pictures |
| step 2, cut with crop.py | 32 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

30 places listed.

| by choice | places |
|---|---|
| a letter | 18 |
| mine | 10 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 8 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 14 |

| confidence | places |
|---|---|
| high | 28 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 17 |
| kept, on a close-up | 17 |

Changed without a close-up: none.

## The log

```
2026-12-03 11:43:22 UTC  PLACES  places=30 pictures=4 his=2 placed_by_map=44
2026-12-03 11:45:20 UTC  CROP  P01 P01_c01.jpg scan_box=187,164,278,274 size=579x700
2026-12-03 11:45:20 UTC  CROP  P03 P03_c01.jpg scan_box=192,292,289,390 size=693x700
2026-12-03 11:45:20 UTC  CROP  P05 P05_c01.jpg scan_box=699,355,935,419 size=700x190
2026-12-03 11:45:21 UTC  CROP  P06 P06_c01.jpg scan_box=1531,354,1603,407 size=700x515
2026-12-03 11:45:21 UTC  CROP  P07 P07_c01.jpg scan_box=199,539,274,636 size=541x700
2026-12-03 11:45:21 UTC  CROP  P11 P11_c01.jpg scan_box=216,751,476,842 size=700x245
2026-12-03 11:45:21 UTC  CROP  P12 P12_c01.jpg scan_box=531,743,598,808 size=700x679
2026-12-03 11:45:21 UTC  CROP  P15 P15_c01.jpg scan_box=220,850,319,926 size=700x537
2026-12-03 11:45:21 UTC  CROP  P17 P17_c01.jpg scan_box=1240,804,1405,891 size=700x369
2026-12-03 11:45:22 UTC  CROP  P18 P18_c01.jpg scan_box=347,897,850,972 size=700x104
2026-12-03 11:45:22 UTC  CROP  P19 P19_c01.jpg scan_box=217,944,523,1020 size=700x174
2026-12-03 11:45:22 UTC  CROP  P20 P20_c01.jpg scan_box=218,1004,309,1074 size=700x538
2026-12-03 11:45:22 UTC  CROP  P21 P21_c01.jpg scan_box=548,971,784,1059 size=700x261
2026-12-03 11:45:22 UTC  CROP  P22 P22_c01.jpg scan_box=735,940,1359,1010 size=700x79
2026-12-03 11:45:22 UTC  CROP  P25 P25_c01.jpg scan_box=213,1128,291,1207 size=691x700
2026-12-03 11:45:23 UTC  CROP  P26 P26_c01.jpg scan_box=1518,1116,1592,1159 size=700x407 on=G03
2026-12-03 11:45:23 UTC  CROP  P27 P27_c01.jpg scan_box=407,1202,473,1255 size=700x562
2026-12-03 11:45:23 UTC  CROP  P29 P29_c01.jpg scan_box=1066,1151,1192,1204 size=700x294
2026-12-03 11:45:23 UTC  CROP  P30 P30_c01.jpg scan_box=1395,1140,1645,1228 size=700x246
2026-12-03 11:45:23 UTC  CROP  P31 P31_c01.jpg scan_box=1360,1280,1653,1390 size=700x263
2026-12-03 11:45:24 UTC  CROP  P32 P32_c01.jpg scan_box=221,1234,328,1323 size=700x582
2026-12-03 11:45:24 UTC  CROP  P33 P33_c01.jpg scan_box=646,1226,909,1292 size=700x176
2026-12-03 11:45:24 UTC  CROP  P35 P35_c01.jpg scan_box=372,1278,570,1350 size=700x255
2026-12-03 11:45:24 UTC  CROP  P36 P36_c01.jpg scan_box=221,1367,636,1477 size=700x186
2026-12-03 11:45:24 UTC  CROP  P37 P37_c01.jpg scan_box=225,1536,688,1740 size=700x308
2026-12-03 11:45:24 UTC  CROP  P38 P38_c01.jpg scan_box=606,1793,803,1849 size=700x199
2026-12-03 11:45:25 UTC  CROP  P42 P42_c01.jpg scan_box=1533,1796,1655,1860 size=700x367
2026-12-03 11:45:25 UTC  CROP  P45 P45_c01.jpg scan_box=17,1601,243,1780 size=700x554 on=G04
2026-12-03 11:46:35 UTC  CROP  P26 P26_c02.jpg scan_box=1291,1101,1399,1173 size=700x467
2026-12-03 11:46:35 UTC  CROP  P08 P08_c01.jpg scan_box=809,545,953,604 size=700x287
2026-12-03 11:46:35 UTC  CROP  P09 P09_c01.jpg scan_box=843,632,1041,712 size=700x283
2026-12-03 11:46:36 UTC  CROP  P37 P37_c02.jpg scan_box=225,1544,312,1640 size=634x700 on=G04
2026-12-03 11:47:22 UTC  READINGS  places=30 letters=59 seen_sha256=80604437f7d97f78ca9b886f84f67b5f37169d115711609d49952a0fbc03f997
2026-12-03 11:48:50 UTC  CROP  X01 X01_c01.jpg scan_box=1361,1234,1654,1296 size=700x148 on=G02
2026-12-03 11:48:50 UTC  CROP  X02 X02_c01.jpg scan_box=1197,1203,1345,1285 size=700x388 on=G03
2026-12-03 11:48:51 UTC  CROP  X03 X03_c01.jpg scan_box=748,1894,885,1988 size=700x480 on=G04
2026-12-03 11:48:51 UTC  CROP  X04 X04_c01.jpg scan_box=655,2007,1050,2114 size=700x190 on=G04
2026-12-03 11:51:34 UTC  APPLY  places=30 changed=17 page_sha256=0c49ea2e59067b8fb8f6f275dcd9d9e0be84cbf579b1c191c1c1ef25049d527c answers_sha256=13bb5bd46c148086df8604acaa08cc07b536a953cae7c13e8afaa788f3e17c60 unknown_commands=0
2026-12-03 11:51:34 UTC  DONE-NOT-YET  3 missing
2026-12-03 11:51:55 UTC  APPLY  places=30 changed=17 page_sha256=0c49ea2e59067b8fb8f6f275dcd9d9e0be84cbf579b1c191c1c1ef25049d527c answers_sha256=13bb5bd46c148086df8604acaa08cc07b536a953cae7c13e8afaa788f3e17c60 unknown_commands=0
2026-12-03 11:51:56 UTC  DONE  all conditions hold
```
