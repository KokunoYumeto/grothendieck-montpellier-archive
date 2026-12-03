# How the run worked: Q46_04_46_069

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q46_04_46_069

Page: cote 46, scan 69. Written by tools/done.py from out/progress.log, 2026-12-03 11:56:12 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 26 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 29 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

26 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 13 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 3 |
| PLAIN | 1 |
| SENSE | 2 |
| SKELETON | 9 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 17 |
| low | 2 |
| medium | 7 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 17 |
| kept, on a close-up | 7 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 11:48:09 UTC  PLACES  places=26 pictures=5 his=0 placed_by_map=44
2026-12-03 11:49:48 UTC  CROP  P02 P02_c01.jpg scan_box=145,183,316,256 size=700x299
2026-12-03 11:49:48 UTC  CROP  P04 P04_c01.jpg scan_box=120,277,186,336 size=700x626
2026-12-03 11:49:48 UTC  CROP  P07 P07_c01.jpg scan_box=682,269,965,359 size=700x223
2026-12-03 11:49:49 UTC  CROP  P08 P08_c01.jpg scan_box=408,366,590,432 size=700x254
2026-12-03 11:49:49 UTC  CROP  P10 P10_c01.jpg scan_box=977,432,1065,489 size=700x453
2026-12-03 11:49:49 UTC  CROP  P12 P12_c01.jpg scan_box=1110,427,1363,492 size=700x180
2026-12-03 11:49:49 UTC  CROP  P15 P15_c01.jpg scan_box=464,567,584,620 size=700x309
2026-12-03 11:49:49 UTC  CROP  P17 P17_c01.jpg scan_box=1219,547,1298,620 size=700x647
2026-12-03 11:49:49 UTC  CROP  P18 P18_c01.jpg scan_box=227,632,634,704 size=700x124
2026-12-03 11:49:49 UTC  CROP  P20 P20_c01.jpg scan_box=724,757,1267,831 size=700x95
2026-12-03 11:49:50 UTC  CROP  P27 P27_c01.jpg scan_box=304,1038,969,1114 size=700x80
2026-12-03 11:49:50 UTC  CROP  P28 P28_c01.jpg scan_box=1360,1023,1572,1082 size=700x195
2026-12-03 11:49:50 UTC  CROP  P31 P31_c01.jpg scan_box=992,1071,1663,1152 size=700x85
2026-12-03 11:49:50 UTC  CROP  P33 P33_c01.jpg scan_box=989,1151,1181,1220 size=700x252
2026-12-03 11:50:20 UTC  CROP  P36 P36_c01.jpg scan_box=639,1455,853,1544 size=700x291
2026-12-03 11:50:20 UTC  CROP  P38 P38_c01.jpg scan_box=621,1663,714,1739 size=700x572
2026-12-03 11:50:20 UTC  CROP  P38 P38_c02.jpg scan_box=919,1644,1013,1715 size=700x529
2026-12-03 11:50:20 UTC  CROP  P39 P39_c01.jpg scan_box=740,1826,819,1893 size=700x594
2026-12-03 11:50:20 UTC  CROP  P39 P39_c02.jpg scan_box=1146,1806,1234,1873 size=700x533
2026-12-03 11:50:21 UTC  CROP  P40 P40_c01.jpg scan_box=1168,1920,1332,2004 size=700x359
2026-12-03 11:50:21 UTC  CROP  P41 P41_c01.jpg scan_box=407,1996,609,2081 size=700x295
2026-12-03 11:50:21 UTC  CROP  P43 P43_c01.jpg scan_box=1151,2028,1433,2144 size=700x288
2026-12-03 11:50:21 UTC  CROP  P45 P45_c01.jpg scan_box=1145,84,1647,360 size=700x385
2026-12-03 11:50:21 UTC  CROP  P46 P46_c01.jpg scan_box=45,937,421,1462 size=501x700
2026-12-03 11:50:21 UTC  CROP  P47 P47_c01.jpg scan_box=1237,1190,1670,1420 size=700x372
2026-12-03 11:50:21 UTC  CROP  P19 P19_c01.jpg scan_box=1343,628,1587,700 size=700x207
2026-12-03 11:50:22 UTC  CROP  P08 P08_c02.jpg scan_box=204,377,359,427 size=700x226
2026-12-03 11:51:12 UTC  CROP  P35 P35_c01.jpg scan_box=88,1251,754,1489 size=700x250 on=page.jpg
2026-12-03 11:51:13 UTC  CROP  P47 P47_c02.jpg scan_box=739,1263,1402,1466 size=700x214 on=page.jpg
2026-12-03 11:51:59 UTC  READINGS  places=26 letters=48 seen_sha256=d2e66228cf4e1b86064bba2b8f15338ac96ab7a854baf4b4f74ad3517ba09f3c
2026-12-03 11:53:58 UTC  CROP  P18 P18_c02.jpg scan_box=699,622,923,696 size=700x231
2026-12-03 11:53:59 UTC  CROP  P24 P24_c01.jpg scan_box=920,891,1004,955 size=700x533 on=G03
2026-12-03 11:53:59 UTC  CROP  X01 X01_c01.jpg scan_box=437,1467,614,1550 size=700x328 on=G05
2026-12-03 11:56:12 UTC  APPLY  places=26 changed=17 page_sha256=b229c6fe32d7a9be958fb0e3470fc6249146a481fce77db4fa7184c5affbe872 answers_sha256=2979787b3872c523c4cc93f19a7a52fd3723c9817182ada3ede9c4a5106e36e3 unknown_commands=0
2026-12-03 11:56:12 UTC  DONE  all conditions hold
```
