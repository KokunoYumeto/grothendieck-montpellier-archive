# How the run worked: Q161x1_03_161-1_020

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x1_03_161-1_020

Page: cote 161-1, scan 20. Written by tools/done.py from out/progress.log, 2026-12-02 08:49:25 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 28 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 32 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

28 places listed.

| by choice | places |
|---|---|
| a letter | 18 |
| mine | 4 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| PLAIN | 1 |
| SENSE | 4 |
| SKELETON | 5 |
| STROKE | 13 |

| confidence | places |
|---|---|
| high | 19 |
| low | 2 |
| medium | 7 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 17 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:30:50 UTC  PLACES  places=28 pictures=6 his=0 placed_by_map=39
2026-12-02 08:32:36 UTC  CROP  P01 P01_c01.jpg scan_box=848,198,966,257 size=700x350
2026-12-02 08:32:36 UTC  CROP  P02 P02_c01.jpg scan_box=195,276,290,351 size=700x553
2026-12-02 08:32:36 UTC  CROP  P02 P02_c02.jpg scan_box=389,269,777,331 size=700x112
2026-12-02 08:32:37 UTC  CROP  P03 P03_c01.jpg scan_box=1264,277,1452,331 size=700x201
2026-12-02 08:32:37 UTC  CROP  P07 P07_c01.jpg scan_box=610,590,703,638 size=700x361
2026-12-02 08:32:37 UTC  CROP  P08 P08_c01.jpg scan_box=1158,572,1369,642 size=700x232
2026-12-02 08:32:37 UTC  CROP  P11 P11_c01.jpg scan_box=1183,658,1274,720 size=700x477
2026-12-02 08:32:37 UTC  CROP  P12 P12_c01.jpg scan_box=499,702,1188,780 size=700x79
2026-12-02 08:32:37 UTC  CROP  P13 P13_c01.jpg scan_box=267,810,347,882 size=700x630 on=G03
2026-12-02 08:32:38 UTC  CROP  P14 P14_c01.jpg scan_box=563,777,1029,839 size=700x93
2026-12-02 08:32:38 UTC  CROP  P15 P15_c01.jpg scan_box=700,800,935,862 size=700x185
2026-12-02 08:32:38 UTC  CROP  P16 P16_c01.jpg scan_box=938,806,1073,858 size=700x270
2026-12-02 08:32:38 UTC  CROP  P17 P17_c01.jpg scan_box=1284,789,1542,859 size=700x190
2026-12-02 08:32:38 UTC  CROP  P18 P18_c01.jpg scan_box=251,872,447,952 size=700x286
2026-12-02 08:32:38 UTC  CROP  P19 P19_c01.jpg scan_box=446,863,622,953 size=700x358
2026-12-02 08:32:38 UTC  CROP  P20 P20_c01.jpg scan_box=646,859,744,931 size=700x514
2026-12-02 08:32:39 UTC  CROP  P21 P21_c01.jpg scan_box=735,855,974,916 size=700x179
2026-12-02 08:32:39 UTC  CROP  P22 P22_c01.jpg scan_box=514,963,616,1022 size=700x405
2026-12-02 08:34:05 UTC  CROP  P14 P14_c02.jpg scan_box=871,772,1022,811 size=700x181
2026-12-02 08:34:05 UTC  CROP  P23 P23_c01.jpg scan_box=284,1029,600,1131 size=700x226
2026-12-02 08:34:05 UTC  CROP  P23 P23_c02.jpg scan_box=765,1030,1076,1137 size=700x241
2026-12-02 08:34:06 UTC  CROP  P23 P23_c03.jpg scan_box=1150,1002,1681,1142 size=700x185
2026-12-02 08:34:06 UTC  CROP  P24 P24_c01.jpg scan_box=333,1126,606,1201 size=700x192
2026-12-02 08:34:06 UTC  CROP  P26 P26_c01.jpg scan_box=568,1268,924,1345 size=700x151
2026-12-02 08:34:06 UTC  CROP  P28 P28_c01.jpg scan_box=280,1350,355,1410 size=700x560
2026-12-02 08:34:06 UTC  CROP  P31 P31_c01.jpg scan_box=1028,1492,1167,1569 size=700x388
2026-12-02 08:34:06 UTC  CROP  P32 P32_c01.jpg scan_box=1096,1495,1341,1571 size=700x217
2026-12-02 08:34:06 UTC  CROP  P33 P33_c01.jpg scan_box=1402,1493,1531,1549 size=700x304
2026-12-02 08:34:07 UTC  CROP  P35 P35_c01.jpg scan_box=1009,1564,1253,1629 size=700x186
2026-12-02 08:34:07 UTC  CROP  P36 P36_c01.jpg scan_box=1507,1647,1618,1712 size=700x410
2026-12-02 08:34:07 UTC  CROP  P38 P38_c01.jpg scan_box=1355,1731,1481,1802 size=700x394 on=G06
2026-12-02 08:34:07 UTC  CROP  X01 X01_c01.jpg scan_box=408,1415,647,1500 size=700x249 on=G05
2026-12-02 08:35:36 UTC  READINGS  places=28 letters=55 seen_sha256=0191b849fbbd4de3b06d8861661789498178ea495a6c77ff47e6d63d5fb9a469
2026-12-02 08:42:08 UTC  CROP  P39 P39_c01.jpg scan_box=1499,1736,1650,1825 size=700x413 on=G06
2026-12-02 08:44:55 UTC  APPLY  places=28 changed=11 page_sha256=edf646e5cae8fd34cf9ff800031119a7deed8f465a375df20f1b830a814fd6f2 answers_sha256=67d079fc0ac35c9a16792b84a13d9d331700f4ca1ba08815c30308e7e6e8cf3c unknown_commands=0
2026-12-02 08:44:55 UTC  DONE  all conditions hold
2026-12-02 08:47:27 UTC  APPLY  places=28 changed=11 page_sha256=edf646e5cae8fd34cf9ff800031119a7deed8f465a375df20f1b830a814fd6f2 answers_sha256=8e75fdfcf6ac3a3092c6646d38bd1c091b5456fe949a55ebc3bac1ba3b5c7b15 unknown_commands=0
2026-12-02 08:47:28 UTC  DONE  all conditions hold
2026-12-02 08:49:25 UTC  DONE  all conditions hold
```
