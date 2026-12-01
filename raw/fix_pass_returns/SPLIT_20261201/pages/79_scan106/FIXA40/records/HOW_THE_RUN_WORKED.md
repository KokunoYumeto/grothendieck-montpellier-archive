# How the run worked: FIXA40_79_106

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA40_79_106

Page: cote 79, scan 106. Written by tools/done.py from out/progress.log, 2026-12-01 15:46:26 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| PLAIN | 1 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 8 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 15:14:28 UTC  PLACES  places=12 pictures=4 his=0 placed_by_map=12
2026-12-01 15:14:55 UTC  CROP  P01 P01_c01.jpg scan_box=1044,4,1148,67 size=700x424
2026-12-01 15:14:56 UTC  CROP  P02 P02_c01.jpg scan_box=809,20,1052,128 size=700x311
2026-12-01 15:14:56 UTC  CROP  P02 P02_c02.jpg scan_box=818,130,1057,250 size=700x351
2026-12-01 15:14:56 UTC  CROP  P02 P02_c03.jpg scan_box=1205,33,1337,111 size=700x414
2026-12-01 15:14:56 UTC  CROP  P02 P02_c04.jpg scan_box=1454,24,1662,115 size=700x306
2026-12-01 15:14:57 UTC  CROP  P02 P02_c05.jpg scan_box=1156,137,1522,216 size=700x151
2026-12-01 15:14:57 UTC  CROP  P02 P02_c06.jpg scan_box=1521,131,1673,224 size=700x428
2026-12-01 15:14:57 UTC  CROP  P03 P03_c01.jpg scan_box=328,313,456,390 size=700x421
2026-12-01 15:14:58 UTC  CROP  P05 P05_c01.jpg scan_box=832,543,1133,671 size=700x298
2026-12-01 15:14:58 UTC  CROP  P06 P06_c01.jpg scan_box=1027,772,1204,858 size=700x340
2026-12-01 15:15:00 UTC  CROP  P07 P07_c01.jpg scan_box=663,882,844,978 size=700x371
2026-12-01 15:15:04 UTC  CROP  P10 P10_c01.jpg scan_box=528,1199,945,1320 size=700x203
2026-12-01 15:15:08 UTC  CROP  P10 P10_c02.jpg scan_box=963,1191,1268,1292 size=700x232
2026-12-01 15:15:12 UTC  CROP  P10 P10_c03.jpg scan_box=1254,1155,1642,1269 size=700x206
2026-12-01 15:15:16 UTC  CROP  P11 P11_c01.jpg scan_box=865,1453,995,1536 size=700x447
2026-12-01 15:15:17 UTC  CROP  P12 P12_c01.jpg scan_box=689,1685,1105,1782 size=700x163
2026-12-01 15:15:19 UTC  CROP  P12 P12_c02.jpg scan_box=1159,1722,1414,1859 size=700x376
2026-12-01 15:15:21 UTC  CROP  P12 P12_c03.jpg scan_box=670,2022,881,2163 size=700x468
2026-12-01 15:15:26 UTC  CROP  P12 P12_c04.jpg scan_box=1412,1811,1645,1895 size=700x252
2026-12-01 15:15:42 UTC  READINGS  places=12 letters=23 seen_sha256=897f310fcc09f51926dbbf5e344117b1cd395e0f0da313939ad5298acaebdb9c
2026-12-01 15:16:04 UTC  CROP  P03 P03_c02.jpg scan_box=389,320,882,408 size=700x125
2026-12-01 15:16:05 UTC  CROP  P08 P08_c01.jpg scan_box=429,1034,607,1150 size=700x456
2026-12-01 15:16:06 UTC  CROP  P09 P09_c01.jpg scan_box=1042,972,1158,1047 size=700x453
2026-12-01 15:16:07 UTC  CROP  P12 P12_c05.jpg scan_box=1263,1797,1480,1894 size=700x313
2026-12-01 15:16:53 UTC  APPLY  places=12 changed=5 page_sha256=4bdd7d512175acc3c8650e6bf7a2c4fb9db024ceda3b962fd85926794116f3fc answers_sha256=4edb7d31324fef7fbc5d95dddddafaa87b330bff00781dd82d475aef2c8f7f5a unknown_commands=0
2026-12-01 15:17:09 UTC  DONE  all conditions hold
2026-12-01 15:46:26 UTC  DONE  all conditions hold
```
