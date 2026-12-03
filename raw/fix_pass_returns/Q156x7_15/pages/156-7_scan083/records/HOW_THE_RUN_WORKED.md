# How the run worked: Q156x7_15_156-7_083

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x7_15_156-7_083

Page: cote 156-7, scan 83. Written by tools/done.py from out/progress.log, 2026-12-03 12:30:56 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 28 place pictures, 5 `_his` pictures |
| step 2, cut with crop.py | 30 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

28 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 7 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 9 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 6 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 18 |
| low | 3 |
| medium | 7 |

Flags (out/flags.tsv): 6.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 11 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:09:30 UTC  PLACES  places=28 pictures=7 his=5 placed_by_map=26
2026-12-03 12:10:53 UTC  CROP  P01 P01_c01.jpg scan_box=1348,58,1575,131 size=700x225
2026-12-03 12:10:53 UTC  CROP  P03 P03_c01.jpg scan_box=726,104,1094,192 size=700x167
2026-12-03 12:10:53 UTC  CROP  P06 P06_c01.jpg scan_box=1268,192,1609,278 size=700x177
2026-12-03 12:10:54 UTC  CROP  P07 P07_c01.jpg scan_box=1086,360,1578,462 size=700x145
2026-12-03 12:10:54 UTC  CROP  P11 P11_c01.jpg scan_box=528,717,737,795 size=700x261
2026-12-03 12:10:54 UTC  CROP  P12 P12_c01.jpg scan_box=1041,678,1462,764 size=700x143
2026-12-03 12:10:54 UTC  CROP  P13 P13_c01.jpg scan_box=988,751,1161,849 size=700x397
2026-12-03 12:10:54 UTC  CROP  P14 P14_c01.jpg scan_box=499,877,662,971 size=700x404
2026-12-03 12:10:54 UTC  CROP  P14 P14_c02.jpg scan_box=723,847,933,1002 size=700x517
2026-12-03 12:10:54 UTC  CROP  P15 P15_c01.jpg scan_box=1202,985,1610,1074 size=700x153
2026-12-03 12:10:55 UTC  CROP  P16 P16_c01.jpg scan_box=667,1083,984,1145 size=700x137
2026-12-03 12:10:55 UTC  CROP  P16 P16_c02.jpg scan_box=449,1209,548,1292 size=700x587
2026-12-03 12:10:55 UTC  CROP  P19 P19_c01.jpg scan_box=1200,1411,1404,1505 size=700x323
2026-12-03 12:10:55 UTC  CROP  P20 P20_c01.jpg scan_box=501,1643,792,1739 size=700x231
2026-12-03 12:10:55 UTC  CROP  P20 P20_c02.jpg scan_box=768,1687,996,1777 size=700x276
2026-12-03 12:10:55 UTC  CROP  P21 P21_c01.jpg scan_box=613,1793,783,1878 size=700x350
2026-12-03 12:10:55 UTC  CROP  P22 P22_c01.jpg scan_box=551,1916,951,2031 size=700x201
2026-12-03 12:10:56 UTC  CROP  P22 P22_c02.jpg scan_box=953,1892,1310,2006 size=700x224
2026-12-03 12:12:08 UTC  CROP  P23 P23_c01.jpg scan_box=361,2050,424,2115 size=678x700
2026-12-03 12:12:08 UTC  CROP  P24 P24_c01.jpg scan_box=422,2049,481,2112 size=656x700
2026-12-03 12:12:08 UTC  CROP  P25 P25_c01.jpg scan_box=476,2049,536,2111 size=677x700
2026-12-03 12:12:08 UTC  CROP  P26 P26_c01.jpg scan_box=331,2174,407,2256 size=649x700
2026-12-03 12:12:08 UTC  CROP  P27 P27_c01.jpg scan_box=395,2134,453,2194 size=677x700
2026-12-03 12:12:08 UTC  CROP  P28 P28_c01.jpg scan_box=446,2177,503,2243 size=605x700
2026-12-03 12:12:09 UTC  CROP  P29 P29_c01.jpg scan_box=26,2091,212,2162 size=700x267
2026-12-03 12:12:09 UTC  CROP  P30 P30_c01.jpg scan_box=26,2159,217,2221 size=700x227
2026-12-03 12:12:09 UTC  CROP  P31 P31_c01.jpg scan_box=1056,2012,1238,2092 size=700x308
2026-12-03 12:12:09 UTC  CROP  P32 P32_c01.jpg scan_box=821,2105,1049,2189 size=700x258
2026-12-03 12:12:09 UTC  CROP  P34 P34_c01.jpg scan_box=283,2252,594,2335 size=700x187
2026-12-03 12:12:09 UTC  CROP  P34 P34_c02.jpg scan_box=1343,2218,1662,2309 size=700x200
2026-12-03 12:13:36 UTC  READINGS  places=28 letters=55 seen_sha256=ea957e6aa8b2bc7ca5192c83ae5c78776e644a6c156371f94d8750450ab590d3
2026-12-03 12:15:23 UTC  CROP  X01 X01_c01.jpg scan_box=484,480,641,543 size=700x281 on=G02
2026-12-03 12:17:34 UTC  APPLY  places=28 changed=15 page_sha256=fc40b4bb7554b103dbb3b9d1684242fac1e592808a02b84e330a08f879f1a0a1 answers_sha256=b55e7618e5d6b4cb12c169314f3137d32941b2652deb2c1072c4dde052052b67 unknown_commands=0
2026-12-03 12:17:34 UTC  DONE  all conditions hold
2026-12-03 12:24:54 UTC  APPLY  places=28 changed=15 page_sha256=a22e9d8598da9733556cb2c255ba39f3413822f5bc3de2c41a0c190026cdc781 answers_sha256=58311116d3092c8ebb0b640bd1d23fb1cb753bf8a10611b10955b631a39632e0 unknown_commands=0
2026-12-03 12:24:54 UTC  DONE  all conditions hold
2026-12-03 12:28:03 UTC  APPLY  places=28 changed=15 page_sha256=a22e9d8598da9733556cb2c255ba39f3413822f5bc3de2c41a0c190026cdc781 answers_sha256=a9cadb7f5707d4f545d389813799a345f9c0e8725718006d5cbde21ae2d29e10 unknown_commands=0
2026-12-03 12:28:03 UTC  DONE  all conditions hold
2026-12-03 12:30:56 UTC  DONE  all conditions hold
```
