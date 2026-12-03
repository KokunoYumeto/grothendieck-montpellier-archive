# How the run worked: Q156x8_10_156-8_052

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x8_10_156-8_052

Page: cote 156-8, scan 52. Written by tools/done.py from out/progress.log, 2026-12-03 19:45:26 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 7 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 11 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-03 19:39:17 UTC  PLACES  places=16 pictures=3 his=0 placed_by_map=20
2026-12-03 19:39:55 UTC  CROP  P01 P01_c01.jpg scan_box=420,136,542,241 size=700x602
2026-12-03 19:39:55 UTC  CROP  P01 P01_c02.jpg scan_box=688,254,926,370 size=700x341
2026-12-03 19:39:55 UTC  CROP  P03 P03_c01.jpg scan_box=1331,325,1572,414 size=700x259
2026-12-03 19:39:55 UTC  CROP  P06 P06_c01.jpg scan_box=628,816,1071,917 size=700x160 on=G01
2026-12-03 19:39:55 UTC  CROP  P08 P08_c01.jpg scan_box=260,931,507,1022 size=700x258
2026-12-03 19:39:56 UTC  CROP  P10 P10_c01.jpg scan_box=273,1006,469,1090 size=700x300
2026-12-03 19:39:56 UTC  CROP  P11 P11_c01.jpg scan_box=1014,931,1148,1025 size=700x491
2026-12-03 19:39:56 UTC  CROP  P12 P12_c01.jpg scan_box=1289,899,1532,1005 size=700x305
2026-12-03 19:39:56 UTC  CROP  P14 P14_c01.jpg scan_box=525,1202,822,1312 size=700x259
2026-12-03 19:39:56 UTC  CROP  P14 P14_c02.jpg scan_box=867,1193,1074,1299 size=700x358
2026-12-03 19:39:56 UTC  CROP  P15 P15_c01.jpg scan_box=1110,1159,1480,1257 size=700x185
2026-12-03 19:39:57 UTC  CROP  P16 P16_c01.jpg scan_box=528,1404,1140,1584 size=700x206 on=G03
2026-12-03 19:39:57 UTC  CROP  P17 P17_c01.jpg scan_box=637,1774,908,1891 size=700x302 on=G03
2026-12-03 19:40:48 UTC  CROP  P15 P15_c02.jpg scan_box=1138,1235,1649,1338 size=700x141 on=G03
2026-12-03 19:40:48 UTC  CROP  P16 P16_c02.jpg scan_box=350,1361,852,1450 size=700x124 on=G03
2026-12-03 19:40:49 UTC  CROP  P18 P18_c01.jpg scan_box=1311,1756,1655,1888 size=700x269
2026-12-03 19:40:49 UTC  CROP  P19 P19_c01.jpg scan_box=547,2005,858,2152 size=700x331
2026-12-03 19:40:49 UTC  CROP  P20 P20_c01.jpg scan_box=930,2189,1572,2302 size=700x123
2026-12-03 19:40:49 UTC  CROP  P21 P21_c01.jpg scan_box=1300,208,1653,343 size=700x268 on=G01
2026-12-03 19:40:49 UTC  CROP  P22 P22_c01.jpg scan_box=30,1322,349,1787 size=480x700 on=G03
2026-12-03 19:41:32 UTC  READINGS  places=16 letters=31 seen_sha256=4220569d6d3e2d45cd32c218f7fac4d58f2ef597231d0a8bbbb985299b1b3f5e
2026-12-03 19:45:01 UTC  APPLY-STOPPED  rows P16 and P22 cover the same stretch of the page; decide them as one: give both the same reading of the whole stretch.
2026-12-03 19:45:26 UTC  APPLY  places=16 changed=9 page_sha256=4dfb20b725c8cd49ce78cdc05992929a02bf224b90628f27d2c578934ff1b108 answers_sha256=8678e9c316ae4d2404e780c3a802444d835bf364ed886f9b9cfd3645abd89602 unknown_commands=0
2026-12-03 19:45:26 UTC  DONE  all conditions hold
```
