# How the run worked: N34_10_34_132

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run N34_10_34_132

Page: cote 34, scan 132. Written by tools/done.py from out/progress.log, 2026-12-01 18:06:01 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 3 |
| SKELETON | 2 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 14 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## The log

```
2026-12-01 17:58:44 UTC  PLACES  places=17 pictures=4 his=0 placed_by_map=18
2026-12-01 17:59:54 UTC  CROP  P03 P03_c01.jpg scan_box=576,785,839,893 size=700x287
2026-12-01 17:59:54 UTC  CROP  P03 P03_c02.jpg scan_box=853,769,1073,887 size=700x375
2026-12-01 17:59:54 UTC  CROP  P03 P03_c03.jpg scan_box=1068,762,1347,883 size=700x304
2026-12-01 17:59:55 UTC  CROP  P06 P06_c01.jpg scan_box=533,1286,855,1421 size=700x293
2026-12-01 17:59:55 UTC  CROP  P06 P06_c02.jpg scan_box=895,1268,1320,1393 size=700x206
2026-12-01 17:59:55 UTC  CROP  P09 P09_c01.jpg scan_box=1333,1384,1671,1498 size=700x236
2026-12-01 17:59:55 UTC  CROP  P10 P10_c01.jpg scan_box=456,1566,544,1653 size=700x692
2026-12-01 17:59:56 UTC  CROP  P11 P11_c01.jpg scan_box=641,1531,726,1633 size=583x700
2026-12-01 17:59:56 UTC  CROP  P13 P13_c01.jpg scan_box=291,1669,484,1782 size=700x410
2026-12-01 17:59:56 UTC  CROP  P14 P14_c01.jpg scan_box=915,1586,1256,1691 size=700x216
2026-12-01 17:59:56 UTC  CROP  P15 P15_c01.jpg scan_box=1331,1551,1636,1657 size=700x243
2026-12-01 17:59:57 UTC  CROP  P16 P16_c01.jpg scan_box=441,1766,512,1863 size=512x700 on=G02
2026-12-01 17:59:57 UTC  CROP  P17 P17_c01.jpg scan_box=1093,1737,1200,1827 size=700x589 on=G02
2026-12-01 17:59:57 UTC  CROP  P18 P18_c01.jpg scan_box=1271,1734,1519,1827 size=700x262 on=G02
2026-12-01 17:59:57 UTC  CROP  P22 P22_c01.jpg scan_box=1568,2166,1679,2232 size=700x416
2026-12-01 17:59:58 UTC  CROP  P23 P23_c01.jpg scan_box=435,2196,652,2305 size=700x352
2026-12-01 17:59:58 UTC  CROP  P30 P30_c01.jpg scan_box=621,2650,937,2759 size=700x241
2026-12-01 17:59:58 UTC  CROP  P30 P30_c02.jpg scan_box=1000,2648,1429,2751 size=700x168
2026-12-01 17:59:58 UTC  CROP  P30 P30_c03.jpg scan_box=254,2673,391,2754 size=700x414
2026-12-01 18:00:59 UTC  CROP  P07 P07_c01.jpg scan_box=424,1416,1147,1558 size=700x137
2026-12-01 18:00:59 UTC  CROP  P30 P30_c04.jpg scan_box=1096,2657,1183,2735 size=700x628
2026-12-01 18:01:36 UTC  READINGS  places=17 letters=34 seen_sha256=a503c5af2d94f6f982933c34945ada775ba97c50d2401b4999c43bad0ce4f6f5
2026-12-01 18:02:05 UTC  CROP  P07 P07_c02.jpg scan_box=433,1436,714,1547 size=700x277
2026-12-01 18:04:13 UTC  APPLY  places=17 changed=5 page_sha256=e8fb5aa006c86adde32d5495f0c07d2c8e9f962b037307e3301b5898a41644d3 answers_sha256=14eef6c80f972b3581c4fffdc59081339eadaefec0fb5fb327367d194dca088e unknown_commands=0
2026-12-01 18:04:13 UTC  DONE  all conditions hold
2026-12-01 18:06:01 UTC  DONE  all conditions hold
```
