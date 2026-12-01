# How the run worked: FIXS10_34_066

Model and effort: GPT-6.2 Sol at reasoning effort max (ChatGPT Work), run FIXS10_34_066

Page: cote 34, scan 66. Written by tools/done.py from out/progress.log, 2026-12-01 15:21:28 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 27 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 48 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

27 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 9 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 1 |
| PLAIN | 7 |
| SKELETON | 4 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 15 |
| low | 3 |
| medium | 9 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 10:32:55 UTC  PLACES  places=27 pictures=4 his=0 placed_by_map=0
2026-12-01 10:33:54 UTC  CROP  P01 P01_c01.jpg scan_box=1075,42,1424,136 size=700x189
2026-12-01 10:33:54 UTC  CROP  P01 P01_c02.jpg scan_box=1245,50,1391,114 size=700x307
2026-12-01 10:33:54 UTC  CROP  P02 P02_c01.jpg scan_box=972,162,1060,226 size=700x509
2026-12-01 10:33:55 UTC  CROP  P03 P03_c01.jpg scan_box=1489,175,1634,239 size=700x309
2026-12-01 10:33:55 UTC  CROP  P03 P03_c02.jpg scan_box=280,257,398,323 size=700x392
2026-12-01 10:33:55 UTC  CROP  P03 P03_c03.jpg scan_box=500,209,667,312 size=700x432
2026-12-01 10:33:55 UTC  CROP  P04 P04_c01.jpg scan_box=733,218,993,312 size=700x253
2026-12-01 10:33:56 UTC  CROP  P05 P05_c01.jpg scan_box=557,289,869,382 size=700x209 on=G01
2026-12-01 10:33:56 UTC  CROP  P06 P06_c01.jpg scan_box=850,329,1019,384 size=700x228
2026-12-01 10:33:56 UTC  CROP  P07 P07_c01.jpg scan_box=1591,326,1658,390 size=700x669
2026-12-01 10:33:56 UTC  CROP  P08 P08_c01.jpg scan_box=1062,400,1172,478 size=700x496
2026-12-01 10:33:57 UTC  CROP  P09 P09_c01.jpg scan_box=620,478,696,535 size=700x525
2026-12-01 10:33:57 UTC  CROP  P10 P10_c01.jpg scan_box=938,571,1114,632 size=700x243
2026-12-01 10:33:57 UTC  CROP  P11 P11_c01.jpg scan_box=522,653,755,743 size=700x270
2026-12-01 10:33:57 UTC  CROP  P12 P12_c01.jpg scan_box=760,666,897,732 size=700x337
2026-12-01 10:33:57 UTC  CROP  P12 P12_c02.jpg scan_box=1354,635,1612,722 size=700x236
2026-12-01 10:33:58 UTC  CROP  P13 P13_c01.jpg scan_box=844,738,1068,819 size=700x253
2026-12-01 10:33:58 UTC  CROP  P14 P14_c01.jpg scan_box=633,949,892,1082 size=700x359 on=page.jpg
2026-12-01 10:33:58 UTC  CROP  P15 P15_c01.jpg scan_box=968,960,1352,1109 size=700x272 on=page.jpg
2026-12-01 10:33:58 UTC  CROP  P16 P16_c01.jpg scan_box=1091,271,1290,344 size=700x257
2026-12-01 10:33:59 UTC  CROP  P17 P17_c01.jpg scan_box=386,1261,577,1326 size=700x238
2026-12-01 10:33:59 UTC  CROP  P18 P18_c01.jpg scan_box=332,1375,434,1429 size=700x371
2026-12-01 10:33:59 UTC  CROP  P19 P19_c01.jpg scan_box=1333,1318,1397,1386 size=659x700
2026-12-01 10:33:59 UTC  CROP  P20 P20_c01.jpg scan_box=622,1435,736,1513 size=700x479
2026-12-01 10:34:00 UTC  CROP  P22 P22_c01.jpg scan_box=1006,1487,1074,1566 size=603x700 on=G04
2026-12-01 10:34:00 UTC  CROP  P23 P23_c01.jpg scan_box=1289,1488,1352,1564 size=580x700 on=G04
2026-12-01 10:34:01 UTC  CROP  P24 P24_c01.jpg scan_box=720,1578,921,1658 size=700x279 on=G04
2026-12-01 10:34:01 UTC  CROP  P25 P25_c01.jpg scan_box=1058,1568,1143,1651 size=700x684 on=G04
2026-12-01 10:34:02 UTC  CROP  P26 P26_c01.jpg scan_box=619,1631,899,1700 size=700x172 on=G04
2026-12-01 10:34:03 UTC  CROP  P26 P26_c02.jpg scan_box=873,1618,1574,1704 size=700x86 on=G04
2026-12-01 10:34:03 UTC  CROP  P27 P27_c01.jpg scan_box=344,1643,734,1834 size=700x343
2026-12-01 10:34:04 UTC  CROP  P27 P27_c02.jpg scan_box=740,1635,1082,1869 size=700x479
2026-12-01 10:34:05 UTC  CROP  P27 P27_c03.jpg scan_box=1086,1612,1626,1878 size=700x345
2026-12-01 10:34:07 UTC  CROP  P27 P27_c04.jpg scan_box=246,1899,892,2116 size=700x235 on=page.jpg
2026-12-01 10:34:08 UTC  CROP  P27 P27_c05.jpg scan_box=873,1887,1522,2127 size=700x259 on=page.jpg
2026-12-01 10:35:12 UTC  CROP  P14 P14_c02.jpg scan_box=539,824,824,931 size=700x263 on=page.jpg
2026-12-01 10:35:13 UTC  CROP  P15 P15_c02.jpg scan_box=880,828,1355,927 size=700x146 on=page.jpg
2026-12-01 10:35:13 UTC  CROP  P16 P16_c02.jpg scan_box=1031,927,1271,1014 size=700x254 on=G03
2026-12-01 10:35:13 UTC  CROP  P27 P27_c06.jpg scan_box=1305,1887,1465,1998 size=700x486 on=page.jpg
2026-12-01 10:35:14 UTC  CROP  P27 P27_c07.jpg scan_box=261,1959,869,2131 size=700x198 on=page.jpg
2026-12-01 10:35:14 UTC  CROP  P27 P27_c08.jpg scan_box=930,1967,1648,2135 size=700x164 on=page.jpg
2026-12-01 10:35:14 UTC  CROP  P27 P27_c09.jpg scan_box=258,1788,888,1948 size=700x178 on=page.jpg
2026-12-01 10:35:14 UTC  CROP  P27 P27_c10.jpg scan_box=865,1762,1515,1937 size=700x188 on=page.jpg
2026-12-01 10:35:39 UTC  CROP  P14 P14_c03.jpg scan_box=725,835,888,961 size=700x541 on=page.jpg
2026-12-01 10:35:39 UTC  CROP  P15 P15_c03.jpg scan_box=903,828,1526,942 size=700x128 on=page.jpg
2026-12-01 10:35:39 UTC  CROP  P27 P27_c11.jpg scan_box=1294,1872,1629,1990 size=700x247 on=page.jpg
2026-12-01 10:35:39 UTC  CROP  P27 P27_c12.jpg scan_box=330,2035,869,2131 size=700x125 on=page.jpg
2026-12-01 10:35:40 UTC  CROP  P27 P27_c13.jpg scan_box=880,2016,1184,2127 size=700x256 on=page.jpg
2026-12-01 10:36:34 UTC  READINGS  places=27 letters=45 seen_sha256=7757d04373d4f3f0a23009f82859c6474dd55b52e4ecf9dbd4873c57dfd051ce
2026-12-01 10:38:01 UTC  CROP  P12 P12_c03.jpg scan_box=938,654,1345,724 size=700x120
2026-12-01 10:38:02 UTC  CROP  P03 P03_c04.jpg scan_box=396,243,516,323 size=700x467
2026-12-01 10:38:02 UTC  CROP  P26 P26_c03.jpg scan_box=792,1637,1259,1698 size=700x91 on=G04
2026-12-01 10:38:03 UTC  CROP  P26 P26_c04.jpg scan_box=345,2062,547,2131 size=700x239 on=page.jpg
2026-12-01 10:38:03 UTC  CROP  P27 P27_c14.jpg scan_box=334,1788,942,1907 size=700x137 on=page.jpg
2026-12-01 10:39:18 UTC  APPLY  places=27 changed=13 page_sha256=78ff49277ef45dafbd6b53f32ef769671092a10f8cfee995b63c67a26a65cdb7 answers_sha256=219a8ecef2e42ebdb5e336046b49808649c2f678371f6a546e843c4e64c773aa unknown_commands=0
2026-12-01 10:39:37 UTC  DONE  all conditions hold
2026-12-01 15:21:28 UTC  DONE  all conditions hold
```
