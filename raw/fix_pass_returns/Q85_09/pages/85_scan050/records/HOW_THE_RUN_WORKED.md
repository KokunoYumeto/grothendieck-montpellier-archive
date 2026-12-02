# How the run worked: Q85_09_85_050

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q85_09_85_050

Page: cote 85, scan 50. Written by tools/done.py from out/progress.log, 2026-12-02 12:07:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 33 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 38 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

33 places listed.

| by choice | places |
|---|---|
| a letter | 18 |
| mine | 8 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 10 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 16 |

| confidence | places |
|---|---|
| high | 22 |
| low | 5 |
| medium | 6 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 16 |
| kept, on a close-up | 18 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:43:26 UTC  PLACES  places=33 pictures=8 his=0 placed_by_map=41
2026-12-02 11:46:07 UTC  CROP  P01 P01_c01.jpg scan_box=1325,47,1488,167 size=700x515
2026-12-02 11:46:08 UTC  CROP  P02 P02_c01.jpg scan_box=658,127,883,224 size=700x302
2026-12-02 11:46:08 UTC  CROP  P03 P03_c01.jpg scan_box=1226,167,1427,235 size=700x237
2026-12-02 11:46:08 UTC  CROP  P04 P04_c01.jpg scan_box=290,232,433,292 size=700x294
2026-12-02 11:46:08 UTC  CROP  P06 P06_c01.jpg scan_box=293,292,402,340 size=700x308
2026-12-02 11:46:08 UTC  CROP  P07 P07_c01.jpg scan_box=446,275,765,360 size=700x187
2026-12-02 11:46:09 UTC  CROP  P08 P08_c01.jpg scan_box=735,334,955,402 size=700x216
2026-12-02 11:46:09 UTC  CROP  P09 P09_c01.jpg scan_box=851,336,975,401 size=700x367
2026-12-02 11:46:09 UTC  CROP  P10 P10_c01.jpg scan_box=356,398,700,467 size=700x140
2026-12-02 11:46:09 UTC  CROP  P11 P11_c01.jpg scan_box=743,401,940,471 size=700x249
2026-12-02 11:46:09 UTC  CROP  P13 P13_c01.jpg scan_box=836,565,1090,627 size=700x171
2026-12-02 11:46:10 UTC  CROP  P16 P16_c01.jpg scan_box=327,768,391,841 size=614x700
2026-12-02 11:46:10 UTC  CROP  P16 P16_c02.jpg scan_box=693,753,945,826 size=700x203
2026-12-02 11:46:10 UTC  CROP  P17 P17_c01.jpg scan_box=1045,828,1127,889 size=700x521
2026-12-02 11:46:10 UTC  CROP  P18 P18_c01.jpg scan_box=1333,826,1417,888 size=700x517
2026-12-02 11:46:10 UTC  CROP  P19 P19_c01.jpg scan_box=1466,903,1682,1010 size=700x347
2026-12-02 11:46:11 UTC  CROP  P20 P20_c01.jpg scan_box=815,1013,1019,1097 size=700x288
2026-12-02 11:46:11 UTC  CROP  P21 P21_c01.jpg scan_box=305,1124,471,1202 size=700x329
2026-12-02 11:46:11 UTC  CROP  P23 P23_c01.jpg scan_box=439,1299,814,1367 size=700x127
2026-12-02 11:46:11 UTC  CROP  P25 P25_c01.jpg scan_box=1444,1286,1601,1374 size=700x392
2026-12-02 11:47:12 UTC  CROP  P27 P27_c01.jpg scan_box=302,1666,503,1747 size=700x282 on=M01
2026-12-02 11:47:12 UTC  CROP  P28 P28_c01.jpg scan_box=900,1599,1199,1677 size=700x183
2026-12-02 11:47:12 UTC  CROP  P29 P29_c01.jpg scan_box=564,1646,722,1732 size=700x381
2026-12-02 11:47:13 UTC  CROP  P30 P30_c01.jpg scan_box=1436,1645,1583,1709 size=700x305
2026-12-02 11:47:13 UTC  CROP  P30 P30_c02.jpg scan_box=297,1731,584,1809 size=700x190 on=M01
2026-12-02 11:47:13 UTC  CROP  P31 P31_c01.jpg scan_box=272,1744,905,1896 size=700x168 on=page.jpg
2026-12-02 11:47:13 UTC  CROP  P32 P32_c01.jpg scan_box=597,1873,1145,1931 size=700x74 on=G06
2026-12-02 11:47:13 UTC  CROP  P33 P33_c01.jpg scan_box=409,1935,709,2022 size=700x203
2026-12-02 11:47:14 UTC  CROP  P33 P33_c02.jpg scan_box=716,1936,1124,2070 size=700x230
2026-12-02 11:47:14 UTC  CROP  P34 P34_c01.jpg scan_box=1284,2012,1369,2064 size=700x428 on=G06
2026-12-02 11:47:14 UTC  CROP  P35 P35_c01.jpg scan_box=1315,2049,1671,2143 size=700x185
2026-12-02 11:47:14 UTC  CROP  P36 P36_c01.jpg scan_box=339,2040,658,2105 size=700x143
2026-12-02 11:47:14 UTC  CROP  P37 P37_c01.jpg scan_box=826,2055,928,2097 size=700x288
2026-12-02 11:47:15 UTC  CROP  P38 P38_c01.jpg scan_box=338,2124,459,2186 size=700x359
2026-12-02 11:47:15 UTC  CROP  P39 P39_c01.jpg scan_box=560,2090,1148,2181 size=700x108
2026-12-02 11:47:15 UTC  CROP  P41 P41_c01.jpg scan_box=1190,2125,1670,2318 size=700x281
2026-12-02 11:47:15 UTC  CROP  P43 P43_c01.jpg scan_box=0,1416,368,1804 size=664x700 on=page.jpg
2026-12-02 11:47:15 UTC  CROP  P43 P43_c02.jpg scan_box=4,1764,336,2184 size=553x700 on=page.jpg
2026-12-02 11:49:33 UTC  READINGS  places=33 letters=66 seen_sha256=44a0cab1118a68475475da4ac70d06e859d67f1836b96d377ebb99028943b6b9
2026-12-02 11:52:25 UTC  CROP  P27 P27_c02.jpg scan_box=382,1670,489,1739 size=700x451 on=M01
2026-12-02 11:52:26 UTC  CROP  P33 P33_c03.jpg scan_box=929,1984,1064,2070 size=700x446
2026-12-02 11:52:26 UTC  CROP  X01 X01_c01.jpg scan_box=1361,2073,1441,2135 size=700x542 on=G06
2026-12-02 11:57:15 UTC  APPLY  places=33 changed=16 page_sha256=ab9c1d18bf57d052096a9e37cf3b51ab32903589aa4e307e91eeb687b51d3511 answers_sha256=5de2a7d22979f9a2134623086ca180c3ddd319765c1047835b111c2282fbf8d2 unknown_commands=0
2026-12-02 11:57:15 UTC  DONE  all conditions hold
2026-12-02 12:07:20 UTC  DONE  all conditions hold
```
