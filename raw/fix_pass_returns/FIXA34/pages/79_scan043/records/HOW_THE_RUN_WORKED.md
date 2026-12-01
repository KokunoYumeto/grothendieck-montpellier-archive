# How the run worked: FIXA34_79_043

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA34_79_043

Page: cote 79, scan 43. Written by tools/done.py from out/progress.log, 2026-12-01 15:44:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 3 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 4 |
| PLAIN | 1 |
| SKELETON | 1 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 12 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 10:58:57 UTC  PLACES  places=17 pictures=6 his=0 placed_by_map=0
2026-12-01 11:00:08 UTC  CROP  P01 P01_c01.jpg scan_box=1348,48,1644,156 size=700x255
2026-12-01 11:00:11 UTC  CROP  P02 P02_c01.jpg scan_box=648,249,870,322 size=700x230
2026-12-01 11:00:16 UTC  CROP  P03 P03_c01.jpg scan_box=667,428,956,532 size=700x252
2026-12-01 11:00:21 UTC  CROP  P03 P03_c02.jpg scan_box=1196,386,1528,523 size=700x289
2026-12-01 11:00:27 UTC  CROP  P04 P04_c01.jpg scan_box=258,681,692,784 size=700x166
2026-12-01 11:00:34 UTC  CROP  P05 P05_c01.jpg scan_box=863,664,1100,757 size=700x275
2026-12-01 11:00:37 UTC  CROP  P06 P06_c01.jpg scan_box=267,764,482,848 size=700x273
2026-12-01 11:00:42 UTC  CROP  P07 P07_c01.jpg scan_box=816,754,1246,859 size=700x171
2026-12-01 11:00:46 UTC  CROP  P08 P08_c01.jpg scan_box=270,930,550,1011 size=700x202
2026-12-01 11:00:52 UTC  CROP  P09 P09_c01.jpg scan_box=1448,834,1651,922 size=700x303
2026-12-01 11:00:55 UTC  CROP  P10 P10_c01.jpg scan_box=1496,1086,1651,1151 size=700x294
2026-12-01 11:00:58 UTC  CROP  P10 P10_c02.jpg scan_box=237,1273,340,1350 size=700x523
2026-12-01 11:01:01 UTC  CROP  P11 P11_c01.jpg scan_box=642,1304,832,1409 size=700x387 on=G04
2026-12-01 11:01:04 UTC  CROP  P11 P11_c02.jpg scan_box=945,1291,1161,1392 size=700x327 on=G04
2026-12-01 11:01:10 UTC  CROP  P11 P11_c03.jpg scan_box=1268,1284,1419,1375 size=700x422 on=G04
2026-12-01 11:01:20 UTC  CROP  P12 P12_c01.jpg scan_box=926,1405,1192,1521 size=700x305
2026-12-01 11:01:26 UTC  CROP  P13 P13_c01.jpg scan_box=453,1493,1143,1776 size=700x287 on=page.jpg
2026-12-01 11:01:38 UTC  CROP  P13 P13_c02.jpg scan_box=1098,1489,1644,1737 size=700x318 on=page.jpg
2026-12-01 11:01:50 UTC  CROP  P14 P14_c01.jpg scan_box=850,2014,1090,2109 size=700x277
2026-12-01 11:01:58 UTC  CROP  P15 P15_c01.jpg scan_box=981,2106,1065,2174 size=700x567
2026-12-01 11:02:08 UTC  CROP  P16 P16_c01.jpg scan_box=1102,2093,1317,2190 size=700x316
2026-12-01 11:02:17 UTC  CROP  P16 P16_c02.jpg scan_box=1404,2098,1618,2186 size=700x288
2026-12-01 11:02:30 UTC  CROP  P17 P17_c01.jpg scan_box=1420,2175,1618,2255 size=700x283
2026-12-01 11:04:32 UTC  READINGS  places=17 letters=29 seen_sha256=5347c45fdc4522a78ff2eca5be7b0ef9d2ebe1fd5deaca1fcb1256111a52ec39
2026-12-01 11:06:35 UTC  APPLY  places=17 changed=8 page_sha256=f63a9fa8f6e290201ba3e1addd20097c1e7ab4144dd8786c0f61689ac03ac7cd answers_sha256=b7163d677dd6383a49c20417a5beb9780523ffd9a69a64a2260bba1bf4baa2e9 unknown_commands=0
2026-12-01 11:06:35 UTC  DONE  all conditions hold
2026-12-01 15:44:13 UTC  DONE  all conditions hold
```
