# How the run worked: Q156x8_12_156-8_060

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x8_12_156-8_060

Page: cote 156-8, scan 60. Written by tools/done.py from out/progress.log, 2026-12-03 14:10:27 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 7 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 3 |
| SENSE | 2 |
| SKELETON | 6 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 18 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 8 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:04:42 UTC  PLACES  places=21 pictures=5 his=0 placed_by_map=27
2026-12-03 14:06:16 UTC  CROP  P02 P02_c01.jpg scan_box=1086,78,1425,206 size=700x264
2026-12-03 14:06:16 UTC  CROP  P03 P03_c01.jpg scan_box=713,212,866,314 size=700x467
2026-12-03 14:06:16 UTC  CROP  P04 P04_c01.jpg scan_box=1124,141,1464,276 size=700x278
2026-12-03 14:06:16 UTC  CROP  P05 P05_c01.jpg scan_box=529,251,868,369 size=700x244
2026-12-03 14:06:16 UTC  CROP  P08 P08_c01.jpg scan_box=776,564,1196,649 size=700x142
2026-12-03 14:06:16 UTC  CROP  P10 P10_c01.jpg scan_box=428,707,493,757 size=700x538
2026-12-03 14:06:17 UTC  CROP  P11 P11_c01.jpg scan_box=1396,729,1562,820 size=700x384
2026-12-03 14:06:17 UTC  CROP  P13 P13_c01.jpg scan_box=681,991,887,1041 size=700x170
2026-12-03 14:06:17 UTC  CROP  P14 P14_c01.jpg scan_box=960,946,1086,1012 size=700x367
2026-12-03 14:06:17 UTC  CROP  P15 P15_c01.jpg scan_box=614,1036,749,1122 size=700x446
2026-12-03 14:06:17 UTC  CROP  P16 P16_c01.jpg scan_box=1130,1036,1408,1154 size=700x297
2026-12-03 14:06:17 UTC  CROP  P17 P17_c01.jpg scan_box=310,1297,672,1364 size=700x130
2026-12-03 14:06:17 UTC  CROP  P19 P19_c01.jpg scan_box=822,1428,1058,1513 size=700x252
2026-12-03 14:06:18 UTC  CROP  P19 P19_c02.jpg scan_box=1108,1406,1379,1529 size=700x318
2026-12-03 14:06:18 UTC  CROP  P21 P21_c01.jpg scan_box=1514,973,1530,1050 size=145x700
2026-12-03 14:06:18 UTC  CROP  P22 P22_c01.jpg scan_box=825,1645,895,1704 size=700x590
2026-12-03 14:06:18 UTC  CROP  P23 P23_c01.jpg scan_box=534,1767,617,1895 size=454x700
2026-12-03 14:06:18 UTC  CROP  P24 P24_c01.jpg scan_box=1326,1703,1387,1775 size=593x700
2026-12-03 14:06:18 UTC  CROP  P25 P25_c01.jpg scan_box=1497,1698,1634,1809 size=700x567
2026-12-03 14:06:19 UTC  CROP  P27 P27_c01.jpg scan_box=357,2229,596,2311 size=700x240
2026-12-03 14:07:13 UTC  CROP  P21 P21_c02.jpg scan_box=1385,1532,1513,1595 size=700x345 on=G04
2026-12-03 14:07:13 UTC  CROP  P06 P06_c01.jpg scan_box=1157,349,1602,459 size=700x173
2026-12-03 14:07:14 UTC  CROP  P09 P09_c01.jpg scan_box=1247,555,1590,655 size=700x204 on=G02
2026-12-03 14:08:14 UTC  READINGS  places=21 letters=40 seen_sha256=17bfc9f27ff912a7fd99a8fcd2cc1f2f5c24a0a01caef3f22b374f0e6589cb77
2026-12-03 14:09:11 UTC  CROP  X01 X01_c01.jpg scan_box=1250,555,1593,652 size=700x198 on=G02
2026-12-03 14:10:27 UTC  APPLY  places=21 changed=13 page_sha256=d9298a3a4a5227f57ff6768b621307002c6d2bfc8fab5d227414d2fb7c6a7afe answers_sha256=f2dafe27fb295cd1b917db263d10f298a5542c8db903afcb171eb04eb7bc0a6e unknown_commands=0
2026-12-03 14:10:27 UTC  DONE  all conditions hold
```
