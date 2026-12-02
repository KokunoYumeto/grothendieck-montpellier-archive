# How the run worked: Q85_11_85_059

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q85_11_85_059

Page: cote 85, scan 59. Written by tools/done.py from out/progress.log, 2026-12-02 12:47:58 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 26 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

26 places listed.

| by choice | places |
|---|---|
| a letter | 16 |
| mine | 6 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| PLAIN | 1 |
| SENSE | 2 |
| SKELETON | 5 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 21 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 19 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:16:32 UTC  PLACES  places=26 pictures=6 his=0 placed_by_map=50
2026-12-02 12:18:23 UTC  CROP  P03 P03_c01.jpg scan_box=173,117,415,258 size=700x408
2026-12-02 12:18:23 UTC  CROP  P04 P04_c01.jpg scan_box=190,273,244,349 size=497x700
2026-12-02 12:18:23 UTC  CROP  P05 P05_c01.jpg scan_box=234,273,417,354 size=700x310
2026-12-02 12:18:23 UTC  CROP  P09 P09_c01.jpg scan_box=979,344,1217,435 size=700x268
2026-12-02 12:18:24 UTC  CROP  P10 P10_c01.jpg scan_box=289,435,718,573 size=700x225
2026-12-02 12:18:24 UTC  CROP  P11 P11_c01.jpg scan_box=769,426,900,514 size=700x470
2026-12-02 12:18:24 UTC  CROP  P12 P12_c01.jpg scan_box=1144,438,1557,520 size=700x139
2026-12-02 12:18:24 UTC  CROP  P13 P13_c01.jpg scan_box=1563,434,1637,526 size=563x700
2026-12-02 12:18:24 UTC  CROP  P15 P15_c01.jpg scan_box=369,689,673,817 size=700x295
2026-12-02 12:18:25 UTC  CROP  P19 P19_c01.jpg scan_box=1057,1082,1406,1161 size=700x158
2026-12-02 12:18:25 UTC  CROP  P21 P21_c01.jpg scan_box=455,1169,642,1235 size=700x247
2026-12-02 12:18:25 UTC  CROP  P24 P24_c01.jpg scan_box=1010,1243,1224,1304 size=700x200
2026-12-02 12:18:25 UTC  CROP  P26 P26_c01.jpg scan_box=941,1317,1181,1393 size=700x222
2026-12-02 12:18:25 UTC  CROP  P28 P28_c01.jpg scan_box=297,1401,924,1505 size=700x116
2026-12-02 12:18:25 UTC  CROP  P29 P29_c01.jpg scan_box=1246,1400,1625,1468 size=700x126
2026-12-02 12:18:26 UTC  CROP  P30 P30_c01.jpg scan_box=616,1492,724,1574 size=700x531
2026-12-02 12:18:26 UTC  CROP  P32 P32_c01.jpg scan_box=927,1574,1016,1653 size=700x621
2026-12-02 12:18:26 UTC  CROP  P35 P35_c01.jpg scan_box=712,1662,784,1740 size=646x700
2026-12-02 12:18:26 UTC  CROP  P37 P37_c01.jpg scan_box=382,1755,884,1831 size=700x106
2026-12-02 12:18:26 UTC  CROP  P38 P38_c01.jpg scan_box=752,1816,1066,1934 size=700x263
2026-12-02 12:18:27 UTC  CROP  P39 P39_c01.jpg scan_box=1126,1841,1253,1922 size=700x446
2026-12-02 12:18:27 UTC  CROP  P42 P42_c01.jpg scan_box=451,1945,675,2091 size=700x456
2026-12-02 12:18:27 UTC  CROP  P42 P42_c02.jpg scan_box=991,1952,1637,2113 size=700x174
2026-12-02 12:18:27 UTC  CROP  P43 P43_c01.jpg scan_box=347,2111,459,2199 size=700x550
2026-12-02 12:18:27 UTC  CROP  P44 P44_c01.jpg scan_box=981,2108,1215,2182 size=700x221
2026-12-02 12:18:28 UTC  CROP  P46 P46_c01.jpg scan_box=1330,2105,1432,2189 size=700x576
2026-12-02 12:18:28 UTC  CROP  P50 P50_c01.jpg scan_box=836,2256,1316,2336 size=700x117
2026-12-02 12:20:09 UTC  READINGS  places=26 letters=50 seen_sha256=5a9d2516cbb7f706433d0fcfc67af79c95b59c0c3d68a7206f63bfedd64c3bb4
2026-12-02 12:21:49 UTC  CROP  X01 X01_c01.jpg scan_box=1128,1251,1215,1304 size=700x426 on=G04
2026-12-02 12:21:49 UTC  CROP  X02 X02_c01.jpg scan_box=1088,1662,1234,1750 size=700x422 on=G05
2026-12-02 12:21:50 UTC  CROP  P26 P26_c02.jpg scan_box=463,1093,703,1152 size=700x172 on=G04
2026-12-02 12:23:55 UTC  APPLY  places=26 changed=8 page_sha256=52703100432efb16a8c08728dff147f9045f9193419221149236cfe05500682b answers_sha256=29ae82c8b9f41c09a38d18bd7afef712e3bbad2356e46248aae303ff34bf53c4 unknown_commands=0
2026-12-02 12:23:56 UTC  DONE  all conditions hold
2026-12-02 12:47:58 UTC  DONE  all conditions hold
```
