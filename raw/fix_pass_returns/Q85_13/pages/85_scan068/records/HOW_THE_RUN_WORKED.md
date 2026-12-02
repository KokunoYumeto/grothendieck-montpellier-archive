# How the run worked: Q85_13_85_068

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q85_13_85_068

Page: cote 85, scan 68. Written by tools/done.py from out/progress.log, 2026-12-02 13:03:19 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 27 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 31 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

27 places listed.

| by choice | places |
|---|---|
| a letter | 20 |
| mine | 2 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 7 |
| PLAIN | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 22 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 20 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:28:44 UTC  PLACES  places=27 pictures=8 his=0 placed_by_map=19
2026-12-02 12:30:17 UTC  CROP  P02 P02_c01.jpg scan_box=715,83,1015,175 size=700x215
2026-12-02 12:30:17 UTC  CROP  P03 P03_c01.jpg scan_box=683,283,849,363 size=700x337
2026-12-02 12:30:17 UTC  CROP  P04 P04_c01.jpg scan_box=837,286,972,376 size=700x467
2026-12-02 12:30:17 UTC  CROP  P05 P05_c01.jpg scan_box=846,288,979,378 size=700x474
2026-12-02 12:30:17 UTC  CROP  P06 P06_c01.jpg scan_box=969,301,1121,378 size=700x355
2026-12-02 12:30:18 UTC  CROP  P07 P07_c01.jpg scan_box=1116,293,1284,389 size=700x400 on=G02
2026-12-02 12:30:18 UTC  CROP  P08 P08_c01.jpg scan_box=1283,306,1435,404 size=700x451
2026-12-02 12:30:18 UTC  CROP  P09 P09_c01.jpg scan_box=1280,304,1434,404 size=700x455 on=G02
2026-12-02 12:30:18 UTC  CROP  P10 P10_c01.jpg scan_box=1402,309,1614,410 size=700x333
2026-12-02 12:30:18 UTC  CROP  P11 P11_c01.jpg scan_box=1397,315,1609,410 size=700x314
2026-12-02 12:30:18 UTC  CROP  P12 P12_c01.jpg scan_box=703,375,894,453 size=700x286
2026-12-02 12:30:19 UTC  CROP  P13 P13_c01.jpg scan_box=697,367,906,457 size=700x301 on=G02
2026-12-02 12:30:19 UTC  CROP  P14 P14_c01.jpg scan_box=952,382,1038,460 size=700x635
2026-12-02 12:30:19 UTC  CROP  P15 P15_c01.jpg scan_box=903,380,1101,472 size=700x325 on=G02
2026-12-02 12:30:19 UTC  CROP  P17 P17_c01.jpg scan_box=731,808,1103,902 size=700x177
2026-12-02 12:30:19 UTC  CROP  P17 P17_c02.jpg scan_box=858,509,1418,638 size=700x161 on=G02
2026-12-02 12:30:20 UTC  CROP  P18 P18_c01.jpg scan_box=235,1306,344,1405 size=700x636
2026-12-02 12:30:20 UTC  CROP  P19 P19_c01.jpg scan_box=288,1658,428,1733 size=700x375
2026-12-02 12:30:20 UTC  CROP  P21 P21_c01.jpg scan_box=308,1815,575,1890 size=700x197
2026-12-02 12:30:20 UTC  CROP  P22 P22_c01.jpg scan_box=641,1813,947,1895 size=700x188
2026-12-02 12:30:20 UTC  CROP  P24 P24_c01.jpg scan_box=429,2010,766,2088 size=700x162
2026-12-02 12:30:21 UTC  CROP  P25 P25_c01.jpg scan_box=1331,1997,1404,2109 size=456x700
2026-12-02 12:30:21 UTC  CROP  P26 P26_c01.jpg scan_box=1287,2259,1337,2345 size=407x700
2026-12-02 12:30:21 UTC  CROP  P27 P27_c01.jpg scan_box=1250,825,1665,1052 size=700x383 on=G04
2026-12-02 12:30:21 UTC  CROP  P27 P27_c02.jpg scan_box=1193,1039,1667,1251 size=700x313 on=G04
2026-12-02 12:30:21 UTC  CROP  P28 P28_c01.jpg scan_box=821,1153,1142,1540 size=581x700 on=G05
2026-12-02 12:30:22 UTC  CROP  P29 P29_c01.jpg scan_box=1162,1247,1676,1442 size=700x266 on=G05
2026-12-02 12:30:22 UTC  CROP  P29 P29_c02.jpg scan_box=1155,1427,1672,1570 size=700x194 on=G05
2026-12-02 12:30:58 UTC  CROP  P01 P01_c01.jpg scan_box=206,83,599,166 size=700x148
2026-12-02 12:30:58 UTC  CROP  P16 P16_c01.jpg scan_box=244,490,627,568 size=700x143 on=G02
2026-12-02 12:30:58 UTC  CROP  P26 P26_c02.jpg scan_box=1286,2212,1349,2346 size=329x700
2026-12-02 12:32:00 UTC  READINGS  places=27 letters=49 seen_sha256=e860507177ed698c260e93cd4ca8ae86332d2e74c06ea1060a8be25cace8b940
2026-12-02 12:35:16 UTC  APPLY  places=27 changed=7 page_sha256=4b84a295d6eba870b94081b44ee440cbfcd054601807029ddd0c0dc4d2e5f61e answers_sha256=3bd1b7467cfcb76f8238552d159d4171a60979d8ce99b31e57d123110c12a1b4 unknown_commands=0
2026-12-02 12:35:16 UTC  DONE  all conditions hold
2026-12-02 13:03:19 UTC  DONE  all conditions hold
```
