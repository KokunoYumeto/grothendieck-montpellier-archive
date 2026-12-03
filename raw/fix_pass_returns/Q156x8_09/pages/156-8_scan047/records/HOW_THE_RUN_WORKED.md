# How the run worked: Q156x8_09_156-8_047

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x8_09_156-8_047

Page: cote 156-8, scan 47. Written by tools/done.py from out/progress.log, 2026-12-03 12:07:22 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 31 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 38 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

31 places listed.

| by choice | places |
|---|---|
| a letter | 21 |
| mine | 4 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 9 |
| PAGE | 3 |
| SKELETON | 3 |
| STROKE | 16 |

| confidence | places |
|---|---|
| high | 25 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 19 |

Changed without a close-up: none.

## The log

```
2026-12-03 11:59:50 UTC  PLACES  places=31 pictures=5 his=0 placed_by_map=37
2026-12-03 12:01:25 UTC  CROP  P02 P02_c01.jpg scan_box=1476,115,1659,200 size=700x325
2026-12-03 12:01:25 UTC  CROP  P03 P03_c01.jpg scan_box=780,206,1194,332 size=700x213
2026-12-03 12:01:25 UTC  CROP  P04 P04_c01.jpg scan_box=593,282,1184,405 size=700x146
2026-12-03 12:01:26 UTC  CROP  P05 P05_c01.jpg scan_box=336,469,627,534 size=700x156
2026-12-03 12:01:26 UTC  CROP  P06 P06_c01.jpg scan_box=1029,439,1672,542 size=700x112
2026-12-03 12:01:26 UTC  CROP  P06 P06_c02.jpg scan_box=494,487,945,606 size=700x185
2026-12-03 12:01:26 UTC  CROP  P07 P07_c01.jpg scan_box=237,589,615,685 size=700x178
2026-12-03 12:01:26 UTC  CROP  P08 P08_c01.jpg scan_box=591,580,813,661 size=700x255
2026-12-03 12:01:26 UTC  CROP  P09 P09_c01.jpg scan_box=264,669,492,735 size=700x203
2026-12-03 12:01:27 UTC  CROP  P10 P10_c01.jpg scan_box=483,623,1014,705 size=700x108
2026-12-03 12:01:27 UTC  CROP  P11 P11_c01.jpg scan_box=267,732,565,793 size=700x143
2026-12-03 12:01:27 UTC  CROP  P13 P13_c01.jpg scan_box=651,779,837,847 size=700x256
2026-12-03 12:01:55 UTC  CROP  P14 P14_c01.jpg scan_box=349,856,437,922 size=700x525
2026-12-03 12:01:55 UTC  CROP  P16 P16_c01.jpg scan_box=724,909,1023,1013 size=700x243
2026-12-03 12:01:55 UTC  CROP  P17 P17_c01.jpg scan_box=357,1026,454,1091 size=700x469
2026-12-03 12:01:55 UTC  CROP  P19 P19_c01.jpg scan_box=558,1068,705,1129 size=700x290
2026-12-03 12:01:55 UTC  CROP  P21 P21_c01.jpg scan_box=274,1305,598,1383 size=700x169
2026-12-03 12:01:56 UTC  CROP  P22 P22_c01.jpg scan_box=659,1285,956,1367 size=700x193
2026-12-03 12:01:56 UTC  CROP  P23 P23_c01.jpg scan_box=997,1272,1334,1352 size=700x166
2026-12-03 12:01:56 UTC  CROP  P24 P24_c01.jpg scan_box=417,1372,918,1447 size=700x105
2026-12-03 12:01:56 UTC  CROP  P25 P25_c01.jpg scan_box=553,1443,1040,1542 size=700x142
2026-12-03 12:01:56 UTC  CROP  P25 P25_c02.jpg scan_box=1211,1431,1584,1519 size=700x165
2026-12-03 12:01:56 UTC  CROP  P26 P26_c01.jpg scan_box=1068,1529,1323,1615 size=700x236
2026-12-03 12:01:57 UTC  CROP  P30 P30_c01.jpg scan_box=1241,1663,1350,1727 size=700x411
2026-12-03 12:01:57 UTC  CROP  P32 P32_c01.jpg scan_box=894,1712,1186,1789 size=700x185
2026-12-03 12:02:08 UTC  CROP  P33 P33_c01.jpg scan_box=402,1985,746,2056 size=700x144
2026-12-03 12:02:08 UTC  CROP  P34 P34_c01.jpg scan_box=342,2027,857,2133 size=700x144
2026-12-03 12:02:08 UTC  CROP  P34 P34_c02.jpg scan_box=1306,1988,1625,2070 size=700x180
2026-12-03 12:02:08 UTC  CROP  P35 P35_c01.jpg scan_box=337,2102,1039,2187 size=700x85
2026-12-03 12:02:08 UTC  CROP  P37 P37_c01.jpg scan_box=384,2206,737,2301 size=700x188
2026-12-03 12:02:08 UTC  CROP  P37 P37_c02.jpg scan_box=870,2175,1130,2279 size=700x280
2026-12-03 12:02:09 UTC  CROP  P38 P38_c01.jpg scan_box=15,47,419,630 size=485x700 on=page.jpg
2026-12-03 12:02:09 UTC  CROP  P39 P39_c01.jpg scan_box=19,821,423,1284 size=611x700 on=page.jpg
2026-12-03 12:02:09 UTC  CROP  P40 P40_c01.jpg scan_box=19,1395,427,1827 size=661x700 on=page.jpg
2026-12-03 12:02:09 UTC  CROP  P41 P41_c01.jpg scan_box=23,1738,407,2313 size=467x700 on=page.jpg
2026-12-03 12:02:37 UTC  CROP  P06 P06_c03.jpg scan_box=829,499,937,557 size=700x376
2026-12-03 12:02:37 UTC  CROP  P38 P38_c02.jpg scan_box=11,418,423,889 size=612x700 on=page.jpg
2026-12-03 12:02:37 UTC  CROP  P40 P40_c02.jpg scan_box=15,1535,471,2018 size=661x700 on=page.jpg
2026-12-03 12:03:39 UTC  READINGS  places=31 letters=62 seen_sha256=83dbbd84a762995f8b54feab28381cf4be3d3de07f6b3aad2869da7d693a08c2
2026-12-03 12:04:58 UTC  CROP  P34 P34_c03.jpg scan_box=717,2024,866,2107 size=700x390
2026-12-03 12:04:58 UTC  CROP  P38 P38_c03.jpg scan_box=131,618,387,881 size=681x700 on=page.jpg
2026-12-03 12:07:13 UTC  APPLY-STOPPED  out/extra.tsv, row 1: that stretch lies inside a place of out/places.tsv; decide it in its row there.
2026-12-03 12:07:22 UTC  APPLY  places=31 changed=13 page_sha256=02b2e2ec4437950e48e5535e7443ac7fd40b9b97aab4d2bf493a3527d59b7ee2 answers_sha256=326d32beea4aba957447be33b426c64b992caffa7d821eb2e56bb8bfd34bc08d unknown_commands=0
2026-12-03 12:07:22 UTC  DONE  all conditions hold
```
