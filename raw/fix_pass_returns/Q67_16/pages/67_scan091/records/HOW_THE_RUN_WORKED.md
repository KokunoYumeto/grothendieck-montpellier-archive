# How the run worked: Q67_16_67_091

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q67_16_67_091

Page: cote 67, scan 91. Written by tools/done.py from out/progress.log, 2026-12-03 08:44:33 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 30 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 36 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

30 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 7 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 9 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 14 |

| confidence | places |
|---|---|
| high | 19 |
| low | 3 |
| medium | 8 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 15 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:36:27 UTC  PLACES  places=30 pictures=6 his=0 placed_by_map=41
2026-12-03 08:37:25 UTC  CROP  P01 P01_c01.jpg scan_box=179,169,568,242 size=700x131
2026-12-03 08:37:25 UTC  CROP  P02 P02_c01.jpg scan_box=597,285,939,370 size=700x174
2026-12-03 08:37:25 UTC  CROP  P03 P03_c01.jpg scan_box=1039,285,1205,421 size=700x573
2026-12-03 08:37:26 UTC  CROP  P04 P04_c01.jpg scan_box=266,417,532,502 size=700x224
2026-12-03 08:37:26 UTC  CROP  P05 P05_c01.jpg scan_box=209,570,392,663 size=700x356
2026-12-03 08:37:26 UTC  CROP  P06 P06_c01.jpg scan_box=953,516,1133,629 size=700x439
2026-12-03 08:37:26 UTC  CROP  P07 P07_c01.jpg scan_box=1208,573,1302,643 size=700x521
2026-12-03 08:37:26 UTC  CROP  P08 P08_c01.jpg scan_box=659,635,774,724 size=700x542
2026-12-03 08:37:26 UTC  CROP  P11 P11_c01.jpg scan_box=634,801,1062,898 size=700x159
2026-12-03 08:37:27 UTC  CROP  P12 P12_c01.jpg scan_box=914,924,1157,1035 size=700x320
2026-12-03 08:37:27 UTC  CROP  P15 P15_c01.jpg scan_box=560,1145,898,1300 size=700x321
2026-12-03 08:37:27 UTC  CROP  P17 P17_c01.jpg scan_box=586,1397,1068,1507 size=700x160
2026-12-03 08:37:27 UTC  CROP  P17 P17_c02.jpg scan_box=1499,1400,1903,1559 size=700x275
2026-12-03 08:37:27 UTC  CROP  P18 P18_c01.jpg scan_box=534,1563,893,1733 size=700x331
2026-12-03 08:37:27 UTC  CROP  P19 P19_c01.jpg scan_box=446,1777,1114,1880 size=700x108
2026-12-03 08:37:27 UTC  CROP  P21 P21_c01.jpg scan_box=707,2081,1299,2290 size=700x247
2026-12-03 08:37:28 UTC  CROP  P21 P21_c02.jpg scan_box=1288,2078,1640,2299 size=700x439
2026-12-03 08:37:28 UTC  CROP  P22 P22_c01.jpg scan_box=520,2326,713,2422 size=700x348
2026-12-03 08:37:28 UTC  CROP  P24 P24_c01.jpg scan_box=1444,2393,1591,2489 size=700x457
2026-12-03 08:37:28 UTC  CROP  P25 P25_c01.jpg scan_box=1679,2412,1890,2488 size=700x252
2026-12-03 08:37:28 UTC  CROP  P27 P27_c01.jpg scan_box=232,2550,332,2615 size=700x455
2026-12-03 08:37:28 UTC  CROP  P28 P28_c01.jpg scan_box=396,2507,767,2614 size=700x202
2026-12-03 08:37:28 UTC  CROP  P30 P30_c01.jpg scan_box=1441,2504,1624,2584 size=700x306
2026-12-03 08:37:29 UTC  CROP  P32 P32_c01.jpg scan_box=1143,2658,1510,2778 size=700x229
2026-12-03 08:37:29 UTC  CROP  P33 P33_c01.jpg scan_box=1418,2718,1560,2817 size=700x488
2026-12-03 08:37:29 UTC  CROP  P34 P34_c01.jpg scan_box=1548,2691,1812,2791 size=700x265
2026-12-03 08:37:29 UTC  CROP  P35 P35_c01.jpg scan_box=1801,2675,1998,2775 size=700x355
2026-12-03 08:37:29 UTC  CROP  P36 P36_c01.jpg scan_box=228,2815,372,2881 size=700x321
2026-12-03 08:37:29 UTC  CROP  P38 P38_c01.jpg scan_box=925,2762,1563,2857 size=700x104
2026-12-03 08:37:29 UTC  CROP  P39 P39_c01.jpg scan_box=1430,2833,1614,2935 size=700x388
2026-12-03 08:37:30 UTC  CROP  P40 P40_c01.jpg scan_box=1618,2833,1799,2930 size=700x375
2026-12-03 08:37:30 UTC  CROP  P41 P41_c01.jpg scan_box=1918,2823,2075,2914 size=700x406
2026-12-03 08:38:22 UTC  CROP  P15 P15_c02.jpg scan_box=748,1234,877,1304 size=700x380
2026-12-03 08:38:22 UTC  CROP  P18 P18_c02.jpg scan_box=798,1545,876,1644 size=552x700
2026-12-03 08:38:22 UTC  CROP  P21 P21_c03.jpg scan_box=979,2209,1239,2304 size=700x256
2026-12-03 08:38:22 UTC  CROP  X01 X01_c01.jpg scan_box=1661,2090,2179,2227 size=700x185 on=G05
2026-12-03 08:39:59 UTC  READINGS  places=30 letters=59 seen_sha256=f2899eb715b0012ee0686f9b559519a4e9ee73b2a7074d914a88dfb2eabf9f27
2026-12-03 08:44:33 UTC  APPLY  places=30 changed=15 page_sha256=a7622c29f215c1ae9b3548934c7226e94437c21815c8ce42e56b1885f6065168 answers_sha256=00003397882bb97bf415443ecc78a1ae714de153cc71edfae0c4d30b0115372c unknown_commands=0
2026-12-03 08:44:33 UTC  DONE  all conditions hold
```
