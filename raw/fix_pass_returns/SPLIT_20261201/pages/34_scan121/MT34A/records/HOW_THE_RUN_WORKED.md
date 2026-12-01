# How the run worked: MT34A_34_121

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run MT34A_34_121

Page: cote 34, scan 121. Written by tools/done.py from out/progress.log, 2026-12-01 14:48:09 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 41 |
| steps 3 and 4, cut with crop.py | 13 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 7 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 9 |
| low | 1 |
| medium | 8 |

Flags (out/flags.tsv): 2.

## The log

```
2026-12-01 14:39:08 UTC  PLACES  places=18 pictures=5 his=0 placed_by_map=18
2026-12-01 14:39:31 UTC  CROP  P01 P01_c01.jpg scan_box=1212,65,1620,139 size=700x127
2026-12-01 14:39:32 UTC  CROP  P01 P01_c02.jpg scan_box=269,134,653,199 size=700x118
2026-12-01 14:39:32 UTC  CROP  P01 P01_c03.jpg scan_box=672,122,1221,201 size=700x101
2026-12-01 14:39:33 UTC  CROP  P02 P02_c01.jpg scan_box=647,239,943,309 size=700x166
2026-12-01 14:39:33 UTC  CROP  P03 P03_c01.jpg scan_box=555,471,814,572 size=700x273
2026-12-01 14:39:34 UTC  CROP  P03 P03_c02.jpg scan_box=919,464,1296,548 size=700x156
2026-12-01 14:39:34 UTC  CROP  P03 P03_c03.jpg scan_box=1288,457,1527,539 size=700x240
2026-12-01 14:39:35 UTC  CROP  P04 P04_c01.jpg scan_box=487,555,794,632 size=700x176
2026-12-01 14:39:36 UTC  CROP  P04 P04_c02.jpg scan_box=788,549,1226,627 size=700x125
2026-12-01 14:39:36 UTC  CROP  P04 P04_c03.jpg scan_box=1258,538,1575,608 size=700x155
2026-12-01 14:39:37 UTC  CROP  P05 P05_c01.jpg scan_box=1557,536,1664,600 size=700x419
2026-12-01 14:39:37 UTC  CROP  P06 P06_c01.jpg scan_box=655,669,787,722 size=700x281
2026-12-01 14:39:38 UTC  CROP  P07 P07_c01.jpg scan_box=1078,606,1369,662 size=700x135
2026-12-01 14:39:38 UTC  CROP  P07 P07_c02.jpg scan_box=1355,588,1598,650 size=700x179
2026-12-01 14:39:39 UTC  CROP  P08 P08_c01.jpg scan_box=1112,635,1391,688 size=700x133
2026-12-01 14:39:40 UTC  CROP  P08 P08_c02.jpg scan_box=1370,624,1604,690 size=700x197
2026-12-01 14:39:40 UTC  CROP  P09 P09_c01.jpg scan_box=623,695,884,769 size=700x198
2026-12-01 14:39:41 UTC  CROP  P09 P09_c02.jpg scan_box=898,692,1350,757 size=700x101
2026-12-01 14:40:01 UTC  CROP  P09 P09_c03.jpg scan_box=276,741,771,805 size=700x91
2026-12-01 14:40:02 UTC  CROP  P09 P09_c04.jpg scan_box=791,735,1265,794 size=700x87
2026-12-01 14:40:03 UTC  CROP  P10 P10_c01.jpg scan_box=271,848,456,925 size=700x291
2026-12-01 14:40:03 UTC  CROP  P10 P10_c02.jpg scan_box=552,782,823,866 size=700x217
2026-12-01 14:40:04 UTC  CROP  P10 P10_c03.jpg scan_box=859,769,1152,862 size=700x222
2026-12-01 14:40:04 UTC  CROP  P10 P10_c04.jpg scan_box=1140,781,1304,857 size=700x324
2026-12-01 14:40:05 UTC  CROP  P10 P10_c05.jpg scan_box=580,872,823,947 size=700x216
2026-12-01 14:40:05 UTC  CROP  P10 P10_c06.jpg scan_box=1156,848,1256,932 size=700x588
2026-12-01 14:40:06 UTC  CROP  P10 P10_c07.jpg scan_box=1431,842,1683,926 size=700x233
2026-12-01 14:40:07 UTC  CROP  P15 P15_c01.jpg scan_box=525,1237,766,1338 size=700x293
2026-12-01 14:40:07 UTC  CROP  P15 P15_c02.jpg scan_box=779,1217,1013,1307 size=700x269
2026-12-01 14:40:08 UTC  CROP  P16 P16_c01.jpg scan_box=657,1380,829,1474 size=700x383
2026-12-01 14:40:08 UTC  CROP  P16 P16_c02.jpg scan_box=848,1369,1370,1457 size=700x118
2026-12-01 14:40:09 UTC  CROP  P17 P17_c01.jpg scan_box=401,1520,685,1580 size=700x148
2026-12-01 14:40:09 UTC  CROP  P18 P18_c01.jpg scan_box=572,1565,922,1658 size=700x186
2026-12-01 14:40:10 UTC  CROP  P18 P18_c02.jpg scan_box=748,1607,1163,1673 size=700x111
2026-12-01 14:40:11 UTC  CROP  P19 P19_c01.jpg scan_box=1205,1636,1359,1728 size=700x418
2026-12-01 14:40:11 UTC  CROP  P21 P21_c01.jpg scan_box=974,1721,1265,1818 size=700x233
2026-12-01 14:40:12 UTC  CROP  P25 P25_c01.jpg scan_box=683,1948,926,2044 size=700x277
2026-12-01 14:40:12 UTC  CROP  P25 P25_c02.jpg scan_box=948,1937,1126,2003 size=700x260
2026-12-01 14:40:13 UTC  CROP  P26 P26_c01.jpg scan_box=700,2081,944,2159 size=700x224
2026-12-01 14:40:14 UTC  CROP  P26 P26_c02.jpg scan_box=920,2072,1216,2159 size=700x206
2026-12-01 14:40:14 UTC  CROP  P26 P26_c03.jpg scan_box=1194,2064,1425,2159 size=700x288
2026-12-01 14:41:07 UTC  READINGS  places=18 letters=36 seen_sha256=ebbd01c9c4f97785271a637ba033ff0e1e44a7ef39d2f88ebcac7685bebc5bb8
2026-12-01 14:41:33 UTC  CROP  P01 P01_c04.jpg scan_box=1140,141,1266,202 size=700x339
2026-12-01 14:41:34 UTC  CROP  P03 P03_c04.jpg scan_box=1056,458,1250,545 size=700x314
2026-12-01 14:41:35 UTC  CROP  P03 P03_c05.jpg scan_box=1272,459,1384,543 size=700x525
2026-12-01 14:41:35 UTC  CROP  P07 P07_c03.jpg scan_box=1387,582,1590,647 size=700x224
2026-12-01 14:41:36 UTC  CROP  P08 P08_c03.jpg scan_box=1360,627,1464,683 size=700x377
2026-12-01 14:41:36 UTC  CROP  P09 P09_c05.jpg scan_box=274,709,408,770 size=700x319
2026-12-01 14:41:37 UTC  CROP  P10 P10_c08.jpg scan_box=1175,777,1289,857 size=700x491
2026-12-01 14:41:38 UTC  CROP  P16 P16_c03.jpg scan_box=342,1429,455,1494 size=700x403
2026-12-01 14:41:39 UTC  CROP  P18 P18_c03.jpg scan_box=716,1553,925,1614 size=700x204
2026-12-01 14:41:39 UTC  CROP  P21 P21_c02.jpg scan_box=974,1719,1062,1782 size=700x501
2026-12-01 14:41:40 UTC  CROP  P25 P25_c03.jpg scan_box=953,1935,1025,2007 size=700x700
2026-12-01 14:41:40 UTC  CROP  P26 P26_c04.jpg scan_box=799,2083,924,2159 size=700x426
2026-12-01 14:41:41 UTC  CROP  P26 P26_c05.jpg scan_box=1188,2093,1264,2159 size=700x608
2026-12-01 14:44:02 UTC  APPLY  places=18 changed=13 page_sha256=3fe23c1adc82c27058ed3c368aad01d641468d20e88fe3835d047a13925cb3b3 answers_sha256=77794008c8cf3aca65ef596313c7563c3a0277eb23aa7ab904f7ed7f274cf1ad unknown_commands=0
2026-12-01 14:44:03 UTC  DONE  all conditions hold
2026-12-01 14:47:54 UTC  READINGS  places=18 letters=36 seen_sha256=ae24e03a2552f97b4012334eddf0a8ea691359668846e3e5d9615649d60f5afd
2026-12-01 14:47:54 UTC  APPLY  places=18 changed=13 page_sha256=3fe23c1adc82c27058ed3c368aad01d641468d20e88fe3835d047a13925cb3b3 answers_sha256=64ab83fa2c3fe845e8c74699ea6082e22dfab69681bd8437fcaf9dac7ded7c57 unknown_commands=0
2026-12-01 14:47:54 UTC  DONE  all conditions hold
2026-12-01 14:48:09 UTC  DONE  all conditions hold
```
