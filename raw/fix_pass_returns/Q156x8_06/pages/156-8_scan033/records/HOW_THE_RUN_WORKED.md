# How the run worked: Q156x8_06_156-8_033

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x8_06_156-8_033

Page: cote 156-8, scan 33. Written by tools/done.py from out/progress.log, 2026-12-03 09:11:39 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 5 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 15 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 7 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 09:06:13 UTC  PLACES  places=19 pictures=5 his=0 placed_by_map=21
2026-12-03 09:07:03 UTC  CROP  P01 P01_c01.jpg scan_box=652,22,738,110 size=684x700
2026-12-03 09:07:03 UTC  CROP  P02 P02_c01.jpg scan_box=664,28,735,108 size=621x700
2026-12-03 09:07:03 UTC  CROP  P03 P03_c01.jpg scan_box=1353,130,1460,225 size=700x621
2026-12-03 09:07:03 UTC  CROP  P04 P04_c01.jpg scan_box=735,264,1073,354 size=700x186
2026-12-03 09:07:03 UTC  CROP  P06 P06_c01.jpg scan_box=927,369,1039,446 size=700x481
2026-12-03 09:07:03 UTC  CROP  P10 P10_c01.jpg scan_box=1368,553,1586,636 size=700x267
2026-12-03 09:07:04 UTC  CROP  P11 P11_c01.jpg scan_box=1280,773,1453,842 size=700x279
2026-12-03 09:07:04 UTC  CROP  P13 P13_c01.jpg scan_box=1041,916,1241,1000 size=700x294
2026-12-03 09:07:04 UTC  CROP  P14 P14_c01.jpg scan_box=587,1086,846,1168 size=700x222
2026-12-03 09:07:04 UTC  CROP  P16 P16_c01.jpg scan_box=1465,1133,1595,1221 size=700x474
2026-12-03 09:07:04 UTC  CROP  P17 P17_c01.jpg scan_box=530,1332,733,1412 size=700x276
2026-12-03 09:07:04 UTC  CROP  P17 P17_c02.jpg scan_box=976,1310,1341,1429 size=700x228
2026-12-03 09:07:04 UTC  CROP  P18 P18_c01.jpg scan_box=553,1445,861,1538 size=700x211
2026-12-03 09:07:05 UTC  CROP  P19 P19_c01.jpg scan_box=883,1438,1172,1526 size=700x213
2026-12-03 09:07:05 UTC  CROP  P20 P20_c01.jpg scan_box=153,1645,674,1904 size=700x348
2026-12-03 09:07:05 UTC  CROP  P20 P20_c02.jpg scan_box=546,1642,1177,1870 size=700x253
2026-12-03 09:07:05 UTC  CROP  P21 P21_c01.jpg scan_box=922,2162,1557,2270 size=700x119
2026-12-03 09:07:05 UTC  CROP  P22 P22_c01.jpg scan_box=11,95,478,654 size=585x700 on=page.jpg
2026-12-03 09:07:05 UTC  CROP  P22 P22_c02.jpg scan_box=19,331,439,703 size=700x620 on=G02
2026-12-03 09:07:05 UTC  CROP  P23 P23_c01.jpg scan_box=1066,2258,1605,2347 size=700x116 on=G05
2026-12-03 09:08:19 UTC  CROP  P20 P20_c03.jpg scan_box=520,1944,1134,2087 size=700x163
2026-12-03 09:08:20 UTC  CROP  P22 P22_c03.jpg scan_box=215,99,462,446 size=498x700 on=page.jpg
2026-12-03 09:08:20 UTC  CROP  P15 P15_c01.jpg scan_box=840,1161,987,1242 size=700x386
2026-12-03 09:08:59 UTC  READINGS  places=19 letters=35 seen_sha256=18c4757ac1d8a645c3071fd5364470800921a9af5e60dedaf625878945eb8d85
2026-12-03 09:10:11 UTC  CROP  X01 X01_c01.jpg scan_box=989,559,1216,661 size=700x315 on=G02
2026-12-03 09:11:39 UTC  APPLY  places=19 changed=12 page_sha256=3a96927010f8be212a2b77377451759d8fdd7825746791e44d487e274af50bda answers_sha256=92f35103b2da50956be4e07b4d4719414d2f3326e20d1114dad0342cfb617070 unknown_commands=0
2026-12-03 09:11:39 UTC  DONE  all conditions hold
```
