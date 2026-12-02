# How the run worked: Q31_13_31_048

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q31_13_31_048

Page: cote 31, scan 48. Written by tools/done.py from out/progress.log, 2026-12-02 12:58:11 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 26 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 28 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

26 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 6 |
| open | 11 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 4 |
| SKELETON | 5 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 14 |
| low | 6 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 12 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:33:04 UTC  PLACES  places=26 pictures=8 his=0 placed_by_map=34
2026-12-02 12:34:55 UTC  CROP  P02 P02_c01.jpg scan_box=826,130,1042,216 size=700x279
2026-12-02 12:34:55 UTC  CROP  P03 P03_c01.jpg scan_box=1139,151,1401,221 size=700x187
2026-12-02 12:34:56 UTC  CROP  P04 P04_c01.jpg scan_box=652,235,933,299 size=700x159
2026-12-02 12:34:56 UTC  CROP  P06 P06_c01.jpg scan_box=840,498,1150,560 size=700x140
2026-12-02 12:34:56 UTC  CROP  P07 P07_c01.jpg scan_box=820,567,1019,632 size=700x229
2026-12-02 12:34:56 UTC  CROP  P09 P09_c01.jpg scan_box=959,703,1160,814 size=700x387
2026-12-02 12:34:56 UTC  CROP  P11 P11_c01.jpg scan_box=1530,898,1632,978 size=700x549
2026-12-02 12:34:56 UTC  CROP  P12 P12_c01.jpg scan_box=934,1062,1173,1139 size=700x226
2026-12-02 12:34:57 UTC  CROP  P14 P14_c01.jpg scan_box=949,1155,1093,1227 size=700x350
2026-12-02 12:34:57 UTC  CROP  P16 P16_c01.jpg scan_box=407,1270,486,1337 size=700x594
2026-12-02 12:34:57 UTC  CROP  P17 P17_c01.jpg scan_box=1340,1240,1481,1347 size=700x531
2026-12-02 12:34:57 UTC  CROP  P22 P22_c01.jpg scan_box=1191,1533,1390,1625 size=700x324
2026-12-02 12:34:57 UTC  CROP  P23 P23_c01.jpg scan_box=414,1614,507,1674 size=700x452
2026-12-02 12:34:57 UTC  CROP  P24 P24_c01.jpg scan_box=428,1652,728,1736 size=700x196
2026-12-02 12:34:58 UTC  CROP  P26 P26_c01.jpg scan_box=523,1731,800,1828 size=700x245
2026-12-02 12:36:00 UTC  CROP  P24 P24_c02.jpg scan_box=783,1594,989,1661 size=700x228
2026-12-02 12:36:00 UTC  CROP  P26 P26_c02.jpg scan_box=1182,1727,1447,1812 size=700x225
2026-12-02 12:36:00 UTC  CROP  P27 P27_c01.jpg scan_box=1354,1837,1607,1916 size=700x219
2026-12-02 12:36:01 UTC  CROP  P27 P27_c02.jpg scan_box=993,1831,1200,1911 size=700x271
2026-12-02 12:36:01 UTC  CROP  P28 P28_c01.jpg scan_box=429,1932,529,2009 size=700x539
2026-12-02 12:36:01 UTC  CROP  P29 P29_c01.jpg scan_box=654,1926,801,2003 size=700x367
2026-12-02 12:36:02 UTC  CROP  P30 P30_c01.jpg scan_box=803,1934,888,2003 size=700x568
2026-12-02 12:36:02 UTC  CROP  P31 P31_c01.jpg scan_box=1041,1916,1188,1989 size=700x348
2026-12-02 12:36:02 UTC  CROP  P33 P33_c01.jpg scan_box=1294,2006,1391,2069 size=700x455
2026-12-02 12:36:02 UTC  CROP  P34 P34_c01.jpg scan_box=966,2072,1088,2163 size=700x522
2026-12-02 12:36:03 UTC  CROP  P34 P34_c02.jpg scan_box=1097,2069,1339,2146 size=700x223
2026-12-02 12:36:03 UTC  CROP  P36 P36_c01.jpg scan_box=19,705,427,1085 size=700x652 on=page.jpg
2026-12-02 12:36:03 UTC  CROP  P37 P37_c01.jpg scan_box=43,1735,454,2045 size=700x528 on=page.jpg
2026-12-02 12:40:22 UTC  READINGS  places=26 letters=51 seen_sha256=c19816cbc6dabdd118836b3bd808d498d9c4aab53abb9c07a4babdad9f99c062
2026-12-02 12:42:40 UTC  CROP  X01 X01_c01.jpg scan_box=329,153,554,223 size=700x218 on=G01
2026-12-02 12:42:40 UTC  CROP  X02 X02_c01.jpg scan_box=465,404,806,481 size=700x158 on=G02
2026-12-02 12:45:58 UTC  APPLY  places=26 changed=14 page_sha256=d01a18717ec28321ca9c53cb031190862a5e29e05880c4e06d05b76e135df6be answers_sha256=4beae92ac17251497efa2dbba1abfe0d7baf9e9294146119ed981ae0ad67e600 unknown_commands=0
2026-12-02 12:45:59 UTC  DONE  all conditions hold
2026-12-02 12:58:11 UTC  DONE  all conditions hold
```
