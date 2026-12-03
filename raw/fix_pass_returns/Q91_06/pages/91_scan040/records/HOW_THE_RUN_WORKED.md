# How the run worked: Q91_06_91_040

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q91_06_91_040

Page: cote 91, scan 40. Written by tools/done.py from out/progress.log, 2026-12-03 08:39:55 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 32 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 35 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

32 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 12 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 9 |
| STROKE | 14 |

| confidence | places |
|---|---|
| high | 25 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 17 |
| kept, on a close-up | 11 |
| kept, without a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:31:22 UTC  PLACES  places=32 pictures=5 his=0 placed_by_map=41
2026-12-03 08:32:57 UTC  CROP  P01 P01_c01.jpg scan_box=307,143,504,349 size=669x700
2026-12-03 08:32:57 UTC  CROP  P01 P01_c02.jpg scan_box=147,147,302,353 size=527x700
2026-12-03 08:32:58 UTC  CROP  P02 P02_c01.jpg scan_box=216,538,440,725 size=700x584 on=G02
2026-12-03 08:32:58 UTC  CROP  P05 P05_c01.jpg scan_box=904,258,1031,331 size=700x402
2026-12-03 08:32:58 UTC  CROP  P06 P06_c01.jpg scan_box=1456,257,1598,330 size=700x360
2026-12-03 08:32:58 UTC  CROP  P07 P07_c01.jpg scan_box=715,331,896,411 size=700x309
2026-12-03 08:32:58 UTC  CROP  P08 P08_c01.jpg scan_box=1430,324,1666,429 size=700x311
2026-12-03 08:32:58 UTC  CROP  P09 P09_c01.jpg scan_box=902,486,1221,559 size=700x160
2026-12-03 08:32:58 UTC  CROP  P10 P10_c01.jpg scan_box=1224,477,1399,559 size=700x328
2026-12-03 08:32:59 UTC  CROP  P12 P12_c01.jpg scan_box=711,559,907,630 size=700x254
2026-12-03 08:32:59 UTC  CROP  P13 P13_c01.jpg scan_box=1227,558,1425,638 size=700x283
2026-12-03 08:32:59 UTC  CROP  P14 P14_c01.jpg scan_box=1423,564,1538,638 size=700x450
2026-12-03 08:32:59 UTC  CROP  P16 P16_c01.jpg scan_box=1343,639,1611,725 size=700x225
2026-12-03 08:32:59 UTC  CROP  P17 P17_c01.jpg scan_box=492,799,605,878 size=700x489
2026-12-03 08:32:59 UTC  CROP  P18 P18_c01.jpg scan_box=1139,808,1429,886 size=700x188
2026-12-03 08:32:59 UTC  CROP  P21 P21_c01.jpg scan_box=993,923,1638,1023 size=700x109
2026-12-03 08:33:00 UTC  CROP  P24 P24_c01.jpg scan_box=1154,1103,1469,1217 size=700x253
2026-12-03 08:33:00 UTC  CROP  P27 P27_c01.jpg scan_box=852,1338,1373,1440 size=700x137
2026-12-03 08:33:00 UTC  CROP  P28 P28_c01.jpg scan_box=318,1559,558,1635 size=700x222
2026-12-03 08:33:00 UTC  CROP  P30 P30_c01.jpg scan_box=1427,1588,1528,1639 size=700x353
2026-12-03 08:33:00 UTC  CROP  P31 P31_c01.jpg scan_box=325,1632,675,1756 size=700x248
2026-12-03 08:33:00 UTC  CROP  P32 P32_c01.jpg scan_box=1076,1633,1386,1765 size=700x298
2026-12-03 08:33:00 UTC  CROP  P34 P34_c01.jpg scan_box=375,1860,686,1961 size=700x227
2026-12-03 08:33:01 UTC  CROP  P35 P35_c01.jpg scan_box=690,1872,775,1930 size=700x478
2026-12-03 08:33:01 UTC  CROP  P37 P37_c01.jpg scan_box=757,1931,1131,2027 size=700x180
2026-12-03 08:33:01 UTC  CROP  P40 P40_c01.jpg scan_box=826,2103,917,2145 size=700x323
2026-12-03 08:33:01 UTC  CROP  P42 P42_c01.jpg scan_box=1446,320,1666,438 size=700x375 on=G01
2026-12-03 08:33:01 UTC  CROP  P43 P43_c01.jpg scan_box=1340,698,1657,785 size=700x192 on=G02
2026-12-03 08:33:01 UTC  CROP  P44 P44_c01.jpg scan_box=46,1665,269,1850 size=700x581 on=G04
2026-12-03 08:34:05 UTC  CROP  P02 P02_c02.jpg scan_box=298,446,442,697 size=402x700 on=G02
2026-12-03 08:34:05 UTC  CROP  P08 P08_c02.jpg scan_box=1529,323,1582,369 size=700x608
2026-12-03 08:34:05 UTC  CROP  P21 P21_c02.jpg scan_box=1121,932,1393,999 size=700x172
2026-12-03 08:34:05 UTC  CROP  P42 P42_c02.jpg scan_box=1345,704,1652,769 size=700x148 on=G02
2026-12-03 08:34:06 UTC  CROP  P43 P43_c02.jpg scan_box=711,713,1067,806 size=700x183 on=G02
2026-12-03 08:34:06 UTC  CROP  P43 P43_c03.jpg scan_box=1073,731,1575,821 size=700x125 on=G02
2026-12-03 08:34:57 UTC  READINGS  places=32 letters=63 seen_sha256=345e123fb21bd11b80b060d41acf25e54b8bf58d293079b8d9c37081269b3342
2026-12-03 08:36:44 UTC  CROP  P43 P43_c04.jpg scan_box=44,1669,265,1852 size=700x580 on=G04
2026-12-03 08:36:44 UTC  CROP  P10 P10_c02.jpg scan_box=1293,493,1379,551 size=700x472
2026-12-03 08:37:44 UTC  CROP  X01 X01_c01.jpg scan_box=1466,1783,1635,1869 size=700x356 on=G04
2026-12-03 08:39:55 UTC  APPLY  places=32 changed=17 page_sha256=d2f8c047d9da282caae674114f8bd535fd35398311b5491847f322025f4aab8f answers_sha256=7bb3eca0910af755ba39febfc4e2d54ded1d16e3d08c3fe8fae5b541f9b830a2 unknown_commands=0
2026-12-03 08:39:55 UTC  DONE  all conditions hold
```
