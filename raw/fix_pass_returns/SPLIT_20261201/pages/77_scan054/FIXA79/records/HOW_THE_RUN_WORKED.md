# How the run worked: FIXA79_77_054

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA79_77_054

Page: cote 77, scan 54. Written by tools/done.py from out/progress.log, 2026-12-01 15:43:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 38 |
| steps 3 and 4, cut with crop.py | 9 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 7 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 7 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 13 |

| confidence | places |
|---|---|
| high | 15 |
| low | 3 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 15:34:42 UTC  PLACES  places=23 pictures=4 his=0 placed_by_map=23
2026-12-01 15:35:07 UTC  CROP  P01 P01_c01.jpg scan_box=476,23,661,139 size=700x439
2026-12-01 15:35:07 UTC  CROP  P02 P02_c01.jpg scan_box=1471,87,1666,209 size=700x438
2026-12-01 15:35:07 UTC  CROP  P03 P03_c01.jpg scan_box=894,213,1537,318 size=700x114
2026-12-01 15:35:07 UTC  CROP  P03 P03_c02.jpg scan_box=231,323,740,423 size=700x138
2026-12-01 15:35:07 UTC  CROP  P04 P04_c01.jpg scan_box=1092,375,1305,483 size=700x355
2026-12-01 15:35:07 UTC  CROP  P06 P06_c01.jpg scan_box=578,505,862,590 size=700x210
2026-12-01 15:35:07 UTC  CROP  P08 P08_c01.jpg scan_box=204,707,490,872 size=700x404
2026-12-01 15:35:07 UTC  CROP  P09 P09_c01.jpg scan_box=1158,678,1386,806 size=700x393
2026-12-01 15:35:07 UTC  CROP  P10 P10_c01.jpg scan_box=338,862,473,965 size=700x534
2026-12-01 15:35:07 UTC  CROP  P11 P11_c01.jpg scan_box=344,948,463,1079 size=636x700
2026-12-01 15:35:07 UTC  CROP  P12 P12_c01.jpg scan_box=1129,896,1329,1050 size=700x539
2026-12-01 15:35:07 UTC  CROP  P13 P13_c01.jpg scan_box=1420,896,1609,1009 size=700x419
2026-12-01 15:35:07 UTC  CROP  P14 P14_c01.jpg scan_box=146,1052,339,1148 size=700x348
2026-12-01 15:35:07 UTC  CROP  P15 P15_c01.jpg scan_box=513,1044,1107,1174 size=700x153
2026-12-01 15:35:30 UTC  CROP  P17 P17_c01.jpg scan_box=519,1214,982,1363 size=700x225
2026-12-01 15:35:30 UTC  CROP  P17 P17_c02.jpg scan_box=1267,1177,1545,1296 size=700x300
2026-12-01 15:35:30 UTC  CROP  P18 P18_c01.jpg scan_box=606,1436,845,1588 size=700x445
2026-12-01 15:35:30 UTC  CROP  P18 P18_c02.jpg scan_box=809,1414,1509,1567 size=700x153
2026-12-01 15:35:30 UTC  CROP  P20 P20_c01.jpg scan_box=1380,1531,1484,1628 size=700x653
2026-12-01 15:35:30 UTC  CROP  P21 P21_c01.jpg scan_box=948,1623,1060,1719 size=700x600
2026-12-01 15:35:30 UTC  CROP  P22 P22_c01.jpg scan_box=737,1728,884,1872 size=700x686
2026-12-01 15:35:30 UTC  CROP  P26 P26_c01.jpg scan_box=674,1907,1351,2074 size=700x173
2026-12-01 15:35:30 UTC  CROP  P30 P30_c01.jpg scan_box=1474,2003,1656,2116 size=700x435
2026-12-01 15:35:30 UTC  CROP  P31 P31_c01.jpg scan_box=758,2125,854,2210 size=700x620
2026-12-01 15:35:30 UTC  CROP  P32 P32_c01.jpg scan_box=1394,2079,1559,2218 size=700x590
2026-12-01 15:35:30 UTC  CROP  P33 P33_c01.jpg scan_box=741,2214,1110,2332 size=700x224
2026-12-01 15:35:30 UTC  CROP  P33 P33_c02.jpg scan_box=1210,2188,1598,2309 size=700x218
2026-12-01 15:36:06 UTC  CROP  P01 P01_c02.jpg scan_box=525,20,652,132 size=700x617
2026-12-01 15:36:06 UTC  CROP  P02 P02_c02.jpg scan_box=1516,90,1666,202 size=700x523
2026-12-01 15:36:06 UTC  CROP  P03 P03_c03.jpg scan_box=894,232,1213,309 size=700x169
2026-12-01 15:36:06 UTC  CROP  P03 P03_c04.jpg scan_box=1204,225,1537,297 size=700x151
2026-12-01 15:36:06 UTC  CROP  P17 P17_c03.jpg scan_box=645,1222,972,1319 size=700x208
2026-12-01 15:36:06 UTC  CROP  P18 P18_c03.jpg scan_box=1294,1409,1492,1525 size=700x410
2026-12-01 15:36:07 UTC  CROP  P20 P20_c02.jpg scan_box=1372,1529,1491,1636 size=700x629
2026-12-01 15:36:07 UTC  CROP  P30 P30_c02.jpg scan_box=1605,2009,1666,2095 size=497x700
2026-12-01 15:36:07 UTC  CROP  P32 P32_c02.jpg scan_box=1435,2079,1547,2221 size=552x700
2026-12-01 15:36:07 UTC  CROP  P33 P33_c03.jpg scan_box=885,2234,958,2317 size=616x700
2026-12-01 15:36:07 UTC  CROP  P06 P06_c02.jpg scan_box=596,508,826,578 size=700x213
2026-12-01 15:36:58 UTC  READINGS  places=23 letters=40 seen_sha256=80a3e0efc5eb9992f9766961174d72fbc7c3ea277b8f12e689e493d16f95ff6d
2026-12-01 15:37:53 UTC  CROP  P15 P15_c02.jpg scan_box=357,1069,549,1163 size=700x343
2026-12-01 15:37:53 UTC  CROP  P17 P17_c04.jpg scan_box=628,1208,869,1338 size=700x378
2026-12-01 15:37:53 UTC  CROP  P18 P18_c04.jpg scan_box=606,1456,809,1575 size=700x410
2026-12-01 15:37:53 UTC  CROP  P32 P32_c03.jpg scan_box=1394,2083,1487,2210 size=513x700
2026-12-01 15:37:53 UTC  CROP  P33 P33_c04.jpg scan_box=885,2230,982,2321 size=700x657
2026-12-01 15:39:33 UTC  CROP  P18 P18_c05.jpg scan_box=600,1422,825,1594 size=700x535
2026-12-01 15:39:33 UTC  CROP  P13 P13_c02.jpg scan_box=1432,896,1587,983 size=700x393
2026-12-01 15:39:33 UTC  CROP  P15 P15_c03.jpg scan_box=513,1051,770,1168 size=700x319
2026-12-01 15:39:33 UTC  CROP  P08 P08_c02.jpg scan_box=228,775,312,861 size=684x700
2026-12-01 15:41:18 UTC  APPLY  places=23 changed=12 page_sha256=1d3c5329cfe2a7a6f56d92fb43e168ee7960c56dbfeaf05d3ba55e0e37038c91 answers_sha256=62e0a8fc82d33a8b67ac49c7e4370b17842ee27488693763fa024859e2a8981d unknown_commands=0
2026-12-01 15:41:38 UTC  DONE  all conditions hold
2026-12-01 15:43:13 UTC  DONE  all conditions hold
```
