# How the run worked: Q126_06_126_034

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q126_06_126_034

Page: cote 126, scan 34. Written by tools/done.py from out/progress.log, 2026-12-02 12:06:01 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 24 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

24 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 6 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| PLAIN | 1 |
| SKELETON | 8 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 19 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 16 |
| kept, on a close-up | 11 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:48:23 UTC  PLACES  places=24 pictures=4 his=0 placed_by_map=38
2026-12-02 11:49:41 UTC  CROP  P01 P01_c01.jpg scan_box=604,88,713,146 size=700x372
2026-12-02 11:49:41 UTC  CROP  P02 P02_c01.jpg scan_box=249,192,553,279 size=700x200
2026-12-02 11:49:42 UTC  CROP  X01 X01_c01.jpg scan_box=839,179,958,275 size=700x565 on=G01
2026-12-02 11:49:42 UTC  CROP  P06 P06_c01.jpg scan_box=276,415,402,482 size=700x372
2026-12-02 11:49:42 UTC  CROP  P11 P11_c01.jpg scan_box=545,614,1107,728 size=700x142 on=G02
2026-12-02 11:49:42 UTC  CROP  P12 P12_c01.jpg scan_box=525,755,1100,825 size=700x85
2026-12-02 11:49:42 UTC  CROP  P19 P19_c01.jpg scan_box=682,1263,1060,1392 size=700x239
2026-12-02 11:49:42 UTC  CROP  P20 P20_c01.jpg scan_box=1081,1256,1360,1344 size=700x221
2026-12-02 11:49:43 UTC  CROP  P21 P21_c01.jpg scan_box=322,1423,428,1503 size=700x528
2026-12-02 11:49:43 UTC  CROP  P22 P22_c01.jpg scan_box=1234,1412,1377,1493 size=700x397
2026-12-02 11:49:43 UTC  CROP  P23 P23_c01.jpg scan_box=493,1528,659,1608 size=700x337
2026-12-02 11:49:43 UTC  CROP  P24 P24_c01.jpg scan_box=728,1534,818,1600 size=700x513
2026-12-02 11:51:07 UTC  CROP  P25 P25_c01.jpg scan_box=887,1531,1193,1609 size=700x178
2026-12-02 11:51:07 UTC  CROP  P26 P26_c01.jpg scan_box=684,1616,1100,1735 size=700x200
2026-12-02 11:51:07 UTC  CROP  P27 P27_c01.jpg scan_box=1142,1625,1341,1700 size=700x264
2026-12-02 11:51:07 UTC  CROP  P29 P29_c01.jpg scan_box=1492,1717,1627,1810 size=700x482
2026-12-02 11:51:08 UTC  CROP  P30 P30_c01.jpg scan_box=354,1851,592,1943 size=700x271
2026-12-02 11:51:08 UTC  CROP  P32 P32_c01.jpg scan_box=1095,1835,1197,1900 size=700x446
2026-12-02 11:51:08 UTC  CROP  P36 P36_c01.jpg scan_box=1340,2054,1519,2140 size=700x336
2026-12-02 11:51:08 UTC  CROP  P38 P38_c01.jpg scan_box=1509,2050,1664,2143 size=700x420
2026-12-02 11:52:13 UTC  CROP  X02 X02_c01.jpg scan_box=572,1155,885,1233 size=700x174 on=G03
2026-12-02 11:52:13 UTC  CROP  P22 P22_c02.jpg scan_box=317,1297,417,1351 size=700x378
2026-12-02 11:52:13 UTC  CROP  P07 P07_c01.jpg scan_box=1317,420,1616,488 size=700x159
2026-12-02 11:52:14 UTC  CROP  P14 P14_c01.jpg scan_box=1484,765,1646,825 size=700x259
2026-12-02 11:53:04 UTC  READINGS  places=24 letters=48 seen_sha256=9ea0f57b7308d7bbc8d022dda008b7610dce1d5407f2181d2f39f0fc46ebfc11
2026-12-02 11:54:55 UTC  CROP  P08 P08_c01.jpg scan_box=878,534,1021,622 size=700x431
2026-12-02 11:54:55 UTC  CROP  P09 P09_c01.jpg scan_box=1068,532,1289,615 size=700x263
2026-12-02 11:58:12 UTC  APPLY  places=24 changed=15 page_sha256=95d87aa738dc333436d33cacfd19d5ca028c8f6d7485a82b4038c599f791997d answers_sha256=889da019ba76ef4c5d03a316c7b786b07b2e03516c7b71bbc50eb3d67bfdf946 unknown_commands=0
2026-12-02 11:58:12 UTC  DONE  all conditions hold
2026-12-02 12:03:31 UTC  CROP  X04 X04_c01.jpg scan_box=1444,2055,1522,2135 size=682x700 on=G04
2026-12-02 12:04:24 UTC  APPLY  places=24 changed=16 page_sha256=46667665205fbe64cf0e4533e3db50bc984fc6c7916712c89cdb097846fb0cbc answers_sha256=889da019ba76ef4c5d03a316c7b786b07b2e03516c7b71bbc50eb3d67bfdf946 unknown_commands=0
2026-12-02 12:04:24 UTC  DONE  all conditions hold
2026-12-02 12:05:35 UTC  APPLY  places=24 changed=16 page_sha256=46667665205fbe64cf0e4533e3db50bc984fc6c7916712c89cdb097846fb0cbc answers_sha256=889da019ba76ef4c5d03a316c7b786b07b2e03516c7b71bbc50eb3d67bfdf946 unknown_commands=0
2026-12-02 12:05:35 UTC  DONE  all conditions hold
2026-12-02 12:06:01 UTC  DONE  all conditions hold
```
