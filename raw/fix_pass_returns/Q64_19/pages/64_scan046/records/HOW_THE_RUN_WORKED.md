# How the run worked: Q64_19_64_046

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q64_19_64_046

Page: cote 64, scan 46. Written by tools/done.py from out/progress.log, 2026-12-03 15:18:12 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 2 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| PLAIN | 1 |
| SENSE | 2 |
| SKELETON | 6 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 11 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:12:45 UTC  PLACES  places=18 pictures=5 his=0 placed_by_map=33
2026-12-03 15:13:51 UTC  CROP  P02 P02_c01.jpg scan_box=560,174,677,222 size=700x287
2026-12-03 15:13:51 UTC  CROP  P03 P03_c01.jpg scan_box=371,200,736,255 size=700x105
2026-12-03 15:13:51 UTC  CROP  P07 P07_c01.jpg scan_box=1507,243,1630,293 size=700x285
2026-12-03 15:13:51 UTC  CROP  P11 P11_c01.jpg scan_box=286,511,369,584 size=700x616
2026-12-03 15:13:52 UTC  CROP  P14 P14_c01.jpg scan_box=294,622,554,710 size=700x237
2026-12-03 15:13:52 UTC  CROP  P16 P16_c01.jpg scan_box=1296,611,1585,703 size=700x223
2026-12-03 15:13:52 UTC  CROP  P17 P17_c01.jpg scan_box=828,927,1031,1004 size=700x266
2026-12-03 15:13:52 UTC  CROP  P17 P17_c02.jpg scan_box=1257,798,1396,868 size=700x353
2026-12-03 15:13:53 UTC  CROP  P19 P19_c01.jpg scan_box=552,1224,675,1288 size=700x364
2026-12-03 15:13:53 UTC  CROP  P20 P20_c01.jpg scan_box=513,1306,682,1388 size=700x340
2026-12-03 15:13:53 UTC  CROP  P21 P21_c01.jpg scan_box=859,1398,1008,1509 size=700x521
2026-12-03 15:13:54 UTC  CROP  P22 P22_c01.jpg scan_box=1036,1370,1614,1480 size=700x133
2026-12-03 15:13:54 UTC  CROP  P23 P23_c01.jpg scan_box=1144,1491,1200,1594 size=381x700
2026-12-03 15:13:54 UTC  CROP  P26 P26_c01.jpg scan_box=1535,1662,1602,1793 size=358x700
2026-12-03 15:13:54 UTC  CROP  P27 P27_c01.jpg scan_box=699,1812,820,1888 size=700x440
2026-12-03 15:13:55 UTC  CROP  P28 P28_c01.jpg scan_box=763,1890,1011,1980 size=700x254
2026-12-03 15:13:55 UTC  CROP  P29 P29_c01.jpg scan_box=478,1998,795,2216 size=700x481
2026-12-03 15:13:55 UTC  CROP  P29 P29_c02.jpg scan_box=923,1970,1264,2200 size=700x472
2026-12-03 15:13:56 UTC  CROP  P32 P32_c01.jpg scan_box=1264,2198,1462,2280 size=700x290
2026-12-03 15:13:56 UTC  CROP  P33 P33_c01.jpg scan_box=1258,2268,1389,2329 size=700x326
2026-12-03 15:15:19 UTC  READINGS  places=18 letters=35 seen_sha256=f7a045f7688fc06de983e3a7eb5806cd2b717fdd60951bddc2aaa61fa6c3c0ac
2026-12-03 15:18:12 UTC  APPLY  places=18 changed=7 page_sha256=2d4a022d380f4a436cca32c8baacdf4c5856c86434c33d333911d82e14304b48 answers_sha256=a5340662c2d1fd5d3efc752d71d921ba1b340690958b4c26835d5627a68cc82f unknown_commands=0
2026-12-03 15:18:12 UTC  DONE  all conditions hold
```
