# How the run worked: Q21_01_21_006

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q21_01_21_006

Page: cote 21, scan 6. Written by tools/done.py from out/progress.log, 2026-12-02 08:57:15 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 40 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 36 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

40 places listed.

| by choice | places |
|---|---|
| a letter | 33 |
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 10 |
| PAGE | 1 |
| PLAIN | 1 |
| SKELETON | 7 |
| STROKE | 21 |

| confidence | places |
|---|---|
| high | 36 |
| low | 4 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 31 |
| kept, without a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:33:56 UTC  PLACES  places=40 pictures=7 his=0 placed_by_map=44
2026-12-02 08:35:33 UTC  CROP  P01 P01_c01.jpg scan_box=238,220,557,268 size=700x105
2026-12-02 08:35:34 UTC  CROP  P03 P03_c01.jpg scan_box=681,271,747,324 size=700x562
2026-12-02 08:35:34 UTC  CROP  P04 P04_c01.jpg scan_box=447,327,503,386 size=664x700
2026-12-02 08:35:34 UTC  CROP  P09 P09_c01.jpg scan_box=1595,435,1665,487 size=700x520
2026-12-02 08:35:34 UTC  CROP  P10 P10_c01.jpg scan_box=505,468,557,519 size=700x687
2026-12-02 08:35:35 UTC  CROP  P11 P11_c01.jpg scan_box=641,525,848,574 size=700x166
2026-12-02 08:35:35 UTC  CROP  P12 P12_c01.jpg scan_box=407,623,523,681 size=700x350
2026-12-02 08:35:35 UTC  CROP  P13 P13_c01.jpg scan_box=992,631,1049,687 size=700x688
2026-12-02 08:35:35 UTC  CROP  P14 P14_c01.jpg scan_box=1189,638,1264,681 size=700x401
2026-12-02 08:35:36 UTC  CROP  P15 P15_c01.jpg scan_box=968,733,1077,792 size=700x379
2026-12-02 08:35:36 UTC  CROP  P16 P16_c01.jpg scan_box=1216,777,1329,845 size=700x421
2026-12-02 08:35:36 UTC  CROP  P17 P17_c01.jpg scan_box=480,835,591,893 size=700x366
2026-12-02 08:35:37 UTC  CROP  P18 P18_c01.jpg scan_box=597,837,711,893 size=700x344
2026-12-02 08:35:37 UTC  CROP  P19 P19_c01.jpg scan_box=818,839,919,894 size=700x381
2026-12-02 08:35:37 UTC  CROP  P20 P20_c01.jpg scan_box=1440,857,1500,906 size=700x572
2026-12-02 08:35:37 UTC  CROP  P21 P21_c01.jpg scan_box=1074,1096,1260,1160 size=700x241
2026-12-02 08:35:38 UTC  CROP  P22 P22_c01.jpg scan_box=1598,1171,1656,1230 size=688x700
2026-12-02 08:35:38 UTC  CROP  P23 P23_c01.jpg scan_box=434,1205,784,1252 size=700x94
2026-12-02 08:35:38 UTC  CROP  P24 P24_c01.jpg scan_box=1296,1222,1393,1275 size=700x382
2026-12-02 08:35:38 UTC  CROP  P25 P25_c01.jpg scan_box=295,1259,587,1312 size=700x127
2026-12-02 08:35:39 UTC  CROP  P26 P26_c01.jpg scan_box=682,1266,727,1316 size=630x700
2026-12-02 08:35:39 UTC  CROP  P27 P27_c01.jpg scan_box=601,1367,914,1429 size=700x139
2026-12-02 08:35:39 UTC  CROP  P27 P27_c02.jpg scan_box=292,1362,370,1419 size=700x512
2026-12-02 08:35:39 UTC  CROP  P28 P28_c01.jpg scan_box=370,1409,621,1463 size=700x151
2026-12-02 08:35:39 UTC  CROP  P29 P29_c01.jpg scan_box=1018,1432,1253,1480 size=700x143
2026-12-02 08:35:40 UTC  CROP  P34 P34_c01.jpg scan_box=1488,1540,1541,1594 size=687x700
2026-12-02 08:35:40 UTC  CROP  P35 P35_c01.jpg scan_box=1488,1595,1545,1646 size=700x626
2026-12-02 08:35:40 UTC  CROP  P36 P36_c01.jpg scan_box=1543,1588,1593,1648 size=583x700
2026-12-02 08:35:40 UTC  CROP  P37 P37_c01.jpg scan_box=678,1638,800,1692 size=700x310
2026-12-02 08:35:40 UTC  CROP  P38 P38_c01.jpg scan_box=643,1683,851,1746 size=700x212
2026-12-02 08:35:41 UTC  CROP  P39 P39_c01.jpg scan_box=842,1739,1013,1794 size=700x225
2026-12-02 08:35:41 UTC  CROP  P41 P41_c01.jpg scan_box=1104,1799,1324,1866 size=700x213
2026-12-02 08:35:41 UTC  CROP  P42 P42_c01.jpg scan_box=207,1841,265,1895 size=700x652
2026-12-02 08:35:41 UTC  CROP  P43 P43_c01.jpg scan_box=957,1854,1060,1904 size=700x340
2026-12-02 08:35:41 UTC  CROP  P44 P44_c01.jpg scan_box=596,2010,792,2078 size=700x243
2026-12-02 08:35:42 UTC  CROP  P44 P44_c02.jpg scan_box=886,2010,1053,2072 size=700x260
2026-12-02 08:37:04 UTC  READINGS  places=40 letters=80 seen_sha256=eceadb181b63706b2d8b062b6bff58801f8c02b6c0ee37d727f5c96148a6b9ec
2026-12-02 08:38:27 UTC  CROP  X01 X01_c01.jpg scan_box=1318,985,1609,1064 size=700x190 on=page.jpg
2026-12-02 08:38:27 UTC  CROP  X02 X02_c01.jpg scan_box=1453,689,1628,735 size=700x184 on=G03
2026-12-02 08:40:00 UTC  APPLY  places=40 changed=3 page_sha256=86e2c057a0376ef9d8f58ff0929b782b0156224d9dcf290e0490263236723d92 answers_sha256=3e90778ca7050d8b8df1bcfba60ad79845794ce3850895315f4b042064e472ff unknown_commands=0
2026-12-02 08:40:01 UTC  DONE  all conditions hold
2026-12-02 08:57:15 UTC  DONE  all conditions hold
```
