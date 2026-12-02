# How the run worked: Q160_02_160_010

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q160_02_160_010

Page: cote 160, scan 10. Written by tools/done.py from out/progress.log, 2026-12-02 09:33:37 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 27 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 31 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

27 places listed.

| by choice | places |
|---|---|
| a letter | 17 |
| mine | 1 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 2 |
| PLAIN | 1 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 14 |

| confidence | places |
|---|---|
| high | 17 |
| low | 5 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 20 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:13:22 UTC  PLACES  places=27 pictures=5 his=0 placed_by_map=39
2026-12-02 09:15:07 UTC  CROP  P04 P04_c01.jpg scan_box=260,147,489,253 size=700x324
2026-12-02 09:15:08 UTC  CROP  P06 P06_c01.jpg scan_box=1110,160,1390,239 size=700x198
2026-12-02 09:15:08 UTC  CROP  P07 P07_c01.jpg scan_box=1396,171,1513,233 size=700x371
2026-12-02 09:15:08 UTC  CROP  P08 P08_c01.jpg scan_box=273,243,413,306 size=700x315
2026-12-02 09:15:08 UTC  CROP  P09 P09_c01.jpg scan_box=452,288,946,396 size=700x153
2026-12-02 09:15:08 UTC  CROP  P10 P10_c01.jpg scan_box=315,406,565,488 size=700x230
2026-12-02 09:15:08 UTC  CROP  P12 P12_c01.jpg scan_box=1118,406,1464,487 size=700x164
2026-12-02 09:15:09 UTC  CROP  P14 P14_c01.jpg scan_box=647,616,1010,687 size=700x137
2026-12-02 09:15:09 UTC  CROP  P15 P15_c01.jpg scan_box=653,675,1067,766 size=700x154
2026-12-02 09:15:09 UTC  CROP  P16 P16_c01.jpg scan_box=251,780,374,895 size=700x654
2026-12-02 09:15:09 UTC  CROP  P17 P17_c01.jpg scan_box=802,799,955,909 size=700x503
2026-12-02 09:15:09 UTC  CROP  P17 P17_c02.jpg scan_box=1140,817,1501,909 size=700x178
2026-12-02 09:15:09 UTC  CROP  P18 P18_c01.jpg scan_box=271,963,421,1034 size=700x331
2026-12-02 09:15:09 UTC  CROP  P20 P20_c01.jpg scan_box=1155,1018,1417,1092 size=700x198
2026-12-02 09:15:10 UTC  CROP  P21 P21_c01.jpg scan_box=1162,1088,1341,1183 size=700x372
2026-12-02 09:15:10 UTC  CROP  P22 P22_c01.jpg scan_box=1375,1089,1659,1179 size=700x222
2026-12-02 09:15:10 UTC  CROP  P23 P23_c01.jpg scan_box=1358,1182,1604,1230 size=700x137
2026-12-02 09:15:10 UTC  CROP  P25 P25_c01.jpg scan_box=734,1244,798,1309 size=689x700
2026-12-02 09:15:10 UTC  CROP  P26 P26_c01.jpg scan_box=970,1221,1305,1312 size=700x190
2026-12-02 09:15:10 UTC  CROP  P27 P27_c01.jpg scan_box=1304,1239,1394,1308 size=700x537
2026-12-02 09:15:11 UTC  CROP  P31 P31_c01.jpg scan_box=447,1445,674,1546 size=700x311
2026-12-02 09:15:11 UTC  CROP  P33 P33_c01.jpg scan_box=756,1621,852,1689 size=700x496
2026-12-02 09:15:11 UTC  CROP  P35 P35_c01.jpg scan_box=330,1899,561,1999 size=700x303
2026-12-02 09:15:11 UTC  CROP  P36 P36_c01.jpg scan_box=1083,1966,1528,2042 size=700x120
2026-12-02 09:15:11 UTC  CROP  P37 P37_c01.jpg scan_box=349,2071,1078,2128 size=700x55
2026-12-02 09:15:11 UTC  CROP  P38 P38_c01.jpg scan_box=702,2123,1076,2291 size=700x314
2026-12-02 09:15:12 UTC  CROP  P40 P40_c01.jpg scan_box=48,868,232,1469 size=214x700
2026-12-02 09:15:12 UTC  CROP  P40 P40_c02.jpg scan_box=48,372,232,881 size=253x700
2026-12-02 09:15:12 UTC  CROP  P41 P41_c01.jpg scan_box=48,20,232,400 size=339x700
2026-12-02 09:16:15 UTC  CROP  P37 P37_c02.jpg scan_box=490,2059,765,2132 size=700x186
2026-12-02 09:16:15 UTC  CROP  P17 P17_c03.jpg scan_box=299,835,378,904 size=700x611
2026-12-02 09:17:40 UTC  READINGS  places=27 letters=54 seen_sha256=c2305040d5be67ff73b17c03d7e0d78ebf398d69969508231019ae0fef545ba4
2026-12-02 09:20:14 UTC  CROP  P40 P40_c03.jpg scan_box=120,1052,228,1381 size=230x700
2026-12-02 09:20:14 UTC  CROP  P40 P40_c04.jpg scan_box=116,492,220,865 size=195x700
2026-12-02 09:20:59 UTC  CROP  P40 P40_c05.jpg scan_box=56,612,148,889 size=232x700
2026-12-02 09:23:48 UTC  APPLY  places=27 changed=7 page_sha256=8f777932409a1c72e4d5b0e6a7d3e1d63efc54af2dfbd800f0b10d05667ab8cf answers_sha256=0aa757670ba2a52ec203332f406075dc3dd5def1a55b9750409fdcac103ace12 unknown_commands=0
2026-12-02 09:23:48 UTC  DONE  all conditions hold
2026-12-02 09:32:38 UTC  APPLY  places=27 changed=7 page_sha256=8f777932409a1c72e4d5b0e6a7d3e1d63efc54af2dfbd800f0b10d05667ab8cf answers_sha256=858330f49aa70a847736206347e3278d28bdfeeaa2e39fb460649ec5db504958 unknown_commands=0
2026-12-02 09:32:38 UTC  DONE  all conditions hold
2026-12-02 09:33:37 UTC  DONE  all conditions hold
```
