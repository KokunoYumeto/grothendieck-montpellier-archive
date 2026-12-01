# How the run worked: FIXA66_83_098

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA66_83_098

Page: cote 83, scan 98. Written by tools/done.py from out/progress.log, 2026-12-01 15:43:56 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 42 |
| steps 3 and 4, cut with crop.py | 9 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 9 |
| low | 1 |
| medium | 7 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 15:34:39 UTC  PLACES  places=17 pictures=5 his=0 placed_by_map=15
2026-12-01 15:35:29 UTC  CROP  P02 P02_c01.jpg scan_box=818,128,1211,210 size=700x146
2026-12-01 15:35:30 UTC  CROP  P03 P03_c01.jpg scan_box=297,240,707,336 size=700x164
2026-12-01 15:35:30 UTC  CROP  P03 P03_c02.jpg scan_box=713,245,1094,324 size=700x145
2026-12-01 15:35:30 UTC  CROP  P04 P04_c01.jpg scan_box=468,345,777,447 size=700x231
2026-12-01 15:35:30 UTC  CROP  P05 P05_c01.jpg scan_box=829,350,1229,443 size=700x163
2026-12-01 15:35:30 UTC  CROP  P05 P05_c02.jpg scan_box=1228,343,1521,434 size=700x217
2026-12-01 15:35:30 UTC  CROP  P06 P06_c01.jpg scan_box=439,470,625,567 size=700x365
2026-12-01 15:35:30 UTC  CROP  P07 P07_c01.jpg scan_box=889,569,1066,658 size=700x352
2026-12-01 15:35:30 UTC  CROP  P08 P08_c01.jpg scan_box=1402,689,1514,767 size=700x488
2026-12-01 15:35:30 UTC  CROP  P09 P09_c01.jpg scan_box=545,821,815,953 size=700x342
2026-12-01 15:35:30 UTC  CROP  P10 P10_c01.jpg scan_box=1234,812,1553,919 size=700x235
2026-12-01 15:35:30 UTC  CROP  P11 P11_c01.jpg scan_box=312,967,1094,1089 size=700x109
2026-12-01 15:35:30 UTC  CROP  P12 P12_c01.jpg scan_box=309,1098,974,1248 size=700x158
2026-12-01 15:35:30 UTC  CROP  P15 P15_c01.jpg scan_box=1120,1471,1463,1586 size=700x235
2026-12-01 15:35:30 UTC  CROP  P17 P17_c01.jpg scan_box=813,1732,1052,1809 size=700x226
2026-12-01 15:35:30 UTC  CROP  P19 P19_c01.jpg scan_box=670,1900,1207,2008 size=700x141
2026-12-01 15:35:30 UTC  CROP  P21 P21_c01.jpg scan_box=320,2229,744,2317 size=700x145
2026-12-01 15:35:30 UTC  CROP  P22 P22_c01.jpg scan_box=11,1036,873,2126 size=554x700
2026-12-01 15:35:30 UTC  CROP  P23 P23_c01.jpg scan_box=17,1158,771,1836 size=700x629
2026-12-01 15:35:43 UTC  CROP  P02 P02_c02.jpg scan_box=959,139,1141,206 size=700x258
2026-12-01 15:35:43 UTC  CROP  P03 P03_c03.jpg scan_box=454,248,523,319 size=680x700
2026-12-01 15:35:43 UTC  CROP  P03 P03_c04.jpg scan_box=504,245,623,321 size=700x447
2026-12-01 15:35:43 UTC  CROP  P04 P04_c02.jpg scan_box=615,354,695,428 size=700x648
2026-12-01 15:35:43 UTC  CROP  P05 P05_c03.jpg scan_box=1259,349,1327,428 size=603x700
2026-12-01 15:35:44 UTC  CROP  P05 P05_c04.jpg scan_box=1419,341,1515,427 size=700x627
2026-12-01 15:35:44 UTC  CROP  P06 P06_c02.jpg scan_box=542,465,622,533 size=700x595
2026-12-01 15:35:44 UTC  CROP  P07 P07_c02.jpg scan_box=974,573,1066,646 size=700x555
2026-12-01 15:35:44 UTC  CROP  P09 P09_c02.jpg scan_box=763,815,999,933 size=700x350
2026-12-01 15:35:44 UTC  CROP  P10 P10_c02.jpg scan_box=1235,818,1303,886 size=700x700
2026-12-01 15:35:44 UTC  CROP  P12 P12_c02.jpg scan_box=502,1117,899,1214 size=700x171
2026-12-01 15:35:44 UTC  CROP  P15 P15_c02.jpg scan_box=1120,1481,1262,1578 size=700x478
2026-12-01 15:35:44 UTC  CROP  P19 P19_c02.jpg scan_box=751,1919,871,1996 size=700x449
2026-12-01 15:35:44 UTC  CROP  P19 P19_c03.jpg scan_box=997,1903,1075,1989 size=635x700
2026-12-01 15:35:44 UTC  CROP  P21 P21_c02.jpg scan_box=551,2249,688,2306 size=700x291
2026-12-01 15:35:44 UTC  CROP  P22 P22_c02.jpg scan_box=0,693,1036,2213 size=477x700
2026-12-01 15:35:44 UTC  CROP  P23 P23_c02.jpg scan_box=13,1115,772,2140 size=518x700
2026-12-01 15:36:29 UTC  CROP  P23 P23_c03.jpg scan_box=19,933,438,1535 size=487x700 on=page.jpg
2026-12-01 15:36:29 UTC  CROP  P23 P23_c04.jpg scan_box=382,741,817,1224 size=630x700 on=page.jpg
2026-12-01 15:36:29 UTC  CROP  P23 P23_c05.jpg scan_box=15,1344,502,1938 size=574x700 on=page.jpg
2026-12-01 15:36:29 UTC  CROP  P23 P23_c06.jpg scan_box=382,1104,861,1631 size=636x700 on=page.jpg
2026-12-01 15:36:29 UTC  CROP  P23 P23_c07.jpg scan_box=15,1750,506,2209 size=700x654 on=page.jpg
2026-12-01 15:36:29 UTC  CROP  P23 P23_c08.jpg scan_box=446,1363,849,1851 size=578x700 on=page.jpg
2026-12-01 15:37:22 UTC  READINGS  places=17 letters=27 seen_sha256=47cc9a88a12c142296e06e08b326849554a406ed43f47679a10f2599affe67f0
2026-12-01 15:37:47 UTC  CROP  P04 P04_c03.jpg scan_box=315,355,415,443 size=700x616
2026-12-01 15:37:47 UTC  CROP  P03 P03_c05.jpg scan_box=545,241,694,329 size=700x413
2026-12-01 15:37:47 UTC  CROP  P05 P05_c05.jpg scan_box=1254,342,1329,438 size=547x700
2026-12-01 15:37:47 UTC  CROP  P10 P10_c03.jpg scan_box=1257,814,1302,868 size=583x700
2026-12-01 15:37:47 UTC  CROP  P12 P12_c03.jpg scan_box=582,1132,696,1190 size=700x356
2026-12-01 15:37:47 UTC  CROP  P15 P15_c03.jpg scan_box=1120,1461,1456,1595 size=700x279
2026-12-01 15:37:48 UTC  CROP  P19 P19_c04.jpg scan_box=659,1893,1220,2029 size=700x170
2026-12-01 15:37:48 UTC  CROP  P21 P21_c03.jpg scan_box=597,2229,747,2318 size=700x415
2026-12-01 15:37:48 UTC  CROP  P09 P09_c03.jpg scan_box=768,844,837,916 size=671x700
2026-12-01 15:41:35 UTC  APPLY  places=17 changed=8 page_sha256=87e8cd5d2a737eef2aa6359f49970850c85bbdff3f63d14c131e8955389253d2 answers_sha256=4c78dc6935d1550cf3d3ab9d65202b9d9a30429082f7c72af83e48a3a2dbbeb5 unknown_commands=0
2026-12-01 15:42:32 UTC  APPLY  places=17 changed=8 page_sha256=87e8cd5d2a737eef2aa6359f49970850c85bbdff3f63d14c131e8955389253d2 answers_sha256=ff35756112c45c2e7eb7d628c226f62ed1334e9e1a87a2c555323b5370caa42c unknown_commands=0
2026-12-01 15:42:36 UTC  DONE  all conditions hold
2026-12-01 15:43:56 UTC  DONE  all conditions hold
```
