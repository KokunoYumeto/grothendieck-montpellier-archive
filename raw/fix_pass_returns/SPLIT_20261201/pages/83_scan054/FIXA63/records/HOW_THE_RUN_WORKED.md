# How the run worked: FIXA63_83_054

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA63_83_054

Page: cote 83, scan 54. Written by tools/done.py from out/progress.log, 2026-12-01 15:42:44 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 33 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 42 |
| steps 3 and 4, cut with crop.py | 10 |
| crops refused (the page's crops used up) | 0 |

## Places

33 places listed.

| by choice | places |
|---|---|
| a letter | 23 |
| mine | 4 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 8 |
| SENSE | 3 |
| SKELETON | 1 |
| STROKE | 17 |

| confidence | places |
|---|---|
| high | 23 |
| medium | 10 |

Flags (out/flags.tsv): 3.

## The log

```
2026-12-01 10:58:42 UTC  PLACES  places=39 pictures=9 his=0 placed_by_map=0
2026-12-01 11:00:01 UTC  CROP  P01 P01_c01.jpg scan_box=453,55,562,137 size=700x527
2026-12-01 11:00:02 UTC  CROP  P02 P02_c01.jpg scan_box=637,168,893,248 size=700x219
2026-12-01 11:00:04 UTC  CROP  P02 P02_c02.jpg scan_box=641,245,912,318 size=700x189
2026-12-01 11:00:07 UTC  CROP  P03 P03_c01.jpg scan_box=1445,343,1590,404 size=700x294
2026-12-01 11:00:10 UTC  CROP  P04 P04_c01.jpg scan_box=537,423,616,482 size=700x523
2026-12-01 11:00:13 UTC  CROP  P05 P05_c01.jpg scan_box=1146,416,1353,477 size=700x206
2026-12-01 11:00:16 UTC  CROP  P07 P07_c01.jpg scan_box=872,473,969,537 size=700x462
2026-12-01 11:00:20 UTC  CROP  P09 P09_c01.jpg scan_box=846,562,938,619 size=700x434
2026-12-01 11:00:24 UTC  CROP  P10 P10_c01.jpg scan_box=1080,573,1188,618 size=700x292
2026-12-01 11:00:30 UTC  CROP  P11 P11_c01.jpg scan_box=224,641,441,754 size=700x365 on=page.jpg
2026-12-01 11:00:35 UTC  CROP  P12 P12_c01.jpg scan_box=604,605,1017,822 size=700x368 on=page.jpg
2026-12-01 11:00:41 UTC  CROP  P13 P13_c01.jpg scan_box=604,850,946,946 size=700x196 on=G03
2026-12-01 11:00:45 UTC  CROP  P13 P13_c02.jpg scan_box=989,860,1316,925 size=700x139 on=G03
2026-12-01 11:02:55 UTC  CROP  P14 P14_c01.jpg scan_box=1128,1143,1235,1217 size=700x484
2026-12-01 11:02:55 UTC  CROP  P15 P15_c01.jpg scan_box=1287,1122,1411,1220 size=700x553
2026-12-01 11:02:55 UTC  CROP  P16 P16_c01.jpg scan_box=1501,1167,1640,1215 size=700x242
2026-12-01 11:02:55 UTC  CROP  P17 P17_c01.jpg scan_box=992,1208,1621,1262 size=700x60
2026-12-01 11:02:56 UTC  CROP  P20 P20_c01.jpg scan_box=396,1343,483,1407 size=700x515
2026-12-01 11:02:56 UTC  CROP  P21 P21_c01.jpg scan_box=602,1340,718,1406 size=700x398
2026-12-01 11:02:57 UTC  CROP  P24 P24_c01.jpg scan_box=544,1463,1001,1604 size=700x216 on=page.jpg
2026-12-01 11:02:57 UTC  CROP  P25 P25_c01.jpg scan_box=604,1604,1209,1817 size=700x246 on=page.jpg
2026-12-01 11:02:57 UTC  CROP  P02 P02_c03.jpg scan_box=1185,136,1418,261 size=700x376 on=page.jpg
2026-12-01 11:02:57 UTC  CROP  P26 P26_c01.jpg scan_box=1245,1799,1399,1889 size=700x409
2026-12-01 11:02:57 UTC  CROP  P27 P27_c01.jpg scan_box=725,1899,981,1975 size=700x208
2026-12-01 11:02:58 UTC  CROP  P28 P28_c01.jpg scan_box=1069,1887,1387,1976 size=700x196
2026-12-01 11:02:58 UTC  CROP  P29 P29_c01.jpg scan_box=1427,1913,1603,1984 size=700x282
2026-12-01 11:02:58 UTC  CROP  P30 P30_c01.jpg scan_box=771,1991,909,2049 size=700x294
2026-12-01 11:02:58 UTC  CROP  P34 P34_c01.jpg scan_box=1206,2122,1474,2194 size=700x188
2026-12-01 11:02:59 UTC  CROP  P35 P35_c01.jpg scan_box=1213,2197,1375,2254 size=700x246
2026-12-01 11:02:59 UTC  CROP  P36 P36_c01.jpg scan_box=692,2304,951,2345 size=700x111
2026-12-01 11:02:59 UTC  CROP  P37 P37_c01.jpg scan_box=1487,2307,1667,2345 size=700x148
2026-12-01 11:02:59 UTC  CROP  P38 P38_c01.jpg scan_box=84,1644,605,1861 size=700x292 on=page.jpg
2026-12-01 11:05:02 UTC  CROP  P11 P11_c02.jpg scan_box=352,657,449,742 size=700x613 on=page.jpg
2026-12-01 11:05:02 UTC  CROP  P12 P12_c02.jpg scan_box=736,597,1001,674 size=700x203 on=page.jpg
2026-12-01 11:05:03 UTC  CROP  P13 P13_c03.jpg scan_box=1249,846,1686,1167 size=700x514 on=page.jpg
2026-12-01 11:05:03 UTC  CROP  P31 P31_c01.jpg scan_box=934,1994,1106,2062 size=700x277
2026-12-01 11:05:03 UTC  CROP  P32 P32_c01.jpg scan_box=1479,2074,1563,2126 size=700x433
2026-12-01 11:05:04 UTC  CROP  P33 P33_c01.jpg scan_box=582,2137,661,2196 size=700x523
2026-12-01 11:05:04 UTC  CROP  P38 P38_c02.jpg scan_box=348,1696,425,1756 size=700x545 on=page.jpg
2026-12-01 11:05:04 UTC  CROP  P39 P39_c01.jpg scan_box=356,1740,521,1801 size=700x259 on=page.jpg
2026-12-01 11:06:22 UTC  CROP  P12 P12_c03.jpg scan_box=986,611,1222,671 size=700x178 on=G02
2026-12-01 11:06:22 UTC  CROP  P24 P24_c02.jpg scan_box=551,1505,636,1573 size=700x560 on=G06
2026-12-01 11:07:08 UTC  READINGS  places=39 letters=71 seen_sha256=4f949386f38da49f893febba6e27e8c42b8402a59dcc6e9056d0a49247a562a1
2026-12-01 11:07:50 UTC  CROP  P16 P16_c02.jpg scan_box=245,1236,304,1281 size=700x534
2026-12-01 11:07:50 UTC  CROP  P19 P19_c01.jpg scan_box=784,1283,1298,1345 size=700x84
2026-12-01 11:07:50 UTC  CROP  P33 P33_c02.jpg scan_box=582,2134,822,2193 size=700x172
2026-12-01 11:07:50 UTC  CROP  P38 P38_c03.jpg scan_box=1249,1002,1686,1167 size=700x264 on=page.jpg
2026-12-01 11:07:50 UTC  CROP  P39 P39_c02.jpg scan_box=180,1616,605,1853 size=700x390 on=page.jpg
2026-12-01 11:07:50 UTC  CROP  P02 P02_c04.jpg scan_box=675,166,717,210 size=668x700
2026-12-01 11:07:50 UTC  CROP  P26 P26_c02.jpg scan_box=1260,1845,1365,1889 size=700x293
2026-12-01 11:09:44 UTC  APPLY  places=39 changed=12 page_sha256=71f39a1dc8e737d7dc5c02673584fd5f47a3859fe2d39c9776c3a69e2fc13cea answers_sha256=255f7bfb2cef2c2cafc09d23178675b1e4d09ec7c1e2e4dbf8a300070f77bf05 unknown_commands=0
2026-12-01 15:07:34 UTC  PLACES  places=33 pictures=9 his=0 placed_by_map=0
2026-12-01 15:08:07 UTC  READINGS  places=33 letters=59 seen_sha256=3f68f78cab6ef6979c1480b19d623ff0c78a404fcad688bce1a02f468a9b188f
2026-12-01 15:08:32 UTC  CROP  P05 P05_c02.jpg scan_box=990,420,1140,480 size=700x280 on=G02
2026-12-01 15:08:32 UTC  CROP  P08 P08_c01.jpg scan_box=259,574,685,649 size=700x123 on=G02
2026-12-01 15:08:32 UTC  CROP  P25 P25_c02.jpg scan_box=1093,1624,1430,1728 size=700x216 on=page.jpg
2026-12-01 15:09:34 UTC  APPLY  places=33 changed=9 page_sha256=50d30aa24d4f783be0feabed9e06aef3ca0a4592773dfb824cfcd168b561f388 answers_sha256=e745db7946971e4f7a227f0f8a4fcb00b8d2abad47dbf8b4d17304cd2cd60feb unknown_commands=0
2026-12-01 15:09:36 UTC  DONE  all conditions hold
2026-12-01 15:10:15 UTC  APPLY  places=33 changed=11 page_sha256=c180f2f663e36e8264a1617d5684130485e898ebae698206d314f68f123c52c7 answers_sha256=a0546a38c855c665e621b819e376e4de07c4fa564c195b762dd8856d58954063 unknown_commands=0
2026-12-01 15:10:16 UTC  DONE  all conditions hold
2026-12-01 15:42:44 UTC  DONE  all conditions hold
```
