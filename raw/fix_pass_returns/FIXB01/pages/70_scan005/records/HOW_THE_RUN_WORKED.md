# How the run worked: FIXB01_70_005

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXB01_70_005

Page: cote 70, scan 5. Written by tools/done.py from out/progress.log, 2026-12-01 11:36:38 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 8 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 6 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 3 |
| PLAIN | 4 |
| SKELETON | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 15 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 10:59:19 UTC  PLACES  places=20 pictures=3 his=0 placed_by_map=0
2026-12-01 10:59:39 UTC  CROP  P01 P01_c01.jpg scan_box=565,58,950,151 size=700x169
2026-12-01 10:59:39 UTC  CROP  P01 P01_c02.jpg scan_box=1048,41,1410,157 size=700x224
2026-12-01 10:59:40 UTC  CROP  P02 P02_c01.jpg scan_box=252,177,402,275 size=700x457
2026-12-01 10:59:40 UTC  CROP  P03 P03_c01.jpg scan_box=566,183,753,304 size=700x453
2026-12-01 10:59:41 UTC  CROP  P04 P04_c01.jpg scan_box=1266,290,1358,397 size=602x700
2026-12-01 10:59:42 UTC  CROP  P05 P05_c01.jpg scan_box=553,436,637,527 size=646x700
2026-12-01 10:59:42 UTC  CROP  P06 P06_c01.jpg scan_box=1190,416,1626,525 size=700x175
2026-12-01 10:59:43 UTC  CROP  P07 P07_c01.jpg scan_box=530,547,623,629 size=700x617
2026-12-01 10:59:43 UTC  CROP  P07 P07_c02.jpg scan_box=946,523,1051,626 size=700x687
2026-12-01 10:59:44 UTC  CROP  P08 P08_c01.jpg scan_box=946,624,1126,744 size=700x467
2026-12-01 10:59:44 UTC  CROP  P09 P09_c01.jpg scan_box=1496,830,1663,921 size=700x381
2026-12-01 10:59:45 UTC  CROP  P10 P10_c01.jpg scan_box=299,1042,438,1137 size=700x478
2026-12-01 10:59:45 UTC  CROP  P11 P11_c01.jpg scan_box=863,1058,947,1143 size=692x700
2026-12-01 10:59:46 UTC  CROP  P12 P12_c01.jpg scan_box=563,1190,1035,1295 size=700x156 on=G03
2026-12-01 10:59:46 UTC  CROP  P13 P13_c01.jpg scan_box=1239,1285,1517,1380 size=700x239
2026-12-01 10:59:47 UTC  CROP  P14 P14_c01.jpg scan_box=990,1409,1088,1494 size=700x607
2026-12-01 10:59:47 UTC  CROP  P15 P15_c01.jpg scan_box=695,1557,864,1660 size=700x427
2026-12-01 10:59:48 UTC  CROP  P16 P16_c01.jpg scan_box=1449,1530,1583,1625 size=700x496
2026-12-01 10:59:48 UTC  CROP  P17 P17_c01.jpg scan_box=916,1687,1005,1762 size=700x590
2026-12-01 10:59:49 UTC  CROP  P18 P18_c01.jpg scan_box=1023,1782,1356,1884 size=700x214
2026-12-01 10:59:49 UTC  CROP  P19 P19_c01.jpg scan_box=1017,1880,1636,2104 size=700x253 on=page.jpg
2026-12-01 10:59:49 UTC  CROP  P20 P20_c01.jpg scan_box=622,2152,1636,2340 size=700x130 on=page.jpg
2026-12-01 11:02:29 UTC  CROP  P20 P20_c02.jpg scan_box=961,2224,1397,2352 size=700x206 on=page.jpg
2026-12-01 11:02:30 UTC  CROP  P20 P20_c03.jpg scan_box=1284,2232,1644,2340 size=700x210 on=page.jpg
2026-12-01 11:02:52 UTC  READINGS  places=20 letters=31 seen_sha256=08b4984c257ee2d92e4c548ac15319ed094946ea23628d22b603a3f815b5d77e
2026-12-01 11:03:07 UTC  CROP  P20 P20_c04.jpg scan_box=1189,2176,1640,2280 size=700x161 on=page.jpg
2026-12-01 11:03:07 UTC  CROP  P20 P20_c05.jpg scan_box=1157,2268,1449,2356 size=700x211 on=page.jpg
2026-12-01 11:03:08 UTC  CROP  P02 P02_c02.jpg scan_box=363,178,412,278 size=343x700
2026-12-01 11:03:08 UTC  CROP  P18 P18_c02.jpg scan_box=794,1782,1078,1887 size=700x259
2026-12-01 11:03:09 UTC  CROP  P09 P09_c02.jpg scan_box=1190,824,1664,916 size=700x136
2026-12-01 11:03:09 UTC  CROP  P12 P12_c02.jpg scan_box=865,1190,1042,1278 size=700x348 on=G03
2026-12-01 11:03:24 UTC  CROP  P20 P20_c06.jpg scan_box=941,2236,1213,2312 size=700x196 on=page.jpg
2026-12-01 11:03:25 UTC  CROP  P20 P20_c07.jpg scan_box=985,2288,1465,2348 size=700x88 on=page.jpg
2026-12-01 11:03:57 UTC  APPLY  places=20 changed=8 page_sha256=519a4e71ab0e49de74714ac4309d119d5b50fe3fd7022a9d51e998bf2713f2ef answers_sha256=0daebc860f81db884da545531480adc2f5b40078ff49cb5c29d4b232b4abd53b unknown_commands=0
2026-12-01 11:04:10 UTC  DONE  all conditions hold
2026-12-01 11:36:38 UTC  DONE  all conditions hold
```
