# How the run worked: Q54_01_54_006

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q54_01_54_006

Page: cote 54, scan 6. Written by tools/done.py from out/progress.log, 2026-12-02 09:15:56 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 38 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 41 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

38 places listed.

| by choice | places |
|---|---|
| a letter | 31 |
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 4 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 23 |

| confidence | places |
|---|---|
| high | 33 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 11.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 30 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:01:51 UTC  PLACES  places=38 pictures=6 his=0 placed_by_map=45
2026-12-02 09:02:57 UTC  CROP  P01 P01_c01.jpg scan_box=235,94,642,211 size=700x201
2026-12-02 09:02:57 UTC  CROP  P02 P02_c01.jpg scan_box=784,147,936,211 size=700x295
2026-12-02 09:02:57 UTC  CROP  P03 P03_c01.jpg scan_box=368,205,512,276 size=700x345
2026-12-02 09:02:58 UTC  CROP  P04 P04_c01.jpg scan_box=802,368,900,421 size=700x379
2026-12-02 09:02:58 UTC  CROP  P06 P06_c01.jpg scan_box=394,434,515,496 size=700x359
2026-12-02 09:02:58 UTC  CROP  P09 P09_c01.jpg scan_box=822,507,966,558 size=700x248
2026-12-02 09:02:58 UTC  CROP  P10 P10_c01.jpg scan_box=1235,505,1317,560 size=700x470
2026-12-02 09:02:58 UTC  CROP  P11 P11_c01.jpg scan_box=1371,502,1645,557 size=700x141
2026-12-02 09:02:58 UTC  CROP  P12 P12_c01.jpg scan_box=1353,544,1691,608 size=700x133
2026-12-02 09:02:59 UTC  CROP  P15 P15_c01.jpg scan_box=511,703,1180,777 size=700x77
2026-12-02 09:02:59 UTC  CROP  P18 P18_c01.jpg scan_box=623,1015,781,1087 size=700x319
2026-12-02 09:02:59 UTC  CROP  P19 P19_c01.jpg scan_box=939,1016,1208,1084 size=700x177
2026-12-02 09:02:59 UTC  CROP  P20 P20_c01.jpg scan_box=1313,1012,1375,1089 size=564x700
2026-12-02 09:02:59 UTC  CROP  P21 P21_c01.jpg scan_box=1372,1158,1525,1225 size=700x307
2026-12-02 09:03:00 UTC  CROP  P22 P22_c01.jpg scan_box=237,1225,500,1303 size=700x208
2026-12-02 09:03:00 UTC  CROP  P24 P24_c01.jpg scan_box=872,1234,1017,1307 size=700x352
2026-12-02 09:03:00 UTC  CROP  P25 P25_c01.jpg scan_box=235,1295,371,1371 size=700x391
2026-12-02 09:03:48 UTC  CROP  P26 P26_c01.jpg scan_box=329,1444,720,1509 size=700x116
2026-12-02 09:03:48 UTC  CROP  P26 P26_c02.jpg scan_box=776,1442,945,1512 size=700x290
2026-12-02 09:03:48 UTC  CROP  P27 P27_c01.jpg scan_box=1087,1442,1377,1512 size=700x169
2026-12-02 09:03:49 UTC  CROP  P28 P28_c01.jpg scan_box=232,1519,309,1581 size=700x564
2026-12-02 09:03:49 UTC  CROP  P29 P29_c01.jpg scan_box=1108,1589,1177,1649 size=700x609
2026-12-02 09:03:49 UTC  CROP  P30 P30_c01.jpg scan_box=1576,1588,1694,1653 size=700x386
2026-12-02 09:03:49 UTC  CROP  P31 P31_c01.jpg scan_box=421,1661,493,1725 size=700x622
2026-12-02 09:03:49 UTC  CROP  P32 P32_c01.jpg scan_box=527,1660,668,1729 size=700x343
2026-12-02 09:03:49 UTC  CROP  P33 P33_c01.jpg scan_box=1309,1662,1389,1720 size=700x508
2026-12-02 09:03:50 UTC  CROP  P34 P34_c01.jpg scan_box=1489,1662,1636,1719 size=700x271
2026-12-02 09:03:50 UTC  CROP  P35 P35_c01.jpg scan_box=463,1734,530,1793 size=700x616
2026-12-02 09:03:50 UTC  CROP  P36 P36_c01.jpg scan_box=1079,1732,1144,1794 size=700x668
2026-12-02 09:03:50 UTC  CROP  P37 P37_c01.jpg scan_box=236,1800,392,1869 size=700x310
2026-12-02 09:03:50 UTC  CROP  P38 P38_c01.jpg scan_box=682,1802,756,1865 size=700x596
2026-12-02 09:03:50 UTC  CROP  P39 P39_c01.jpg scan_box=1131,1804,1205,1865 size=700x577
2026-12-02 09:03:51 UTC  CROP  P40 P40_c01.jpg scan_box=1316,1803,1431,1861 size=700x353
2026-12-02 09:04:24 UTC  CROP  P41 P41_c01.jpg scan_box=486,1867,632,1931 size=700x307
2026-12-02 09:04:24 UTC  CROP  P42 P42_c01.jpg scan_box=935,1869,1219,1935 size=700x163
2026-12-02 09:04:24 UTC  CROP  P43 P43_c01.jpg scan_box=1137,1944,1280,2005 size=700x299
2026-12-02 09:04:25 UTC  CROP  P44 P44_c01.jpg scan_box=234,2076,297,2129 size=700x589
2026-12-02 09:04:25 UTC  CROP  P45 P45_c01.jpg scan_box=505,2071,848,2130 size=700x120
2026-12-02 09:04:25 UTC  CROP  X01 X01_c01.jpg scan_box=1188,711,1373,789 size=700x295 on=G03
2026-12-02 09:04:25 UTC  CROP  P26 P26_c03.jpg scan_box=425,1442,482,1497 size=700x675
2026-12-02 09:04:25 UTC  CROP  P27 P27_c02.jpg scan_box=1192,1443,1251,1497 size=700x641
2026-12-02 09:05:07 UTC  READINGS  places=38 letters=76 seen_sha256=a3deb60348190a7826df971b88f202b24f4a3b86a6e51e2e0fd7bd425e64e9c9
2026-12-02 09:07:38 UTC  APPLY  places=38 changed=7 page_sha256=b3d4573e02957f1a0c772877b82104360c659dec9f0a0c5ae9c8f8be29b8d63e answers_sha256=530a142daaabb3f3b9631820c21e51f48a761cb6e93f7d2044b49076ea2a5e4e unknown_commands=0
2026-12-02 09:07:38 UTC  DONE  all conditions hold
2026-12-02 09:15:56 UTC  DONE  all conditions hold
```
