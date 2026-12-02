# How the run worked: Q93_06_93_171

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_06_93_171

Page: cote 93, scan 171. Written by tools/done.py from out/progress.log, 2026-12-02 12:20:50 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 29 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 16 |
| mine | 2 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 4 |
| SKELETON | 8 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 16 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 6.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 19 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:50:25 UTC  PLACES  places=22 pictures=3 his=0 placed_by_map=26
2026-12-02 11:57:25 UTC  CROP  P01 P01_c01.jpg scan_box=694,217,815,283 size=700x382
2026-12-02 11:57:26 UTC  CROP  P02 P02_c01.jpg scan_box=1233,236,1462,300 size=700x196
2026-12-02 11:57:26 UTC  CROP  P02 P02_c02.jpg scan_box=1505,236,1680,303 size=700x268
2026-12-02 11:57:26 UTC  CROP  P03 P03_c01.jpg scan_box=255,279,537,338 size=700x146
2026-12-02 11:57:26 UTC  CROP  P07 P07_c01.jpg scan_box=611,411,701,461 size=700x389
2026-12-02 11:57:26 UTC  CROP  P08 P08_c01.jpg scan_box=1020,385,1202,499 size=700x438
2026-12-02 11:57:27 UTC  CROP  P09 P09_c01.jpg scan_box=32,416,252,689 size=564x700
2026-12-02 11:57:27 UTC  CROP  P10 P10_c01.jpg scan_box=558,484,1063,571 size=700x121
2026-12-02 11:57:27 UTC  CROP  P10 P10_c02.jpg scan_box=1173,459,1679,555 size=700x133
2026-12-02 11:57:27 UTC  CROP  P11 P11_c01.jpg scan_box=866,578,989,640 size=700x353
2026-12-02 11:57:27 UTC  CROP  P12 P12_c01.jpg scan_box=1142,559,1369,628 size=700x213
2026-12-02 11:57:28 UTC  CROP  P13 P13_c01.jpg scan_box=588,645,775,726 size=700x303
2026-12-02 11:57:28 UTC  CROP  P13 P13_c02.jpg scan_box=839,631,1140,715 size=700x195
2026-12-02 11:57:28 UTC  CROP  P14 P14_c01.jpg scan_box=1043,792,1227,861 size=700x262
2026-12-02 11:57:28 UTC  CROP  P15 P15_c01.jpg scan_box=747,877,1038,974 size=700x233
2026-12-02 11:57:28 UTC  CROP  P15 P15_c02.jpg scan_box=1177,862,1467,947 size=700x205
2026-12-02 11:57:29 UTC  CROP  P15 P15_c03.jpg scan_box=1342,930,1534,1007 size=700x281
2026-12-02 11:57:29 UTC  CROP  P16 P16_c01.jpg scan_box=1384,1018,1634,1100 size=700x230
2026-12-02 11:57:29 UTC  CROP  P17 P17_c01.jpg scan_box=439,1183,744,1248 size=700x149
2026-12-02 11:57:29 UTC  CROP  P18 P18_c01.jpg scan_box=732,1194,1242,1291 size=700x133
2026-12-02 11:57:30 UTC  CROP  P18 P18_c02.jpg scan_box=1290,1180,1630,1291 size=700x229
2026-12-02 11:57:30 UTC  CROP  P19 P19_c01.jpg scan_box=611,1452,951,1531 size=700x163
2026-12-02 11:57:30 UTC  CROP  P19 P19_c02.jpg scan_box=1108,1399,1584,1514 size=700x169
2026-12-02 11:57:30 UTC  CROP  P20 P20_c01.jpg scan_box=344,1559,480,1621 size=700x319
2026-12-02 11:57:30 UTC  CROP  P21 P21_c01.jpg scan_box=821,1534,907,1601 size=700x545
2026-12-02 11:57:31 UTC  CROP  P23 P23_c01.jpg scan_box=476,1702,751,1803 size=700x257
2026-12-02 11:57:31 UTC  CROP  P24 P24_c01.jpg scan_box=1005,1699,1312,1783 size=700x192
2026-12-02 11:57:31 UTC  CROP  P25 P25_c01.jpg scan_box=1360,1686,1484,1766 size=700x452
2026-12-02 11:57:31 UTC  CROP  P26 P26_c01.jpg scan_box=273,1823,439,1892 size=700x291
2026-12-02 11:59:58 UTC  READINGS  places=22 letters=43 seen_sha256=684839d07513700e7c27fb9be6167fa33a34b70dc949cb557bd0844398e4ae71
2026-12-02 12:01:05 UTC  CROP  P10 P10_c03.jpg scan_box=1390,421,1623,497 size=700x228
2026-12-02 12:03:53 UTC  CROP  P22 P22_c01.jpg scan_box=631,1613,735,1705 size=700x619 on=G03
2026-12-02 12:06:00 UTC  APPLY  places=22 changed=3 page_sha256=b6f33d7059b1906ec53d8b115fb80813ef74579eba4b2001cbfc016aaa4f6cd2 answers_sha256=6f535ff1373919de802fac7da8a945be8efbde757c30b7ef135521ed2f488273 unknown_commands=0
2026-12-02 12:06:00 UTC  DONE  all conditions hold
2026-12-02 12:19:41 UTC  DONE  all conditions hold
2026-12-02 12:20:50 UTC  DONE  all conditions hold
```
