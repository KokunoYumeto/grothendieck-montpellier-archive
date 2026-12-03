# How the run worked: Q157x5a_07_157-5_564

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5a_07_157-5_564

Page: cote 157-5, scan 564. Written by tools/done.py from out/progress.log, 2026-12-03 17:42:38 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| mine | 9 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 4 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| low | 2 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:20:30 UTC  PLACES  places=13 pictures=4 his=0 placed_by_map=23
2026-12-03 17:21:43 UTC  CROP  P01 P01_c01.jpg scan_box=586,127,992,202 size=700x129
2026-12-03 17:21:43 UTC  CROP  P02 P02_c01.jpg scan_box=1097,213,1306,302 size=700x298
2026-12-03 17:21:44 UTC  CROP  P03 P03_c01.jpg scan_box=629,427,811,542 size=700x442
2026-12-03 17:21:44 UTC  CROP  P09 P09_c01.jpg scan_box=413,947,568,1022 size=700x339
2026-12-03 17:21:44 UTC  CROP  P10 P10_c01.jpg scan_box=1040,840,1157,951 size=700x664
2026-12-03 17:21:44 UTC  CROP  P11 P11_c01.jpg scan_box=1144,834,1462,956 size=700x269
2026-12-03 17:21:44 UTC  CROP  P16 P16_c01.jpg scan_box=559,1514,864,1625 size=700x255
2026-12-03 17:21:44 UTC  CROP  P17 P17_c01.jpg scan_box=1237,1444,1343,1588 size=515x700
2026-12-03 17:21:45 UTC  CROP  P19 P19_c01.jpg scan_box=691,1927,1103,2066 size=700x236
2026-12-03 17:21:45 UTC  CROP  P20 P20_c01.jpg scan_box=1339,1906,1656,2040 size=700x296
2026-12-03 17:21:45 UTC  CROP  P21 P21_c01.jpg scan_box=838,2024,1271,2138 size=700x184
2026-12-03 17:21:45 UTC  CROP  P22 P22_c01.jpg scan_box=561,2260,822,2360 size=700x268
2026-12-03 17:21:45 UTC  CROP  P23 P23_c01.jpg scan_box=1340,2234,1675,2348 size=700x238
2026-12-03 17:21:46 UTC  CROP  X01 X01_c01.jpg scan_box=1210,466,1444,574 size=700x323 on=G02
2026-12-03 17:23:08 UTC  CROP  P19 P19_c02.jpg scan_box=701,1964,835,2056 size=700x481
2026-12-03 17:23:08 UTC  CROP  P20 P20_c02.jpg scan_box=1361,1924,1464,2019 size=700x646
2026-12-03 17:24:00 UTC  READINGS  places=13 letters=13 seen_sha256=103c24e32b3dff21297b99a0680630b9aa3637da7ffde04bed39de5e7751b8e0
2026-12-03 17:26:41 UTC  CROP  X02 X02_c01.jpg scan_box=1343,1167,1586,1287 size=700x346 on=G02
2026-12-03 17:26:41 UTC  CROP  X03 X03_c01.jpg scan_box=936,1812,1330,1949 size=700x243 on=G03
2026-12-03 17:26:42 UTC  CROP  X04 X04_c01.jpg scan_box=1223,925,1463,1022 size=700x283 on=G02
2026-12-03 17:30:10 UTC  APPLY  places=13 changed=15 page_sha256=4b6ccda160c8ff01a5dacb9c7ffd5871f550700b1e78495ea1776109b0dab806 answers_sha256=e937b1bbb807e56cab5841554c9dabe19ae602136a6975d5e7903e58af5c9f39 unknown_commands=0
2026-12-03 17:30:10 UTC  DONE  all conditions hold
2026-12-03 17:42:38 UTC  DONE  all conditions hold
```
