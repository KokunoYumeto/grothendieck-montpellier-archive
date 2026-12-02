# How the run worked: Q80_02_80_010

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q80_02_80_010

Page: cote 80, scan 10. Written by tools/done.py from out/progress.log, 2026-12-02 09:51:44 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 57 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 55 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

57 places listed.

| by choice | places |
|---|---|
| a letter | 47 |
| mine | 5 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| PLAIN | 8 |
| STROKE | 43 |

| confidence | places |
|---|---|
| high | 49 |
| low | 4 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 50 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:13:39 UTC  PLACES  places=57 pictures=1 his=0 placed_by_map=0
2026-12-02 09:15:33 UTC  CROP  P03 P03_c01.jpg scan_box=852,39,972,124 size=700x496 on=page.jpg
2026-12-02 09:15:33 UTC  CROP  P04 P04_c01.jpg scan_box=314,151,406,235 size=700x639 on=page.jpg
2026-12-02 09:15:34 UTC  CROP  P06 P06_c01.jpg scan_box=1163,59,1263,151 size=700x644 on=page.jpg
2026-12-02 09:15:34 UTC  CROP  P08 P08_c01.jpg scan_box=1406,187,1506,283 size=700x672 on=page.jpg
2026-12-02 09:15:34 UTC  CROP  P09 P09_c01.jpg scan_box=1406,274,1526,351 size=700x449 on=page.jpg
2026-12-02 09:15:34 UTC  CROP  P10 P10_c01.jpg scan_box=1517,458,1641,550 size=700x519 on=page.jpg
2026-12-02 09:15:34 UTC  CROP  P11 P11_c01.jpg scan_box=1493,788,1637,881 size=700x452 on=page.jpg
2026-12-02 09:15:34 UTC  CROP  P13 P13_c01.jpg scan_box=1418,1051,1526,1148 size=700x629 on=page.jpg
2026-12-02 09:15:34 UTC  CROP  P14 P14_c01.jpg scan_box=1179,1326,1287,1442 size=652x700 on=page.jpg
2026-12-02 09:15:35 UTC  CROP  P15 P15_c01.jpg scan_box=824,1522,924,1622 size=700x700 on=page.jpg
2026-12-02 09:15:35 UTC  CROP  P17 P17_c01.jpg scan_box=701,1558,801,1658 size=700x700 on=page.jpg
2026-12-02 09:15:35 UTC  CROP  P18 P18_c01.jpg scan_box=390,1446,502,1558 size=700x700 on=page.jpg
2026-12-02 09:15:35 UTC  CROP  P19 P19_c01.jpg scan_box=175,1163,299,1267 size=700x587 on=page.jpg
2026-12-02 09:15:35 UTC  CROP  P21 P21_c01.jpg scan_box=87,896,191,992 size=700x646 on=page.jpg
2026-12-02 09:15:35 UTC  CROP  P22 P22_c01.jpg scan_box=23,685,139,781 size=700x579 on=page.jpg
2026-12-02 09:15:36 UTC  CROP  P23 P23_c01.jpg scan_box=91,450,207,542 size=700x555 on=page.jpg
2026-12-02 09:15:36 UTC  CROP  P24 P24_c01.jpg scan_box=127,370,231,446 size=700x512 on=page.jpg
2026-12-02 09:15:36 UTC  CROP  P25 P25_c01.jpg scan_box=936,143,1036,231 size=700x616 on=page.jpg
2026-12-02 09:15:36 UTC  CROP  P26 P26_c01.jpg scan_box=1055,302,1159,394 size=700x619 on=page.jpg
2026-12-02 09:15:36 UTC  CROP  P27 P27_c01.jpg scan_box=1533,175,1637,259 size=700x565 on=page.jpg
2026-12-02 09:15:36 UTC  CROP  P28 P28_c01.jpg scan_box=1179,1075,1287,1183 size=700x700 on=page.jpg
2026-12-02 09:15:37 UTC  CROP  P29 P29_c01.jpg scan_box=880,1151,984,1251 size=700x673 on=page.jpg
2026-12-02 09:15:37 UTC  CROP  P30 P30_c01.jpg scan_box=752,1534,837,1626 size=647x700 on=page.jpg
2026-12-02 09:15:37 UTC  CROP  P31 P31_c01.jpg scan_box=175,765,279,865 size=700x673 on=page.jpg
2026-12-02 09:15:37 UTC  CROP  P32 P32_c01.jpg scan_box=242,585,355,685 size=700x619 on=page.jpg
2026-12-02 09:15:37 UTC  CROP  P33 P33_c01.jpg scan_box=39,370,127,458 size=700x700 on=page.jpg
2026-12-02 09:16:27 UTC  CROP  P02 P02_c01.jpg scan_box=541,71,629,155 size=700x668 on=page.jpg
2026-12-02 09:16:27 UTC  CROP  P36 P36_c01.jpg scan_box=1171,410,1259,502 size=670x700 on=page.jpg
2026-12-02 09:16:27 UTC  CROP  P37 P37_c01.jpg scan_box=258,494,323,570 size=599x700 on=page.jpg
2026-12-02 09:16:27 UTC  CROP  P38 P38_c01.jpg scan_box=760,1151,837,1255 size=518x700 on=page.jpg
2026-12-02 09:16:27 UTC  CROP  P48 P48_c01.jpg scan_box=625,545,932,817 size=700x620 on=page.jpg
2026-12-02 09:16:28 UTC  CROP  P51 P51_c01.jpg scan_box=589,1701,677,1789 size=700x700 on=page.jpg
2026-12-02 09:16:28 UTC  CROP  P52 P52_c01.jpg scan_box=505,1825,601,1913 size=700x642 on=page.jpg
2026-12-02 09:16:28 UTC  CROP  P53 P53_c01.jpg scan_box=410,1693,502,1781 size=700x670 on=page.jpg
2026-12-02 09:16:28 UTC  CROP  P54 P54_c01.jpg scan_box=1254,1733,1665,1909 size=700x300 on=page.jpg
2026-12-02 09:16:28 UTC  CROP  P55 P55_c01.jpg scan_box=1043,1741,1203,1909 size=667x700 on=page.jpg
2026-12-02 09:16:28 UTC  CROP  P56 P56_c01.jpg scan_box=195,1904,303,1996 size=700x596 on=page.jpg
2026-12-02 09:16:28 UTC  CROP  P57 P57_c01.jpg scan_box=366,1984,466,2088 size=673x700 on=page.jpg
2026-12-02 09:16:29 UTC  CROP  P58 P58_c01.jpg scan_box=191,2080,287,2180 size=672x700 on=page.jpg
2026-12-02 09:16:29 UTC  CROP  P59 P59_c01.jpg scan_box=223,1956,390,2136 size=649x700 on=page.jpg
2026-12-02 09:17:34 UTC  CROP  P34 P34_c01.jpg scan_box=828,422,892,478 size=700x612 on=page.jpg
2026-12-02 09:17:34 UTC  CROP  P39 P39_c01.jpg scan_box=820,549,876,610 size=643x700 on=page.jpg
2026-12-02 09:17:35 UTC  CROP  P40 P40_c01.jpg scan_box=928,820,1000,885 size=700x632 on=page.jpg
2026-12-02 09:17:35 UTC  CROP  P41 P41_c01.jpg scan_box=796,777,860,837 size=700x656 on=page.jpg
2026-12-02 09:17:35 UTC  CROP  P43 P43_c01.jpg scan_box=748,757,813,809 size=700x560 on=page.jpg
2026-12-02 09:17:35 UTC  CROP  P44 P44_c01.jpg scan_box=661,717,852,765 size=700x176 on=page.jpg
2026-12-02 09:17:35 UTC  CROP  P45 P45_c01.jpg scan_box=609,677,685,729 size=700x479 on=page.jpg
2026-12-02 09:17:35 UTC  CROP  P46 P46_c01.jpg scan_box=824,633,880,681 size=700x600 on=page.jpg
2026-12-02 09:17:35 UTC  CROP  P47 P47_c01.jpg scan_box=661,625,705,681 size=550x700 on=page.jpg
2026-12-02 09:17:36 UTC  CROP  P49 P49_c01.jpg scan_box=720,693,773,737 size=700x581 on=page.jpg
2026-12-02 09:17:36 UTC  CROP  P50 P50_c01.jpg scan_box=717,645,773,693 size=700x600 on=page.jpg
2026-12-02 09:17:36 UTC  CROP  P60 P60_c01.jpg scan_box=306,2040,351,2076 size=700x560 on=page.jpg
2026-12-02 09:17:36 UTC  CROP  P61 P61_c01.jpg scan_box=258,2040,295,2088 size=540x700 on=page.jpg
2026-12-02 09:18:27 UTC  CROP  P44 P44_c02.jpg scan_box=485,705,550,773 size=669x700 on=page.jpg
2026-12-02 09:18:27 UTC  CROP  P48 P48_c02.jpg scan_box=764,661,813,733 size=476x700 on=page.jpg
2026-12-02 09:19:27 UTC  READINGS  places=57 letters=114 seen_sha256=3efe5cdc573de7fef131622e3f10a8c6e99f766923dd82bd493eabd489caeb7b
2026-12-02 09:21:07 UTC  CROP  P59 P59_c02.jpg scan_box=290,2012,327,2056 size=589x700 on=page.jpg
2026-12-02 09:21:07 UTC  CROP  X01 X01_c01.jpg scan_box=402,1657,693,1913 size=700x616 on=page.jpg
2026-12-02 09:21:07 UTC  CROP  X02 X02_c01.jpg scan_box=1055,1737,1251,1901 size=700x586 on=page.jpg
2026-12-02 09:25:06 UTC  APPLY  places=57 changed=8 page_sha256=823f525d0d548829015aa326e3db28e2f2fc6d009c00f523ade2a09bc519d5a4 answers_sha256=d502630442dfbc115c44944ba38f2041c29113335665ceba4dd5a3341a8dd679 unknown_commands=0
2026-12-02 09:25:06 UTC  DONE  all conditions hold
2026-12-02 09:51:44 UTC  DONE  all conditions hold
```
