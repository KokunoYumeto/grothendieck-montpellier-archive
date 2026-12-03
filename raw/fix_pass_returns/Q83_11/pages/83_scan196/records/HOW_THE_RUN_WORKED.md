# How the run worked: Q83_11_83_196

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q83_11_83_196

Page: cote 83, scan 196. Written by tools/done.py from out/progress.log, 2026-12-03 15:21:35 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| mine | 15 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 15 |
| PAGE | 1 |
| SKELETON | 6 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 14 |
| low | 3 |
| medium | 6 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 19 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:13:23 UTC  PLACES  places=23 pictures=9 his=0 placed_by_map=54
2026-12-03 15:14:40 UTC  CROP  P01 P01_c01.jpg scan_box=488,244,628,283 size=700x195
2026-12-03 15:14:41 UTC  CROP  P05 P05_c01.jpg scan_box=1439,290,1658,332 size=700x134
2026-12-03 15:14:41 UTC  CROP  P06 P06_c01.jpg scan_box=940,329,1468,389 size=700x80
2026-12-03 15:14:41 UTC  CROP  P07 P07_c01.jpg scan_box=180,510,302,556 size=700x264
2026-12-03 15:14:41 UTC  CROP  P08 P08_c01.jpg scan_box=1434,506,1665,552 size=700x139
2026-12-03 15:14:42 UTC  CROP  P10 P10_c01.jpg scan_box=707,599,795,662 size=700x501
2026-12-03 15:14:42 UTC  CROP  P11 P11_c01.jpg scan_box=374,663,434,723 size=700x700
2026-12-03 15:14:42 UTC  CROP  P13 P13_c01.jpg scan_box=1415,651,1486,700 size=700x483
2026-12-03 15:14:43 UTC  CROP  P15 P15_c01.jpg scan_box=284,768,346,821 size=700x598
2026-12-03 15:14:43 UTC  CROP  P20 P20_c01.jpg scan_box=1473,795,1668,870 size=700x269
2026-12-03 15:14:43 UTC  CROP  P21 P21_c01.jpg scan_box=768,877,1104,921 size=700x92
2026-12-03 15:14:43 UTC  CROP  P26 P26_c01.jpg scan_box=1204,1036,1336,1080 size=700x233
2026-12-03 15:14:44 UTC  CROP  P29 P29_c01.jpg scan_box=530,1193,601,1248 size=700x542
2026-12-03 15:14:44 UTC  CROP  P31 P31_c01.jpg scan_box=311,1214,506,1308 size=700x337
2026-12-03 15:14:44 UTC  CROP  P33 P33_c01.jpg scan_box=356,1303,612,1349 size=700x126
2026-12-03 15:14:44 UTC  CROP  P35 P35_c01.jpg scan_box=1189,1278,1619,1351 size=700x119
2026-12-03 15:14:45 UTC  CROP  P39 P39_c01.jpg scan_box=1104,1455,1186,1511 size=700x478
2026-12-03 15:14:45 UTC  CROP  P41 P41_c01.jpg scan_box=1213,1546,1586,1615 size=700x129
2026-12-03 15:14:45 UTC  CROP  P42 P42_c01.jpg scan_box=927,1586,1092,1670 size=700x356
2026-12-03 15:14:45 UTC  CROP  P47 P47_c01.jpg scan_box=602,1791,851,1851 size=700x169
2026-12-03 15:14:45 UTC  CROP  P50 P50_c01.jpg scan_box=678,1835,1138,1900 size=700x99
2026-12-03 15:14:46 UTC  CROP  P51 P51_c01.jpg scan_box=1349,1861,1509,1939 size=700x341
2026-12-03 15:14:46 UTC  CROP  P54 P54_c01.jpg scan_box=1009,2061,1093,2117 size=700x467
2026-12-03 15:16:39 UTC  READINGS  places=23 letters=23 seen_sha256=33b9759e8b44d0b5a48c38b0fc0c627cc5e9506a98bfb5064e180e5fb2a2f097
2026-12-03 15:18:02 UTC  CROP  X01 X01_c01.jpg scan_box=1243,746,1532,801 size=700x133 on=G03
2026-12-03 15:19:59 UTC  CROP  P46 P46_c01.jpg scan_box=166,1709,244,1776 size=700x601 on=G07
2026-12-03 15:21:35 UTC  APPLY  places=23 changed=19 page_sha256=7725a5fa815d9876c0828612857a449df4000bdc6c9c7dfa4a15afd52a23ae5f answers_sha256=4bc2edf21367b8fe8d3a6040d72ec12f5ca31473e8b2c15a6f8dfb1d61667eb9 unknown_commands=0
2026-12-03 15:21:35 UTC  DONE  all conditions hold
```
