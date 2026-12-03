# How the run worked: Q46_10_46_013

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q46_10_46_013

Page: cote 46, scan 13. Written by tools/done.py from out/progress.log, 2026-12-03 15:38:15 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 28 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 5 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 13 |
| low | 3 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 13 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:11:24 UTC  PLACES  places=22 pictures=6 his=0 placed_by_map=18
2026-12-03 15:13:56 UTC  CROP  P01 P01_c01.jpg scan_box=425,115,598,203 size=700x356
2026-12-03 15:13:56 UTC  CROP  P02 P02_c01.jpg scan_box=1399,137,1560,219 size=700x357
2026-12-03 15:13:57 UTC  CROP  P03 P03_c01.jpg scan_box=1350,220,1649,319 size=700x232
2026-12-03 15:13:57 UTC  CROP  P04 P04_c01.jpg scan_box=987,403,1163,505 size=700x406
2026-12-03 15:13:57 UTC  CROP  P05 P05_c01.jpg scan_box=816,480,950,560 size=700x418
2026-12-03 15:13:58 UTC  CROP  P06 P06_c01.jpg scan_box=1402,486,1525,564 size=700x444
2026-12-03 15:13:58 UTC  CROP  P07 P07_c01.jpg scan_box=671,732,882,847 size=700x382
2026-12-03 15:13:58 UTC  CROP  P07 P07_c02.jpg scan_box=952,705,1241,845 size=700x339
2026-12-03 15:13:58 UTC  CROP  P08 P08_c01.jpg scan_box=836,831,959,904 size=700x415
2026-12-03 15:13:59 UTC  CROP  P09 P09_c01.jpg scan_box=311,1035,640,1149 size=700x243
2026-12-03 15:13:59 UTC  CROP  P09 P09_c02.jpg scan_box=638,1084,1115,1174 size=700x132
2026-12-03 15:13:59 UTC  CROP  P09 P09_c03.jpg scan_box=1052,1026,1667,1106 size=700x91
2026-12-03 15:13:59 UTC  CROP  P10 P10_c01.jpg scan_box=672,994,863,1100 size=700x388
2026-12-03 15:14:00 UTC  CROP  P11 P11_c01.jpg scan_box=1037,1125,1241,1234 size=700x374
2026-12-03 15:14:00 UTC  CROP  P12 P12_c01.jpg scan_box=1231,1389,1452,1511 size=700x386
2026-12-03 15:14:00 UTC  CROP  P13 P13_c01.jpg scan_box=365,1516,683,1619 size=700x227
2026-12-03 15:14:01 UTC  CROP  P14 P14_c01.jpg scan_box=827,1512,925,1599 size=700x621
2026-12-03 15:14:01 UTC  CROP  P15 P15_c01.jpg scan_box=1042,1676,1288,1782 size=700x302
2026-12-03 15:14:02 UTC  CROP  P16 P16_c01.jpg scan_box=457,1787,775,1861 size=700x163
2026-12-03 15:14:02 UTC  CROP  P17 P17_c01.jpg scan_box=750,1792,1012,1850 size=700x155
2026-12-03 15:14:03 UTC  CROP  P18 P18_c01.jpg scan_box=407,1833,1088,1902 size=700x71
2026-12-03 15:14:03 UTC  CROP  P19 P19_c01.jpg scan_box=15,237,194,383 size=700x571 on=G01
2026-12-03 15:14:04 UTC  CROP  P20 P20_c01.jpg scan_box=20,397,296,615 size=700x553 on=G02
2026-12-03 15:14:04 UTC  CROP  P20 P20_c02.jpg scan_box=94,580,303,761 size=700x606 on=G02
2026-12-03 15:14:04 UTC  CROP  P21 P21_c01.jpg scan_box=24,1011,289,1230 size=700x578 on=G03
2026-12-03 15:14:05 UTC  CROP  P22 P22_c01.jpg scan_box=7,1211,479,1603 size=700x581 on=page.jpg
2026-12-03 15:16:46 UTC  CROP  P07 P07_c03.jpg scan_box=1263,720,1512,835 size=700x323
2026-12-03 15:16:47 UTC  CROP  P22 P22_c02.jpg scan_box=43,1226,397,1447 size=700x437 on=M01
2026-12-03 15:18:08 UTC  READINGS  places=22 letters=43 seen_sha256=60af8d240e8e8c352b9430be0356d89c450c59df8ae52468a640690eb8c079b8
2026-12-03 15:21:26 UTC  CROP  X01 X01_c01.jpg scan_box=814,1701,924,1773 size=700x458 on=G04
2026-12-03 15:23:10 UTC  APPLY  places=22 changed=10 page_sha256=00503dbb9798be45b51d2099c63af26e432e356646ee0632dc639c80cf8569dc answers_sha256=13e38618faeb0b66477b2049e6285c35bb2a79870fc35a8fe67453265145607c unknown_commands=0
2026-12-03 15:23:11 UTC  DONE  all conditions hold
2026-12-03 15:38:15 UTC  DONE  all conditions hold
```
