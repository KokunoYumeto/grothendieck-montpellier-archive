# How the run worked: Q156x9_23_156-9_118

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x9_23_156-9_118

Page: cote 156-9, scan 118. Written by tools/done.py from out/progress.log, 2026-12-03 14:38:26 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 25 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 28 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

25 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 14 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 3 |
| SENSE | 5 |
| SKELETON | 2 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 17 |
| low | 1 |
| medium | 7 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 19 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:20:16 UTC  PLACES  places=25 pictures=4 his=0 placed_by_map=27
2026-12-03 14:21:25 UTC  CROP  P01 P01_c01.jpg scan_box=255,336,330,419 size=633x700
2026-12-03 14:21:25 UTC  CROP  P02 P02_c01.jpg scan_box=363,323,436,416 size=549x700
2026-12-03 14:21:25 UTC  CROP  P03 P03_c01.jpg scan_box=545,313,668,414 size=700x575
2026-12-03 14:21:26 UTC  CROP  P03 P03_c02.jpg scan_box=668,310,853,436 size=700x477
2026-12-03 14:21:26 UTC  CROP  P04 P04_c01.jpg scan_box=248,594,513,687 size=700x246
2026-12-03 14:21:26 UTC  CROP  P05 P05_c01.jpg scan_box=1159,690,1413,804 size=700x314
2026-12-03 14:21:26 UTC  CROP  P06 P06_c01.jpg scan_box=653,814,1245,936 size=700x144
2026-12-03 14:21:26 UTC  CROP  P06 P06_c02.jpg scan_box=1222,796,1579,909 size=700x222
2026-12-03 14:21:27 UTC  CROP  P06 P06_c03.jpg scan_box=718,920,1139,1048 size=700x213
2026-12-03 14:21:27 UTC  CROP  P07 P07_c01.jpg scan_box=1347,913,1574,1027 size=700x352
2026-12-03 14:21:27 UTC  CROP  P08 P08_c01.jpg scan_box=564,1081,715,1169 size=700x408
2026-12-03 14:21:27 UTC  CROP  P09 P09_c01.jpg scan_box=274,1437,450,1522 size=700x338
2026-12-03 14:21:27 UTC  CROP  P10 P10_c01.jpg scan_box=1215,1321,1459,1427 size=700x304
2026-12-03 14:21:27 UTC  CROP  P11 P11_c01.jpg scan_box=1467,1320,1657,1436 size=700x427
2026-12-03 14:21:28 UTC  CROP  P12 P12_c01.jpg scan_box=284,1548,426,1634 size=700x424
2026-12-03 14:21:28 UTC  CROP  P13 P13_c01.jpg scan_box=440,1478,671,1624 size=700x442
2026-12-03 14:21:28 UTC  CROP  P14 P14_c01.jpg scan_box=511,1735,592,1850 size=493x700
2026-12-03 14:21:28 UTC  CROP  P15 P15_c01.jpg scan_box=653,1721,737,1844 size=478x700
2026-12-03 14:21:28 UTC  CROP  P16 P16_c01.jpg scan_box=984,1729,1046,1826 size=447x700
2026-12-03 14:21:29 UTC  CROP  P17 P17_c01.jpg scan_box=1048,1702,1118,1808 size=462x700
2026-12-03 14:21:29 UTC  CROP  P18 P18_c01.jpg scan_box=1201,1696,1269,1796 size=476x700
2026-12-03 14:21:29 UTC  CROP  P19 P19_c01.jpg scan_box=1299,1678,1375,1815 size=388x700
2026-12-03 14:21:29 UTC  CROP  P22 P22_c01.jpg scan_box=273,2003,459,2090 size=700x327
2026-12-03 14:21:29 UTC  CROP  P23 P23_c01.jpg scan_box=780,1949,969,2048 size=700x367
2026-12-03 14:21:29 UTC  CROP  P24 P24_c01.jpg scan_box=595,2022,1189,2172 size=700x177
2026-12-03 14:21:29 UTC  CROP  P25 P25_c01.jpg scan_box=635,2168,706,2250 size=606x700
2026-12-03 14:21:30 UTC  CROP  P26 P26_c01.jpg scan_box=563,2235,938,2335 size=700x187
2026-12-03 14:21:30 UTC  CROP  P27 P27_c01.jpg scan_box=1027,2206,1325,2314 size=700x254
2026-12-03 14:23:16 UTC  READINGS  places=25 letters=48 seen_sha256=d07ce3692fcf7db03e2851db2e4863f25e841e0eeb33774b2dc498a3f98a3c1d
2026-12-03 14:24:40 UTC  CROP  X01 X01_c01.jpg scan_box=791,1256,1053,1357 size=700x270 on=G03
2026-12-03 14:26:44 UTC  APPLY  places=25 changed=19 page_sha256=97a248f46f866c9324e149585285d56ef8c2768626393d9f2331498a2c4d182b answers_sha256=89c7b653222cd100b3e16bb68966ff58760fabb5594e4a614f44cb756d1d2ffb unknown_commands=0
2026-12-03 14:26:44 UTC  DONE  all conditions hold
2026-12-03 14:37:48 UTC  APPLY  places=25 changed=19 page_sha256=97a248f46f866c9324e149585285d56ef8c2768626393d9f2331498a2c4d182b answers_sha256=0e1842f01ec09b035f8225e8297c856f91e3b1e58d2275ed447afcf534c64fa9 unknown_commands=0
2026-12-03 14:37:48 UTC  DONE  all conditions hold
2026-12-03 14:38:26 UTC  DONE  all conditions hold
```
