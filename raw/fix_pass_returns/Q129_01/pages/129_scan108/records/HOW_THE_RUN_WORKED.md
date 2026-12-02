# How the run worked: Q129_01_129_108

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q129_01_129_108

Page: cote 129, scan 108. Written by tools/done.py from out/progress.log, 2026-12-02 09:12:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 34 place pictures, 7 `_his` pictures |
| step 2, cut with crop.py | 36 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

34 places listed.

| by choice | places |
|---|---|
| a letter | 22 |
| mine | 7 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 5 |
| PLAIN | 2 |
| SENSE | 3 |
| SKELETON | 3 |
| STROKE | 13 |

| confidence | places |
|---|---|
| high | 27 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 24 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:41:13 UTC  PLACES  places=34 pictures=4 his=7 placed_by_map=33
2026-12-02 08:42:35 UTC  CROP  P01 P01_c01.jpg scan_box=202,226,489,293 size=700x163
2026-12-02 08:42:35 UTC  CROP  P01 P01_c02.jpg scan_box=615,227,784,302 size=700x311
2026-12-02 08:42:35 UTC  CROP  P02 P02_c01.jpg scan_box=200,306,369,365 size=700x244
2026-12-02 08:42:35 UTC  CROP  P03 P03_c01.jpg scan_box=198,385,288,454 size=700x537
2026-12-02 08:42:35 UTC  CROP  P04 P04_c01.jpg scan_box=222,441,618,536 size=700x168
2026-12-02 08:42:35 UTC  CROP  P05 P05_c01.jpg scan_box=721,432,873,550 size=700x543
2026-12-02 08:42:35 UTC  CROP  P06 P06_c01.jpg scan_box=236,537,582,638 size=700x204
2026-12-02 08:42:36 UTC  CROP  P07 P07_c01.jpg scan_box=144,656,230,761 size=573x700
2026-12-02 08:42:36 UTC  CROP  P08 P08_c01.jpg scan_box=240,641,528,737 size=700x233
2026-12-02 08:42:36 UTC  CROP  P09 P09_c01.jpg scan_box=153,760,275,857 size=700x557
2026-12-02 08:42:36 UTC  CROP  P10 P10_c01.jpg scan_box=280,750,567,846 size=700x234
2026-12-02 08:42:36 UTC  CROP  P11 P11_c01.jpg scan_box=609,731,843,806 size=700x224
2026-12-02 08:42:36 UTC  CROP  P12 P12_c01.jpg scan_box=154,868,234,936 size=700x595
2026-12-02 08:42:36 UTC  CROP  P13 P13_c01.jpg scan_box=276,864,407,933 size=700x369
2026-12-02 08:42:37 UTC  CROP  P14 P14_c01.jpg scan_box=397,838,914,967 size=700x175
2026-12-02 08:42:37 UTC  CROP  P15 P15_c01.jpg scan_box=960,823,1223,891 size=700x181
2026-12-02 08:42:37 UTC  CROP  P16 P16_c01.jpg scan_box=154,977,238,1052 size=700x625
2026-12-02 08:42:37 UTC  CROP  P17 P17_c01.jpg scan_box=753,911,1233,1005 size=700x137
2026-12-02 08:42:37 UTC  CROP  P18 P18_c01.jpg scan_box=156,1076,235,1151 size=700x665
2026-12-02 08:42:37 UTC  CROP  P19 P19_c01.jpg scan_box=281,1046,377,1141 size=700x693
2026-12-02 08:42:38 UTC  CROP  P20 P20_c01.jpg scan_box=172,1159,273,1245 size=700x596
2026-12-02 08:42:38 UTC  CROP  P21 P21_c01.jpg scan_box=297,1173,393,1236 size=700x459
2026-12-02 08:42:38 UTC  CROP  P22 P22_c01.jpg scan_box=174,1260,254,1324 size=700x560
2026-12-02 08:42:38 UTC  CROP  P23 P23_c01.jpg scan_box=379,1376,790,1513 size=700x233
2026-12-02 08:42:38 UTC  CROP  P23 P23_c02.jpg scan_box=792,1377,976,1486 size=700x415
2026-12-02 08:42:38 UTC  CROP  P24 P24_c01.jpg scan_box=714,1507,1330,1662 size=700x176
2026-12-02 08:42:39 UTC  CROP  P25 P25_c01.jpg scan_box=233,1600,593,1791 size=700x371
2026-12-02 08:42:39 UTC  CROP  P27 P27_c01.jpg scan_box=270,1872,554,2085 size=700x525
2026-12-02 08:42:39 UTC  CROP  P28 P28_c01.jpg scan_box=774,1684,1139,1825 size=700x270
2026-12-02 08:42:39 UTC  CROP  P29 P29_c01.jpg scan_box=778,1815,1120,1937 size=700x250
2026-12-02 08:42:39 UTC  CROP  P30 P30_c01.jpg scan_box=1269,1683,1496,1790 size=700x330
2026-12-02 08:42:39 UTC  CROP  P31 P31_c01.jpg scan_box=709,1945,923,2066 size=700x396
2026-12-02 08:42:39 UTC  CROP  P32 P32_c01.jpg scan_box=992,1943,1191,2083 size=700x492
2026-12-02 08:42:40 UTC  CROP  P33 P33_c01.jpg scan_box=694,2045,882,2104 size=700x220
2026-12-02 08:42:40 UTC  CROP  P35 P35_c01.jpg scan_box=395,1773,494,1836 size=700x445 on=G04
2026-12-02 08:42:40 UTC  CROP  P36 P36_c01.jpg scan_box=1349,1575,1516,1667 size=700x386 on=G04
2026-12-02 08:44:19 UTC  READINGS  places=34 letters=66 seen_sha256=dca450b61857f9ad4a88679b232cff44500039a15dbdae21512ffd9c0d27cec2
2026-12-02 08:45:19 UTC  CROP  P31 P31_c02.jpg scan_box=590,1961,704,2042 size=700x497
2026-12-02 08:45:19 UTC  CROP  P36 P36_c02.jpg scan_box=1322,1615,1597,1901 size=673x700 on=page.jpg
2026-12-02 08:45:19 UTC  CROP  P27 P27_c02.jpg scan_box=67,1777,235,1955 size=661x700
2026-12-02 08:45:19 UTC  CROP  P34 P34_c01.jpg scan_box=1105,1321,1653,1446 size=700x160 on=G03
2026-12-02 08:49:12 UTC  APPLY  places=34 changed=10 page_sha256=d4b56bdb36b45a2492010e6f39e1e02ab86592e8647668cc26d7edf50514f5a1 answers_sha256=4ff3be40a9b0d43488123d0177f80423aa9f2d0a8e9e988a97a375fb1b4f6dc0 unknown_commands=0
2026-12-02 08:49:12 UTC  DONE  all conditions hold
2026-12-02 09:12:01 UTC  DONE  all conditions hold
```
