# How the run worked: FIXA76_77_019

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA76_77_019

Page: cote 77, scan 19. Written by tools/done.py from out/progress.log, 2026-12-01 15:45:03 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 30 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 2 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 1 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 9 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## The log

```
2026-12-01 15:15:57 UTC  PLACES  places=15 pictures=6 his=0 placed_by_map=14
2026-12-01 15:16:37 UTC  CROP  P01 P01_c01.jpg scan_box=256,44,790,157 size=700x148
2026-12-01 15:16:38 UTC  CROP  P01 P01_c02.jpg scan_box=956,47,1459,159 size=700x156
2026-12-01 15:16:38 UTC  CROP  P02 P02_c01.jpg scan_box=1157,174,1447,266 size=700x222
2026-12-01 15:16:38 UTC  CROP  P03 P03_c01.jpg scan_box=248,310,532,422 size=700x276
2026-12-01 15:16:38 UTC  CROP  P03 P03_c02.jpg scan_box=253,424,549,494 size=700x166
2026-12-01 15:16:38 UTC  CROP  P03 P03_c03.jpg scan_box=268,492,609,644 size=700x312
2026-12-01 15:16:38 UTC  CROP  P05 P05_c01.jpg scan_box=442,728,850,816 size=700x151
2026-12-01 15:16:38 UTC  CROP  P05 P05_c02.jpg scan_box=831,725,1157,811 size=700x185
2026-12-01 15:16:38 UTC  CROP  P08 P08_c01.jpg scan_box=604,842,968,935 size=700x179
2026-12-01 15:16:38 UTC  CROP  P09 P09_c01.jpg scan_box=596,886,768,968 size=700x334
2026-12-01 15:16:38 UTC  CROP  P10 P10_c01.jpg scan_box=751,923,836,986 size=700x519
2026-12-01 15:16:38 UTC  CROP  P11 P11_c01.jpg scan_box=820,882,1006,955 size=700x275
2026-12-01 15:16:38 UTC  CROP  P12 P12_c01.jpg scan_box=287,1018,665,1242 size=700x415
2026-12-01 15:16:38 UTC  CROP  P12 P12_c02.jpg scan_box=727,1087,1005,1218 size=700x330
2026-12-01 15:16:38 UTC  CROP  P12 P12_c03.jpg scan_box=1073,1051,1662,1182 size=700x156
2026-12-01 15:16:38 UTC  CROP  P13 P13_c01.jpg scan_box=302,1275,607,1454 size=700x411
2026-12-01 15:16:38 UTC  CROP  P13 P13_c02.jpg scan_box=1054,1269,1404,1411 size=700x284
2026-12-01 15:16:38 UTC  CROP  P14 P14_c01.jpg scan_box=640,1613,1368,1716 size=700x99
2026-12-01 15:16:38 UTC  CROP  P15 P15_c01.jpg scan_box=460,1940,891,2018 size=700x127
2026-12-01 15:16:38 UTC  CROP  P16 P16_c01.jpg scan_box=1198,1958,1338,2044 size=700x430
2026-12-01 15:16:38 UTC  CROP  P17 P17_c01.jpg scan_box=533,2133,891,2227 size=700x184
2026-12-01 15:16:38 UTC  CROP  P17 P17_c02.jpg scan_box=998,2125,1179,2228 size=700x398
2026-12-01 15:16:38 UTC  CROP  P19 P19_c01.jpg scan_box=15,1986,327,2337 size=622x700 on=page.jpg
2026-12-01 15:16:38 UTC  CROP  P19 P19_c02.jpg scan_box=191,1679,478,2090 size=489x700 on=page.jpg
2026-12-01 15:16:39 UTC  CROP  P19 P19_c03.jpg scan_box=75,1938,454,2333 size=672x700 on=page.jpg
2026-12-01 15:17:00 UTC  CROP  P19 P19_c04.jpg scan_box=15,1738,438,2329 size=501x700 on=page.jpg
2026-12-01 15:17:00 UTC  CROP  P13 P13_c03.jpg scan_box=307,1344,451,1454 size=700x535
2026-12-01 15:17:00 UTC  CROP  P12 P12_c04.jpg scan_box=289,1153,593,1234 size=700x187
2026-12-01 15:17:00 UTC  CROP  P11 P11_c02.jpg scan_box=861,874,1002,942 size=700x338
2026-12-01 15:17:00 UTC  CROP  P17 P17_c03.jpg scan_box=523,2145,627,2224 size=700x532
2026-12-01 15:17:42 UTC  READINGS  places=15 letters=28 seen_sha256=c3b922265433856a0510643c29983276521e5c33b150cbfebeb12716dcb80000
2026-12-01 15:18:04 UTC  CROP  P12 P12_c05.jpg scan_box=717,1159,996,1226 size=700x168
2026-12-01 15:18:05 UTC  CROP  P13 P13_c04.jpg scan_box=690,1278,887,1340 size=700x220
2026-12-01 15:18:05 UTC  CROP  P14 P14_c02.jpg scan_box=834,1620,1183,1716 size=700x193
2026-12-01 15:18:05 UTC  CROP  P15 P15_c02.jpg scan_box=856,1945,1000,2009 size=700x311
2026-12-01 15:18:05 UTC  CROP  P19 P19_c05.jpg scan_box=63,2018,419,2325 size=700x604 on=page.jpg
2026-12-01 15:19:18 UTC  APPLY  places=15 changed=8 page_sha256=be9b1a5c8d927b669d7f1f277829513972f2be2a66b21a48ed6725a5758cf0f2 answers_sha256=2add553c118d6dcbd0c8228debce00b8448caaa48051747675f83f08ee5c6658 unknown_commands=0
2026-12-01 15:19:19 UTC  DONE  all conditions hold
2026-12-01 15:45:03 UTC  DONE  all conditions hold
```
