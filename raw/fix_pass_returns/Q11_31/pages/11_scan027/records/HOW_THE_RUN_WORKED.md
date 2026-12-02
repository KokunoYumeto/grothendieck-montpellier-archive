# How the run worked: Q11_31_11_027

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q11_31_11_027

Page: cote 11, scan 27. Written by tools/done.py from out/progress.log, 2026-12-02 09:14:19 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 10 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 4 |
| SKELETON | 3 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 17 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:48:43 UTC  PLACES  places=20 pictures=4 his=0 placed_by_map=24
2026-12-02 08:49:50 UTC  CROP  P01 P01_c01.jpg scan_box=330,320,893,416 size=700x119
2026-12-02 08:49:50 UTC  CROP  P01 P01_c02.jpg scan_box=183,493,716,713 size=700x289
2026-12-02 08:49:50 UTC  CROP  P01 P01_c03.jpg scan_box=762,458,1292,583 size=700x165
2026-12-02 08:49:51 UTC  CROP  P01 P01_c04.jpg scan_box=801,579,1489,709 size=700x132
2026-12-02 08:49:51 UTC  CROP  P02 P02_c01.jpg scan_box=1125,740,1628,921 size=700x252
2026-12-02 08:49:51 UTC  CROP  P04 P04_c01.jpg scan_box=347,1154,449,1225 size=700x487
2026-12-02 08:49:51 UTC  CROP  P05 P05_c01.jpg scan_box=1118,1149,1379,1228 size=700x212
2026-12-02 08:49:51 UTC  CROP  P06 P06_c01.jpg scan_box=750,1229,872,1304 size=700x430
2026-12-02 08:49:52 UTC  CROP  P07 P07_c01.jpg scan_box=911,1225,1166,1299 size=700x203
2026-12-02 08:49:52 UTC  CROP  P09 P09_c01.jpg scan_box=606,1299,895,1382 size=700x201
2026-12-02 08:49:52 UTC  CROP  P10 P10_c01.jpg scan_box=1201,1249,1367,1333 size=700x354
2026-12-02 08:49:52 UTC  CROP  P11 P11_c01.jpg scan_box=387,1374,631,1460 size=700x247
2026-12-02 08:49:52 UTC  CROP  P12 P12_c01.jpg scan_box=1214,1406,1385,1493 size=700x356
2026-12-02 08:49:52 UTC  CROP  P13 P13_c01.jpg scan_box=1196,1451,1382,1527 size=700x286
2026-12-02 08:49:53 UTC  CROP  P14 P14_c01.jpg scan_box=1436,1426,1523,1502 size=700x611
2026-12-02 08:49:53 UTC  CROP  P15 P15_c01.jpg scan_box=481,1525,659,1601 size=700x299
2026-12-02 08:49:53 UTC  CROP  P16 P16_c01.jpg scan_box=1567,1473,1636,1531 size=700x588
2026-12-02 08:49:53 UTC  CROP  P17 P17_c01.jpg scan_box=1594,1492,1689,1560 size=700x501
2026-12-02 08:49:53 UTC  CROP  P18 P18_c01.jpg scan_box=830,1542,1269,1651 size=700x174
2026-12-02 08:49:54 UTC  CROP  P19 P19_c01.jpg scan_box=969,1695,1252,1778 size=700x205
2026-12-02 08:49:54 UTC  CROP  P21 P21_c01.jpg scan_box=680,1819,1187,1941 size=700x168
2026-12-02 08:49:54 UTC  CROP  P24 P24_c01.jpg scan_box=745,2064,1150,2144 size=700x138
2026-12-02 08:49:54 UTC  CROP  P25 P25_c01.jpg scan_box=210,1513,327,1627 size=700x682 on=G03
2026-12-02 08:50:41 UTC  CROP  P12 P12_c02.jpg scan_box=1066,1396,1249,1473 size=700x295 on=G03
2026-12-02 08:50:42 UTC  CROP  P21 P21_c02.jpg scan_box=692,1844,772,1926 size=683x700
2026-12-02 08:51:41 UTC  READINGS  places=20 letters=39 seen_sha256=9b4c7801a9c4e29b40bf0e53ef24a43c8a79162c7c46eab5c17a37cb6991cef8
2026-12-02 08:54:58 UTC  APPLY  places=20 changed=13 page_sha256=66359d04377232bb5fa18f2c6ad9eae563ec6d749608d13ca019eb59b99d1465 answers_sha256=2ff42a409b0fa9920cfa63e317b71b8ca0bd4f61da22c68fdc5312bca1fc7c16 unknown_commands=0
2026-12-02 08:54:58 UTC  DONE  all conditions hold
2026-12-02 08:55:23 UTC  APPLY  places=20 changed=13 page_sha256=66359d04377232bb5fa18f2c6ad9eae563ec6d749608d13ca019eb59b99d1465 answers_sha256=3e0dbf051d1cd8538bca84fba66a3051a3ea62d366a70b0dcabe947abb3b6051 unknown_commands=0
2026-12-02 08:55:23 UTC  DONE  all conditions hold
2026-12-02 09:14:19 UTC  DONE  all conditions hold
```
