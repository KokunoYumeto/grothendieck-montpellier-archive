# How the run worked: Q86_05_86_029

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q86_05_86_029

Page: cote 86, scan 29. Written by tools/done.py from out/progress.log, 2026-12-02 12:23:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 32 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 37 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

32 places listed.

| by choice | places |
|---|---|
| a letter | 17 |
| mine | 3 |
| open | 12 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 6 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 13 |

| confidence | places |
|---|---|
| high | 16 |
| low | 8 |
| medium | 8 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 25 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:01:41 UTC  PLACES  places=32 pictures=4 his=0 placed_by_map=33
2026-12-02 12:03:49 UTC  CROP  P01 P01_c01.jpg scan_box=1398,258,1601,360 size=700x352
2026-12-02 12:03:50 UTC  CROP  P02 P02_c01.jpg scan_box=423,620,812,918 size=700x536
2026-12-02 12:03:50 UTC  CROP  P02 P02_c02.jpg scan_box=802,610,1313,694 size=700x115
2026-12-02 12:03:50 UTC  CROP  P02 P02_c03.jpg scan_box=820,686,1412,809 size=700x145
2026-12-02 12:03:51 UTC  CROP  P02 P02_c04.jpg scan_box=826,790,1391,888 size=700x121
2026-12-02 12:03:51 UTC  CROP  P06 P06_c01.jpg scan_box=944,990,1084,1081 size=700x455
2026-12-02 12:03:52 UTC  CROP  P07 P07_c01.jpg scan_box=720,1077,925,1172 size=700x324
2026-12-02 12:03:52 UTC  CROP  P08 P08_c01.jpg scan_box=1287,1195,1596,1298 size=700x233
2026-12-02 12:03:52 UTC  CROP  P09 P09_c01.jpg scan_box=644,1304,815,1408 size=700x426
2026-12-02 12:03:53 UTC  CROP  P10 P10_c01.jpg scan_box=803,1309,965,1388 size=700x341
2026-12-02 12:03:53 UTC  CROP  P11 P11_c01.jpg scan_box=966,1286,1166,1386 size=700x350
2026-12-02 12:03:53 UTC  CROP  P13 P13_c01.jpg scan_box=597,1462,855,1556 size=700x255
2026-12-02 12:03:54 UTC  CROP  P14 P14_c01.jpg scan_box=865,1454,1074,1585 size=700x439
2026-12-02 12:03:54 UTC  CROP  P15 P15_c01.jpg scan_box=1272,1369,1666,1521 size=700x270
2026-12-02 12:03:54 UTC  CROP  P16 P16_c01.jpg scan_box=136,1119,305,1238 size=700x493 on=G04
2026-12-02 12:03:55 UTC  CROP  P17 P17_c01.jpg scan_box=94,1232,303,1349 size=700x392 on=G04
2026-12-02 12:03:55 UTC  CROP  P18 P18_c01.jpg scan_box=35,1352,380,1619 size=700x542 on=G04
2026-12-02 12:03:56 UTC  CROP  P19 P19_c01.jpg scan_box=17,1610,351,1908 size=700x625
2026-12-02 12:04:54 UTC  CROP  P20 P20_c01.jpg scan_box=440,1574,823,1709 size=700x247
2026-12-02 12:04:54 UTC  CROP  P21 P21_c01.jpg scan_box=1186,1648,1654,1746 size=700x147
2026-12-02 12:04:54 UTC  CROP  P22 P22_c01.jpg scan_box=1018,1716,1670,1855 size=700x149
2026-12-02 12:04:54 UTC  CROP  P22 P22_c02.jpg scan_box=1486,1735,1671,1844 size=700x412
2026-12-02 12:04:55 UTC  CROP  P25 P25_c01.jpg scan_box=738,1858,898,1954 size=700x420
2026-12-02 12:04:55 UTC  CROP  P26 P26_c01.jpg scan_box=1323,1829,1654,1988 size=700x336
2026-12-02 12:04:55 UTC  CROP  P27 P27_c01.jpg scan_box=473,1955,601,2074 size=700x651
2026-12-02 12:04:55 UTC  CROP  P28 P28_c01.jpg scan_box=601,1911,1251,2057 size=700x157
2026-12-02 12:04:55 UTC  CROP  P29 P29_c01.jpg scan_box=585,2030,1217,2216 size=700x206
2026-12-02 12:04:56 UTC  CROP  P30 P30_c01.jpg scan_box=629,2202,956,2296 size=700x201
2026-12-02 12:04:56 UTC  CROP  P31 P31_c01.jpg scan_box=942,2178,1648,2269 size=700x90
2026-12-02 12:04:56 UTC  CROP  P32 P32_c01.jpg scan_box=608,2237,960,2326 size=700x177
2026-12-02 12:04:56 UTC  CROP  P33 P33_c01.jpg scan_box=645,2271,939,2337 size=700x157
2026-12-02 12:04:57 UTC  CROP  P34 P34_c01.jpg scan_box=906,2251,1643,2337 size=700x82
2026-12-02 12:04:57 UTC  CROP  P35 P35_c01.jpg scan_box=106,2038,206,2151 size=619x700
2026-12-02 12:04:57 UTC  CROP  P36 P36_c01.jpg scan_box=168,2120,273,2230 size=668x700
2026-12-02 12:04:57 UTC  CROP  P37 P37_c01.jpg scan_box=198,1955,300,2097 size=503x700
2026-12-02 12:04:58 UTC  CROP  P38 P38_c01.jpg scan_box=273,2109,534,2339 size=700x617
2026-12-02 12:05:30 UTC  CROP  P35 P35_c02.jpg scan_box=104,1964,348,2250 size=597x700
2026-12-02 12:07:26 UTC  READINGS  places=32 letters=64 seen_sha256=dd9e21dbab5db0949cd5bca9c2290f3180580b7e02a194c77b97dd9cb43d283c
2026-12-02 12:09:39 UTC  CROP  P31 P31_c02.jpg scan_box=1454,2083,1662,2204 size=700x407
2026-12-02 12:13:53 UTC  CROP  X01 X01_c01.jpg scan_box=1256,2212,1661,2294 size=700x142 on=G04
2026-12-02 12:19:33 UTC  APPLY  places=32 changed=7 page_sha256=74919d9e4d39a07d4c7ca9d880b5954d85e0deb0f868e0d9a8767d490c6e366d answers_sha256=7a66cca67b5389895ace9e77742440c146788a6f99f2707283ad070e42b78d75 unknown_commands=0
2026-12-02 12:19:33 UTC  DONE  all conditions hold
2026-12-02 12:23:20 UTC  DONE  all conditions hold
```
