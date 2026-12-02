# How the run worked: Q161x3_02_161-3_011

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x3_02_161-3_011

Page: cote 161-3, scan 11. Written by tools/done.py from out/progress.log, 2026-12-02 09:05:44 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 30 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 31 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

30 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 5 |
| open | 11 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 3 |
| SENSE | 3 |
| SKELETON | 6 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 18 |
| low | 4 |
| medium | 8 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 19 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:37:21 UTC  PLACES  places=30 pictures=7 his=0 placed_by_map=48
2026-12-02 08:38:43 UTC  CROP  P03 P03_c01.jpg scan_box=1222,181,1399,245 size=700x253
2026-12-02 08:38:43 UTC  CROP  P06 P06_c01.jpg scan_box=1263,246,1324,317 size=601x700
2026-12-02 08:38:43 UTC  CROP  P11 P11_c01.jpg scan_box=232,385,572,443 size=700x119
2026-12-02 08:38:43 UTC  CROP  P13 P13_c01.jpg scan_box=285,433,624,575 size=700x293
2026-12-02 08:38:43 UTC  CROP  P13 P13_c02.jpg scan_box=633,456,1204,580 size=700x152
2026-12-02 08:38:44 UTC  CROP  P14 P14_c01.jpg scan_box=1008,573,1338,670 size=700x206
2026-12-02 08:38:44 UTC  CROP  P14 P14_c02.jpg scan_box=1305,493,1626,580 size=700x190
2026-12-02 08:38:44 UTC  CROP  P15 P15_c01.jpg scan_box=800,718,903,799 size=700x550
2026-12-02 08:38:44 UTC  CROP  P15 P15_c02.jpg scan_box=861,827,956,905 size=700x575
2026-12-02 08:38:45 UTC  CROP  P17 P17_c01.jpg scan_box=876,983,1040,1078 size=700x405
2026-12-02 08:38:45 UTC  CROP  P18 P18_c01.jpg scan_box=1351,973,1614,1071 size=700x261
2026-12-02 08:38:45 UTC  CROP  P20 P20_c01.jpg scan_box=285,1142,485,1202 size=700x210
2026-12-02 08:38:45 UTC  CROP  P21 P21_c01.jpg scan_box=536,1139,587,1189 size=700x686
2026-12-02 08:38:46 UTC  CROP  P23 P23_c01.jpg scan_box=1296,1194,1385,1263 size=700x543
2026-12-02 08:38:46 UTC  CROP  P26 P26_c01.jpg scan_box=403,1330,793,1404 size=700x133
2026-12-02 08:38:46 UTC  CROP  P27 P27_c01.jpg scan_box=1093,1337,1257,1394 size=700x243
2026-12-02 08:38:46 UTC  CROP  P28 P28_c01.jpg scan_box=1192,1338,1374,1391 size=700x204
2026-12-02 08:38:46 UTC  CROP  P29 P29_c01.jpg scan_box=1010,1385,1101,1452 size=700x515
2026-12-02 08:38:47 UTC  CROP  P30 P30_c01.jpg scan_box=1395,1398,1476,1461 size=700x544
2026-12-02 08:38:47 UTC  CROP  P34 P34_c01.jpg scan_box=539,1536,618,1592 size=700x496
2026-12-02 08:38:47 UTC  CROP  P35 P35_c01.jpg scan_box=628,1543,802,1590 size=700x189
2026-12-02 08:38:47 UTC  CROP  P36 P36_c01.jpg scan_box=988,1598,1094,1660 size=700x409
2026-12-02 08:38:48 UTC  CROP  P39 P39_c01.jpg scan_box=1384,1668,1534,1715 size=700x219
2026-12-02 08:38:48 UTC  CROP  P41 P41_c01.jpg scan_box=661,1790,851,1886 size=700x354
2026-12-02 08:38:48 UTC  CROP  P42 P42_c01.jpg scan_box=1003,1792,1131,1857 size=700x355
2026-12-02 08:38:48 UTC  CROP  P43 P43_c01.jpg scan_box=1164,1785,1387,1906 size=700x380
2026-12-02 08:38:48 UTC  CROP  P44 P44_c01.jpg scan_box=1400,1768,1634,1841 size=700x218
2026-12-02 08:38:48 UTC  CROP  P45 P45_c01.jpg scan_box=1443,1812,1658,1858 size=700x150
2026-12-02 08:38:49 UTC  CROP  P46 P46_c01.jpg scan_box=418,1888,953,1976 size=700x115
2026-12-02 08:38:49 UTC  CROP  P46 P46_c02.jpg scan_box=983,1883,1569,1990 size=700x128
2026-12-02 08:38:49 UTC  CROP  P48 P48_c01.jpg scan_box=705,2138,987,2209 size=700x176
2026-12-02 08:40:21 UTC  READINGS  places=30 letters=58 seen_sha256=b7c3088e55acc206588ec22be80d9fe4c0fdf79d6937daa5311b4b6cfbd094b7
2026-12-02 08:41:19 UTC  CROP  P15 P15_c03.jpg scan_box=1048,718,1131,790 size=700x607
2026-12-02 08:41:19 UTC  CROP  P15 P15_c04.jpg scan_box=1399,715,1466,787 size=651x700
2026-12-02 08:41:19 UTC  CROP  X01 X01_c01.jpg scan_box=1190,1336,1268,1388 size=700x467 on=G04
2026-12-02 08:44:27 UTC  APPLY  places=30 changed=9 page_sha256=e82e2a172e597b534695f0d5f52604a5694cc87aea30b509dc087cf7ce78543e answers_sha256=469e789f3faea471f8c629efbe8eab3e98a9b191c5f24534a3ed205e7de9a76a unknown_commands=1
2026-12-02 08:44:27 UTC  DONE  all conditions hold
2026-12-02 08:44:50 UTC  APPLY  places=30 changed=9 page_sha256=9e3eba2a31165da3109fabb8ef4968f40d80fb705b4bf3ae41dd7e72c61bd13f answers_sha256=453310d8a4f459e32203114c8cc870b40af2eb0f53863c760c5730418ecd445f unknown_commands=0
2026-12-02 08:44:50 UTC  DONE  all conditions hold
2026-12-02 09:03:30 UTC  APPLY  places=30 changed=9 page_sha256=9e3eba2a31165da3109fabb8ef4968f40d80fb705b4bf3ae41dd7e72c61bd13f answers_sha256=f2bd6ae9539bf4b55f8c452902acb618c8e87f8b8bcfb92f2c479571e9090b3f unknown_commands=0
2026-12-02 09:03:30 UTC  DONE  all conditions hold
2026-12-02 09:05:44 UTC  DONE  all conditions hold
```
