# How the run worked: Q157x5a_14_157-5_598

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5a_14_157-5_598

Page: cote 157-5, scan 598. Written by tools/done.py from out/progress.log, 2026-12-03 20:22:32 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 5 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| low | 5 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:18:23 UTC  PLACES  places=16 pictures=2 his=0 placed_by_map=28
2026-12-03 20:18:31 UTC  CROP  P01 P01_c01.jpg scan_box=788,99,1016,206 size=700x329
2026-12-03 20:18:31 UTC  CROP  P04 P04_c01.jpg scan_box=520,388,745,503 size=700x358
2026-12-03 20:18:32 UTC  CROP  P05 P05_c01.jpg scan_box=1314,305,1498,438 size=700x506
2026-12-03 20:18:32 UTC  CROP  P06 P06_c01.jpg scan_box=233,505,461,623 size=700x362
2026-12-03 20:18:32 UTC  CROP  P07 P07_c01.jpg scan_box=463,480,679,587 size=700x347
2026-12-03 20:18:32 UTC  CROP  P09 P09_c01.jpg scan_box=632,610,877,720 size=700x314
2026-12-03 20:18:32 UTC  CROP  P11 P11_c01.jpg scan_box=1320,543,1663,728 size=700x378
2026-12-03 20:18:32 UTC  CROP  P13 P13_c01.jpg scan_box=965,661,1343,782 size=700x224
2026-12-03 20:18:32 UTC  CROP  P17 P17_c01.jpg scan_box=652,1030,1233,1182 size=700x183
2026-12-03 20:18:32 UTC  CROP  P19 P19_c01.jpg scan_box=223,1343,589,1514 size=700x327
2026-12-03 20:18:44 UTC  CROP  P20 P20_c01.jpg scan_box=232,1513,586,1647 size=700x265
2026-12-03 20:18:44 UTC  CROP  P21 P21_c01.jpg scan_box=809,1411,1071,1540 size=700x345
2026-12-03 20:18:44 UTC  CROP  P25 P25_c01.jpg scan_box=257,1669,1193,1891 size=700x166
2026-12-03 20:18:44 UTC  CROP  P26 P26_c01.jpg scan_box=378,1857,610,1996 size=700x419
2026-12-03 20:18:44 UTC  CROP  P27 P27_c01.jpg scan_box=678,1915,842,2035 size=700x512
2026-12-03 20:18:44 UTC  CROP  P29 P29_c01.jpg scan_box=12,1915,367,2349 size=573x700 on=G02
2026-12-03 20:18:45 UTC  CROP  P29 P29_c02.jpg scan_box=310,1659,682,2125 size=559x700 on=G02
2026-12-03 20:18:45 UTC  CROP  P29 P29_c03.jpg scan_box=564,1481,842,1819 size=576x700 on=G02
2026-12-03 20:18:45 UTC  CROP  X01 X01_c01.jpg scan_box=931,1056,1341,1197 size=700x241 on=G02
2026-12-03 20:19:09 UTC  READINGS  places=16 letters=16 seen_sha256=94288a6b2627f429b2de00bd3feeaae6f20023982b466ce9e17b4513edd788d3
2026-12-03 20:19:18 UTC  CROP  X02 X02_c01.jpg scan_box=1230,908,1523,1041 size=700x318 on=G02
2026-12-03 20:20:10 UTC  APPLY  places=16 changed=10 page_sha256=02c2fe1ca27ea82308256268c6444733c9b64599c0cc59f2eee7bfeef5e96111 answers_sha256=7b094d8b26e31e7adeb1f9c31c5f400d1f2486a9f88a04be536614875172308f unknown_commands=0
2026-12-03 20:20:10 UTC  DONE  all conditions hold
2026-12-03 20:22:32 UTC  DONE  all conditions hold
```
