# How the run worked: Q157x3_13_157-3_066

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_13_157-3_066

Page: cote 157-3, scan 66. Written by tools/done.py from out/progress.log, 2026-12-03 16:03:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 11 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| SKELETON | 6 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 11 |
| low | 3 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 16 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:49:05 UTC  PLACES  places=16 pictures=5 his=0 placed_by_map=31
2026-12-03 15:50:14 UTC  CROP  P02 P02_c01.jpg scan_box=363,250,535,313 size=700x256
2026-12-03 15:50:14 UTC  CROP  P06 P06_c01.jpg scan_box=593,357,1011,479 size=700x204
2026-12-03 15:50:15 UTC  CROP  P09 P09_c01.jpg scan_box=576,592,1010,725 size=700x215
2026-12-03 15:50:15 UTC  CROP  P09 P09_c02.jpg scan_box=1155,592,1418,704 size=700x298
2026-12-03 15:50:15 UTC  CROP  P09 P09_c03.jpg scan_box=1402,594,1658,700 size=700x290
2026-12-03 15:50:15 UTC  CROP  P10 P10_c01.jpg scan_box=166,753,430,838 size=700x225
2026-12-03 15:50:16 UTC  CROP  P11 P11_c01.jpg scan_box=740,707,1005,776 size=700x182
2026-12-03 15:50:16 UTC  CROP  P13 P13_c01.jpg scan_box=1110,849,1180,941 size=533x700
2026-12-03 15:50:16 UTC  CROP  P14 P14_c01.jpg scan_box=210,980,391,1057 size=700x298
2026-12-03 15:50:16 UTC  CROP  P15 P15_c01.jpg scan_box=1319,919,1450,990 size=700x379
2026-12-03 15:50:16 UTC  CROP  P16 P16_c01.jpg scan_box=586,1189,985,1343 size=700x270
2026-12-03 15:50:17 UTC  CROP  P20 P20_c01.jpg scan_box=217,1682,393,1778 size=700x382
2026-12-03 15:50:17 UTC  CROP  P21 P21_c01.jpg scan_box=592,1600,886,1738 size=700x329 on=G04
2026-12-03 15:50:17 UTC  CROP  P21 P21_c02.jpg scan_box=800,1604,1189,1740 size=700x245 on=G04
2026-12-03 15:50:18 UTC  CROP  P23 P23_c01.jpg scan_box=308,1763,475,1842 size=700x331
2026-12-03 15:50:18 UTC  CROP  P26 P26_c01.jpg scan_box=388,2001,487,2059 size=700x410
2026-12-03 15:50:18 UTC  CROP  P28 P28_c01.jpg scan_box=492,2138,708,2225 size=700x282
2026-12-03 15:50:18 UTC  CROP  P29 P29_c01.jpg scan_box=714,2124,886,2213 size=700x362
2026-12-03 15:50:18 UTC  CROP  P33 P33_c01.jpg scan_box=7,2151,368,2341 size=700x368 on=G04
2026-12-03 15:52:40 UTC  READINGS  places=16 letters=16 seen_sha256=564f4d86b3eeaf18d37b9b4e1d4b95c0ef06ca3675ac1cf62c8cfeaba3714b61
2026-12-03 15:54:01 UTC  CROP  X01 X01_c01.jpg scan_box=1173,1500,1327,1595 size=700x432 on=G04
2026-12-03 15:54:01 UTC  CROP  X02 X02_c01.jpg scan_box=828,1586,1146,1684 size=700x216 on=G04
2026-12-03 15:54:01 UTC  CROP  X03 X03_c01.jpg scan_box=294,2252,456,2343 size=700x393 on=G04
2026-12-03 15:55:32 UTC  CROP  P19 P19_c01.jpg scan_box=1131,1505,1302,1595 size=700x368 on=G04
2026-12-03 15:55:33 UTC  CROP  X04 X04_c01.jpg scan_box=709,507,926,702 size=700x629 on=G02
2026-12-03 15:59:00 UTC  APPLY  places=16 changed=16 page_sha256=870036325c1cb6968795f6e4f9ae6b1f8563f3fd37bcf95ea917b7d7566ee948 answers_sha256=cad2dedb36ddb885063b8526421d3f3276988b11e3a1d556e68d96782cca53a3 unknown_commands=0
2026-12-03 15:59:00 UTC  DONE  all conditions hold
2026-12-03 16:03:13 UTC  DONE  all conditions hold
```
