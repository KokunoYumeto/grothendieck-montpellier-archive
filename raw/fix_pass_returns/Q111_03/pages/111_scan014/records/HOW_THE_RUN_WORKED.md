# How the run worked: Q111_03_111_014

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q111_03_111_014

Page: cote 111, scan 14. Written by tools/done.py from out/progress.log, 2026-12-02 09:47:52 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 26 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 32 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

26 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| open | 16 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 2 |
| SKELETON | 4 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 10 |
| low | 4 |
| medium | 12 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 20 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:16:22 UTC  PLACES  places=26 pictures=6 his=0 placed_by_map=34
2026-12-02 09:18:17 UTC  CROP  P02 P02_c01.jpg scan_box=1557,142,1690,193 size=700x268
2026-12-02 09:18:17 UTC  CROP  P03 P03_c01.jpg scan_box=291,182,496,228 size=700x157
2026-12-02 09:18:18 UTC  CROP  P04 P04_c01.jpg scan_box=354,203,633,272 size=700x173
2026-12-02 09:18:18 UTC  CROP  P06 P06_c01.jpg scan_box=1640,213,1690,269 size=625x700
2026-12-02 09:18:18 UTC  CROP  P07 P07_c01.jpg scan_box=608,340,902,518 size=700x424
2026-12-02 09:18:18 UTC  CROP  P07 P07_c02.jpg scan_box=870,395,1067,464 size=700x245
2026-12-02 09:18:18 UTC  CROP  P08 P08_c01.jpg scan_box=492,531,834,602 size=700x145
2026-12-02 09:18:18 UTC  CROP  P10 P10_c01.jpg scan_box=794,694,914,753 size=700x344
2026-12-02 09:18:18 UTC  CROP  P11 P11_c01.jpg scan_box=360,761,565,828 size=700x229
2026-12-02 09:18:19 UTC  CROP  P13 P13_c01.jpg scan_box=433,841,567,887 size=700x240
2026-12-02 09:18:19 UTC  CROP  P14 P14_c01.jpg scan_box=1194,808,1683,869 size=700x87
2026-12-02 09:18:19 UTC  CROP  P15 P15_c01.jpg scan_box=498,875,848,929 size=700x108
2026-12-02 09:18:19 UTC  CROP  P16 P16_c01.jpg scan_box=899,903,1171,966 size=700x162
2026-12-02 09:18:19 UTC  CROP  P18 P18_c01.jpg scan_box=1584,988,1683,1042 size=700x382
2026-12-02 09:18:19 UTC  CROP  P19 P19_c01.jpg scan_box=1569,1131,1686,1184 size=700x317
2026-12-02 09:18:19 UTC  CROP  P20 P20_c01.jpg scan_box=282,1263,559,1330 size=700x169
2026-12-02 09:18:20 UTC  CROP  P21 P21_c01.jpg scan_box=562,1229,960,1317 size=700x155
2026-12-02 09:18:20 UTC  CROP  P22 P22_c01.jpg scan_box=1176,1260,1307,1328 size=700x363
2026-12-02 09:18:20 UTC  CROP  P24 P24_c01.jpg scan_box=1092,1342,1442,1431 size=700x178
2026-12-02 09:18:20 UTC  CROP  P25 P25_c01.jpg scan_box=1631,1412,1690,1466 size=700x641
2026-12-02 09:18:20 UTC  CROP  P26 P26_c01.jpg scan_box=485,1455,798,1540 size=700x190
2026-12-02 09:18:20 UTC  CROP  P27 P27_c01.jpg scan_box=1551,1489,1689,1551 size=700x314
2026-12-02 09:18:20 UTC  CROP  P29 P29_c01.jpg scan_box=1552,1724,1660,1788 size=700x415
2026-12-02 09:18:21 UTC  CROP  P30 P30_c01.jpg scan_box=1658,1728,1688,1777 size=429x700
2026-12-02 09:18:21 UTC  CROP  P31 P31_c01.jpg scan_box=1564,1862,1682,1936 size=700x439
2026-12-02 09:18:21 UTC  CROP  P31 P31_c02.jpg scan_box=273,1914,524,2000 size=700x240
2026-12-02 09:18:21 UTC  CROP  P33 P33_c01.jpg scan_box=810,1991,1016,2059 size=700x231
2026-12-02 09:18:21 UTC  CROP  P35 P35_c01.jpg scan_box=142,801,188,891 size=358x700 on=G03
2026-12-02 09:18:21 UTC  CROP  P37 P37_c01.jpg scan_box=35,1072,324,1175 size=700x249 on=G04
2026-12-02 09:19:19 UTC  CROP  P14 P14_c02.jpg scan_box=1373,836,1683,868 size=700x72
2026-12-02 09:19:19 UTC  CROP  P16 P16_c02.jpg scan_box=1053,903,1125,948 size=700x437
2026-12-02 09:19:19 UTC  CROP  P04 P04_c02.jpg scan_box=358,210,473,260 size=700x304
2026-12-02 09:21:15 UTC  READINGS  places=26 letters=45 seen_sha256=4c708d35ec0eb6662414d088fa809693adc5a7d483b5141b0f571b9101d017b0
2026-12-02 09:26:14 UTC  APPLY  places=26 changed=6 page_sha256=2d2deb35ec4e1a4f6aaea3544dd4452525193fd427a71606e87b7bd0f2674af0 answers_sha256=ac5abaf2f72ccd8d10818788740814fd93761b808c5374ec2db8c51f7c89c5d1 unknown_commands=1
2026-12-02 09:26:14 UTC  DONE  all conditions hold
2026-12-02 09:28:16 UTC  DONE  all conditions hold
2026-12-02 09:47:52 UTC  DONE  all conditions hold
```
