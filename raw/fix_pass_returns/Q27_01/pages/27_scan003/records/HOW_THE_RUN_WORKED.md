# How the run worked: Q27_01_27_003

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q27_01_27_003

Page: cote 27, scan 3. Written by tools/done.py from out/progress.log, 2026-12-02 09:04:35 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 40 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 37 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

40 places listed.

| by choice | places |
|---|---|
| a letter | 21 |
| mine | 12 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 14 |
| PAGE | 9 |
| SKELETON | 3 |
| STROKE | 14 |

| confidence | places |
|---|---|
| high | 32 |
| low | 4 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 23 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:20:03 UTC  PLACES  places=40 pictures=6 his=0 placed_by_map=52
2026-12-02 08:21:39 UTC  CROP  P01 P01_c01.jpg scan_box=1235,148,1298,203 size=700x611
2026-12-02 08:21:39 UTC  CROP  P02 P02_c01.jpg scan_box=1378,151,1486,195 size=700x285
2026-12-02 08:21:39 UTC  CROP  P03 P03_c01.jpg scan_box=237,224,354,276 size=700x311
2026-12-02 08:21:39 UTC  CROP  P04 P04_c01.jpg scan_box=764,188,1046,280 size=700x228
2026-12-02 08:21:39 UTC  CROP  P05 P05_c01.jpg scan_box=362,286,538,368 size=700x326
2026-12-02 08:21:39 UTC  CROP  P06 P06_c01.jpg scan_box=366,355,528,429 size=700x320
2026-12-02 08:21:40 UTC  CROP  P07 P07_c01.jpg scan_box=377,427,528,493 size=700x306
2026-12-02 08:21:40 UTC  CROP  P09 P09_c01.jpg scan_box=480,500,670,568 size=700x251
2026-12-02 08:21:40 UTC  CROP  P11 P11_c01.jpg scan_box=1426,504,1605,554 size=700x196
2026-12-02 08:21:40 UTC  CROP  P12 P12_c01.jpg scan_box=481,569,664,638 size=700x264
2026-12-02 08:21:40 UTC  CROP  P14 P14_c01.jpg scan_box=385,640,548,700 size=700x258
2026-12-02 08:21:41 UTC  CROP  P15 P15_c01.jpg scan_box=720,644,895,705 size=700x244
2026-12-02 08:21:41 UTC  CROP  P16 P16_c01.jpg scan_box=983,646,1044,703 size=700x654
2026-12-02 08:21:41 UTC  CROP  P17 P17_c01.jpg scan_box=472,711,636,784 size=700x312
2026-12-02 08:21:41 UTC  CROP  P18 P18_c01.jpg scan_box=919,715,985,770 size=700x583
2026-12-02 08:21:41 UTC  CROP  P19 P19_c01.jpg scan_box=381,783,583,855 size=700x250
2026-12-02 08:21:42 UTC  CROP  P20 P20_c01.jpg scan_box=861,780,929,844 size=700x659
2026-12-02 08:21:42 UTC  CROP  P21 P21_c01.jpg scan_box=724,855,899,918 size=700x252
2026-12-02 08:21:42 UTC  CROP  P22 P22_c01.jpg scan_box=388,926,465,1004 size=691x700
2026-12-02 08:21:42 UTC  CROP  P23 P23_c01.jpg scan_box=230,1063,357,1163 size=700x551
2026-12-02 08:21:42 UTC  CROP  P26 P26_c01.jpg scan_box=670,1085,760,1146 size=700x474
2026-12-02 08:21:42 UTC  CROP  P30 P30_c01.jpg scan_box=1085,1017,1400,1136 size=700x264
2026-12-02 08:21:43 UTC  CROP  P32 P32_c01.jpg scan_box=329,1153,390,1235 size=521x700
2026-12-02 08:21:43 UTC  CROP  P33 P33_c01.jpg scan_box=772,1132,1145,1223 size=700x171
2026-12-02 08:21:43 UTC  CROP  P34 P34_c01.jpg scan_box=1461,1153,1565,1226 size=700x491
2026-12-02 08:21:43 UTC  CROP  P35 P35_c01.jpg scan_box=1545,1156,1664,1222 size=700x388
2026-12-02 08:21:43 UTC  CROP  P36 P36_c01.jpg scan_box=290,1211,461,1290 size=700x323
2026-12-02 08:21:43 UTC  CROP  P38 P38_c01.jpg scan_box=1015,1210,1151,1287 size=700x396
2026-12-02 08:21:44 UTC  CROP  P39 P39_c01.jpg scan_box=1399,1391,1531,1453 size=700x329
2026-12-02 08:21:44 UTC  CROP  P40 P40_c01.jpg scan_box=1280,1455,1451,1524 size=700x282
2026-12-02 08:21:44 UTC  CROP  P43 P43_c01.jpg scan_box=1232,1601,1309,1660 size=700x536
2026-12-02 08:21:44 UTC  CROP  P44 P44_c01.jpg scan_box=741,1671,930,1734 size=700x233
2026-12-02 08:21:44 UTC  CROP  P45 P45_c01.jpg scan_box=239,1737,360,1793 size=700x324
2026-12-02 08:21:44 UTC  CROP  P46 P46_c01.jpg scan_box=616,1747,677,1798 size=700x585
2026-12-02 08:21:45 UTC  CROP  P48 P48_c01.jpg scan_box=1020,1813,1124,1880 size=700x451
2026-12-02 08:21:45 UTC  CROP  P49 P49_c01.jpg scan_box=1389,1813,1491,1881 size=700x467
2026-12-02 08:21:45 UTC  CROP  P53 P53_c01.jpg scan_box=1206,15,1656,130 size=700x179 on=page.jpg
2026-12-02 08:24:00 UTC  READINGS  places=40 letters=80 seen_sha256=e3947bb68355f41b851e461a0a2b490096c8184631da771ba44cac514456773a
2026-12-02 08:28:42 UTC  APPLY  places=40 changed=14 page_sha256=1d2a1d920f593c0ec663f4190252c54f8397da3d3599f0ad48fd81ec381154d7 answers_sha256=db578973284275c105d16ea760562cd5684411b198022b8a4b63748ed28a44a1 unknown_commands=0
2026-12-02 08:28:43 UTC  DONE  all conditions hold
2026-12-02 08:57:39 UTC  APPLY  places=40 changed=14 page_sha256=1d2a1d920f593c0ec663f4190252c54f8397da3d3599f0ad48fd81ec381154d7 answers_sha256=c1ea4fb4b4d308194105b4dcf415f4207ab5dcdbee904f35e78fc827e407e0ba unknown_commands=0
2026-12-02 08:57:39 UTC  DONE  all conditions hold
2026-12-02 09:04:35 UTC  DONE  all conditions hold
```
