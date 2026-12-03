# How the run worked: Q29_16_29_103

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q29_16_29_103

Page: cote 29, scan 103. Written by tools/done.py from out/progress.log, 2026-12-03 20:55:56 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 43 place pictures, 1 `_his` pictures |
| step 2, cut with crop.py | 48 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

43 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 13 |
| open | 17 |

| decided by | places |
|---|---|
| INK | 14 |
| PAGE | 6 |
| SKELETON | 8 |
| STROKE | 15 |

| confidence | places |
|---|---|
| high | 21 |
| medium | 22 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 21 |
| kept, on a close-up | 22 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:50:35 UTC  PLACES  places=43 pictures=5 his=1 placed_by_map=46
2026-12-03 20:51:04 UTC  CROP  P02 P02_c01.jpg scan_box=921,76,1043,146 size=700x402
2026-12-03 20:51:04 UTC  CROP  P03 P03_c01.jpg scan_box=1074,63,1253,147 size=700x328
2026-12-03 20:51:04 UTC  CROP  P04 P04_c01.jpg scan_box=251,146,362,232 size=700x542
2026-12-03 20:51:04 UTC  CROP  P05 P05_c01.jpg scan_box=475,134,925,222 size=700x137
2026-12-03 20:51:04 UTC  CROP  P07 P07_c01.jpg scan_box=526,229,729,305 size=700x262
2026-12-03 20:51:04 UTC  CROP  P08 P08_c01.jpg scan_box=882,225,1127,293 size=700x194
2026-12-03 20:51:04 UTC  CROP  P09 P09_c01.jpg scan_box=712,274,1188,341 size=700x99
2026-12-03 20:51:05 UTC  CROP  P09 P09_c02.jpg scan_box=981,317,1412,380 size=700x102
2026-12-03 20:51:05 UTC  CROP  P10 P10_c01.jpg scan_box=1395,293,1502,370 size=700x504
2026-12-03 20:51:05 UTC  CROP  P11 P11_c01.jpg scan_box=1498,290,1648,365 size=700x350
2026-12-03 20:51:05 UTC  CROP  P12 P12_c01.jpg scan_box=945,352,1610,444 size=700x97
2026-12-03 20:51:05 UTC  CROP  P14 P14_c01.jpg scan_box=1170,419,1624,497 size=700x120
2026-12-03 20:51:05 UTC  CROP  P15 P15_c01.jpg scan_box=275,506,415,606 size=700x500
2026-12-03 20:51:05 UTC  CROP  P16 P16_c01.jpg scan_box=704,502,1309,591 size=700x103
2026-12-03 20:51:20 UTC  CROP  P17 P17_c01.jpg scan_box=291,599,510,687 size=700x281
2026-12-03 20:51:20 UTC  CROP  P18 P18_c01.jpg scan_box=629,581,995,697 size=700x222
2026-12-03 20:51:20 UTC  CROP  P18 P18_c02.jpg scan_box=952,591,1330,681 size=700x167
2026-12-03 20:51:20 UTC  CROP  P19 P19_c01.jpg scan_box=303,702,827,788 size=700x115
2026-12-03 20:51:20 UTC  CROP  P20 P20_c01.jpg scan_box=298,791,607,908 size=700x265
2026-12-03 20:51:20 UTC  CROP  P21 P21_c01.jpg scan_box=589,765,862,876 size=700x285
2026-12-03 20:51:20 UTC  CROP  P22 P22_c01.jpg scan_box=863,758,1325,849 size=700x138
2026-12-03 20:51:20 UTC  CROP  P23 P23_c01.jpg scan_box=1066,836,1398,927 size=700x192
2026-12-03 20:51:20 UTC  CROP  P24 P24_c01.jpg scan_box=1394,833,1500,907 size=700x489
2026-12-03 20:51:20 UTC  CROP  P25 P25_c01.jpg scan_box=1481,828,1673,916 size=700x321
2026-12-03 20:51:20 UTC  CROP  P26 P26_c01.jpg scan_box=745,950,867,1044 size=700x539
2026-12-03 20:51:21 UTC  CROP  P27 P27_c01.jpg scan_box=870,930,1351,1036 size=700x154
2026-12-03 20:51:21 UTC  CROP  P28 P28_c01.jpg scan_box=1356,902,1665,1020 size=700x267
2026-12-03 20:51:21 UTC  CROP  P29 P29_c01.jpg scan_box=470,1023,844,1134 size=700x208
2026-12-03 20:51:21 UTC  CROP  P30 P30_c01.jpg scan_box=843,1011,974,1113 size=700x545
2026-12-03 20:51:21 UTC  CROP  P31 P31_c01.jpg scan_box=481,1109,604,1192 size=700x472
2026-12-03 20:53:12 UTC  CROP  P32 P32_c01.jpg scan_box=635,1143,966,1252 size=700x231
2026-12-03 20:53:13 UTC  CROP  P32 P32_c02.jpg scan_box=937,1130,1391,1263 size=700x205
2026-12-03 20:53:13 UTC  CROP  P33 P33_c01.jpg scan_box=309,1368,555,1483 size=700x327
2026-12-03 20:53:13 UTC  CROP  P35 P35_c01.jpg scan_box=650,1426,1165,1578 size=700x207
2026-12-03 20:53:13 UTC  CROP  P36 P36_c01.jpg scan_box=308,1564,659,1681 size=700x233
2026-12-03 20:53:13 UTC  CROP  P37 P37_c01.jpg scan_box=323,1640,664,1754 size=700x234
2026-12-03 20:53:13 UTC  CROP  P38 P38_c01.jpg scan_box=902,1605,1199,1691 size=700x203 on=G05
2026-12-03 20:53:13 UTC  CROP  P39 P39_c01.jpg scan_box=1204,1571,1327,1671 size=700x569 on=G05
2026-12-03 20:53:13 UTC  CROP  P40 P40_c01.jpg scan_box=1400,1571,1626,1669 size=700x304 on=G05
2026-12-03 20:53:14 UTC  CROP  P41 P41_c01.jpg scan_box=718,1677,854,1773 size=700x494 on=G05
2026-12-03 20:53:14 UTC  CROP  P42 P42_c01.jpg scan_box=1088,1675,1205,1760 size=700x509 on=G05
2026-12-03 20:53:14 UTC  CROP  P44 P44_c01.jpg scan_box=1018,1739,1332,1813 size=700x165 on=G05
2026-12-03 20:53:23 UTC  CROP  P45 P45_c01.jpg scan_box=1036,1969,1530,2056 size=700x123
2026-12-03 20:53:23 UTC  CROP  P46 P46_c01.jpg scan_box=507,2040,1011,2123 size=700x115
2026-12-03 20:53:23 UTC  CROP  P46 P46_c02.jpg scan_box=946,2032,1469,2128 size=700x128
2026-12-03 20:53:23 UTC  CROP  P47 P47_c01.jpg scan_box=1368,56,1592,208 size=700x475 on=G01
2026-12-03 20:53:23 UTC  CROP  P48 P48_c01.jpg scan_box=320,1797,1020,2036 size=700x239 on=G05
2026-12-03 20:53:23 UTC  CROP  P48 P48_c02.jpg scan_box=988,1770,1626,2007 size=700x260 on=G05
2026-12-03 20:54:00 UTC  READINGS  places=43 letters=83 seen_sha256=c8327df19ee89aaf79019df204c9a377e026feb0669bca19ff16d046443e76ef
2026-12-03 20:55:39 UTC  APPLY  places=43 changed=21 page_sha256=740373e0f07babd22e7981bdc08ad9a963599197c0262f869bd56202f08e0984 answers_sha256=4db59f6640ff93cf756b4ce299ed787fa8790ebd6263a48b992913085372dcae unknown_commands=0
2026-12-03 20:55:39 UTC  DONE  all conditions hold
2026-12-03 20:55:56 UTC  DONE  all conditions hold
```
