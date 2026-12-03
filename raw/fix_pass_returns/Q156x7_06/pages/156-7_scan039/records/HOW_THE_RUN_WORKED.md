# How the run worked: Q156x7_06_156-7_039

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x7_06_156-7_039

Page: cote 156-7, scan 39. Written by tools/done.py from out/progress.log, 2026-12-03 19:40:53 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 3 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 6 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 8 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-03 19:35:03 UTC  PLACES  places=15 pictures=4 his=0 placed_by_map=18
2026-12-03 19:35:55 UTC  CROP  P01 P01_c01.jpg scan_box=1153,341,1283,432 size=700x490
2026-12-03 19:35:55 UTC  CROP  P02 P02_c01.jpg scan_box=508,485,799,579 size=700x226
2026-12-03 19:35:56 UTC  CROP  P03 P03_c01.jpg scan_box=945,446,1195,567 size=700x339
2026-12-03 19:35:56 UTC  CROP  P04 P04_c01.jpg scan_box=1169,680,1321,773 size=700x428
2026-12-03 19:35:56 UTC  CROP  P04 P04_c02.jpg scan_box=1323,681,1579,776 size=700x260
2026-12-03 19:35:56 UTC  CROP  P04 P04_c03.jpg scan_box=634,632,722,744 size=550x700
2026-12-03 19:35:56 UTC  CROP  P05 P05_c01.jpg scan_box=702,942,801,1009 size=700x474
2026-12-03 19:35:56 UTC  CROP  P08 P08_c01.jpg scan_box=912,1464,1187,1592 size=700x326
2026-12-03 19:35:56 UTC  CROP  P09 P09_c01.jpg scan_box=545,1585,882,1678 size=700x193
2026-12-03 19:35:57 UTC  CROP  P10 P10_c01.jpg scan_box=754,1684,877,1751 size=700x381
2026-12-03 19:35:57 UTC  CROP  P11 P11_c01.jpg scan_box=802,1756,1098,1842 size=700x203
2026-12-03 19:35:57 UTC  CROP  P11 P11_c02.jpg scan_box=1080,1789,1598,1923 size=700x181
2026-12-03 19:35:57 UTC  CROP  P12 P12_c01.jpg scan_box=324,1976,455,2045 size=700x369
2026-12-03 19:35:57 UTC  CROP  P13 P13_c01.jpg scan_box=611,1932,901,2040 size=700x261
2026-12-03 19:35:57 UTC  CROP  P14 P14_c01.jpg scan_box=1446,1889,1647,2003 size=700x397
2026-12-03 19:35:57 UTC  CROP  P15 P15_c01.jpg scan_box=258,2024,583,2161 size=700x295
2026-12-03 19:35:58 UTC  CROP  P17 P17_c01.jpg scan_box=295,2265,557,2330 size=700x174
2026-12-03 19:35:58 UTC  CROP  P18 P18_c01.jpg scan_box=1123,2286,1610,2347 size=700x88
2026-12-03 19:36:53 UTC  READINGS  places=15 letters=27 seen_sha256=831492c2f9b584c0cbc8938042eb097cf7d1029ecd7159f509938d3b2a1cff5c
2026-12-03 19:37:53 UTC  CROP  X01 X01_c01.jpg scan_box=1029,1929,1210,2017 size=700x340 on=G04
2026-12-03 19:39:38 UTC  APPLY  places=15 changed=9 page_sha256=1ca12b2642208b51d87d21c9cfff60567c713c7cad2b6623ba58862fa657b934 answers_sha256=9b7f73a1d91a27b9c47dff69aea18f76e852cc2109b855a049ba09552c7887e1 unknown_commands=0
2026-12-03 19:39:38 UTC  DONE  all conditions hold
2026-12-03 19:40:53 UTC  DONE  all conditions hold
```
