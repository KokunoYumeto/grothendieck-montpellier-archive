# How the run worked: Q87_03_87_018

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q87_03_87_018

Page: cote 87, scan 18. Written by tools/done.py from out/progress.log, 2026-12-02 10:01:39 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 32 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 37 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

32 places listed.

| by choice | places |
|---|---|
| a letter | 19 |
| mine | 6 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 7 |
| SENSE | 2 |
| SKELETON | 4 |
| STROKE | 14 |

| confidence | places |
|---|---|
| high | 23 |
| low | 2 |
| medium | 7 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 21 |
| kept, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:37:54 UTC  PLACES  places=32 pictures=6 his=0 placed_by_map=36
2026-12-02 09:40:23 UTC  CROP  P01 P01_c01.jpg scan_box=1241,72,1536,150 size=700x185
2026-12-02 09:40:23 UTC  CROP  P02 P02_c01.jpg scan_box=597,197,681,287 size=653x700
2026-12-02 09:40:24 UTC  CROP  P03 P03_c01.jpg scan_box=1443,310,1510,392 size=572x700
2026-12-02 09:40:24 UTC  CROP  P04 P04_c01.jpg scan_box=319,414,396,497 size=649x700
2026-12-02 09:40:24 UTC  CROP  P05 P05_c01.jpg scan_box=999,399,1558,514 size=700x144
2026-12-02 09:40:24 UTC  CROP  P06 P06_c01.jpg scan_box=439,510,673,587 size=700x230
2026-12-02 09:40:24 UTC  CROP  P06 P06_c02.jpg scan_box=699,502,932,610 size=700x324
2026-12-02 09:40:24 UTC  CROP  P07 P07_c01.jpg scan_box=1019,521,1099,596 size=700x656
2026-12-02 09:40:25 UTC  CROP  P08 P08_c01.jpg scan_box=414,663,875,749 size=700x131
2026-12-02 09:40:25 UTC  CROP  P09 P09_c01.jpg scan_box=1346,807,1466,890 size=700x484
2026-12-02 09:40:25 UTC  CROP  P11 P11_c01.jpg scan_box=1126,949,1246,1015 size=700x385
2026-12-02 09:40:25 UTC  CROP  P13 P13_c01.jpg scan_box=960,977,1089,1053 size=700x412
2026-12-02 09:40:25 UTC  CROP  P15 P15_c01.jpg scan_box=743,1085,820,1158 size=700x664
2026-12-02 09:40:25 UTC  CROP  P16 P16_c01.jpg scan_box=888,1135,1048,1195 size=700x262
2026-12-02 09:40:26 UTC  CROP  P17 P17_c01.jpg scan_box=1450,1155,1657,1218 size=700x213 on=G04
2026-12-02 09:40:26 UTC  CROP  P18 P18_c01.jpg scan_box=1104,1188,1247,1233 size=700x220 on=G04
2026-12-02 09:40:26 UTC  CROP  P19 P19_c01.jpg scan_box=1395,1191,1587,1244 size=700x193 on=G04
2026-12-02 09:40:26 UTC  CROP  P20 P20_c01.jpg scan_box=618,1202,719,1277 size=700x520
2026-12-02 09:40:26 UTC  CROP  P21 P21_c01.jpg scan_box=790,1193,1030,1271 size=700x228
2026-12-02 09:40:27 UTC  CROP  P22 P22_c01.jpg scan_box=1000,1198,1115,1286 size=700x536
2026-12-02 09:40:27 UTC  CROP  P23 P23_c01.jpg scan_box=1508,1216,1596,1288 size=700x573
2026-12-02 09:40:27 UTC  CROP  P25 P25_c01.jpg scan_box=607,1376,685,1446 size=700x628
2026-12-02 09:40:27 UTC  CROP  P26 P26_c01.jpg scan_box=299,1675,695,1776 size=700x179
2026-12-02 09:40:27 UTC  CROP  P26 P26_c02.jpg scan_box=757,1678,1098,1775 size=700x199
2026-12-02 09:40:27 UTC  CROP  P27 P27_c01.jpg scan_box=1211,1770,1506,1872 size=700x242
2026-12-02 09:40:28 UTC  CROP  P28 P28_c01.jpg scan_box=944,1881,1058,1954 size=700x448
2026-12-02 09:40:28 UTC  CROP  P30 P30_c01.jpg scan_box=1398,1868,1591,1949 size=700x294
2026-12-02 09:40:28 UTC  CROP  P31 P31_c01.jpg scan_box=861,1937,1317,2021 size=700x129
2026-12-02 09:40:28 UTC  CROP  P31 P31_c02.jpg scan_box=1262,1924,1654,2021 size=700x173
2026-12-02 09:40:28 UTC  CROP  P32 P32_c01.jpg scan_box=1262,1986,1506,2076 size=700x258
2026-12-02 09:40:29 UTC  CROP  P33 P33_c01.jpg scan_box=920,2076,1061,2159 size=700x412
2026-12-02 09:40:29 UTC  CROP  P34 P34_c01.jpg scan_box=1369,2178,1525,2238 size=700x269
2026-12-02 09:40:29 UTC  CROP  P35 P35_c01.jpg scan_box=170,2195,686,2280 size=700x115
2026-12-02 09:40:29 UTC  CROP  P35 P35_c02.jpg scan_box=685,2192,1187,2273 size=700x113
2026-12-02 09:40:29 UTC  CROP  P36 P36_c01.jpg scan_box=773,2247,899,2317 size=700x389
2026-12-02 09:40:30 UTC  CROP  P37 P37_c01.jpg scan_box=17,1805,333,2097 size=700x647 on=G05
2026-12-02 09:42:19 UTC  CROP  P35 P35_c03.jpg scan_box=1155,2184,1635,2275 size=700x133
2026-12-02 09:43:16 UTC  READINGS  places=32 letters=63 seen_sha256=deb578e2089c08f1888ba325b6c0dab0c0c75c2b95ce7c6b9d2d903954ba1bde
2026-12-02 09:48:45 UTC  APPLY  places=32 changed=21 page_sha256=d7b37e6ca7c904769b057e9754c54c4a701ae1edcc88ba70470620cb30bb5d6d answers_sha256=fd2236787b7b3de34645b218289b49b795160f97ecd5285b0444c1b359a0ce17 unknown_commands=0
2026-12-02 09:48:45 UTC  DONE  all conditions hold
2026-12-02 10:01:39 UTC  DONE  all conditions hold
```
