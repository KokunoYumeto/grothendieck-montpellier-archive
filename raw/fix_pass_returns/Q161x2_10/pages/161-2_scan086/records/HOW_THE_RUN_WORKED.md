# How the run worked: Q161x2_10_161-2_086

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x2_10_161-2_086

Page: cote 161-2, scan 86. Written by tools/done.py from out/progress.log, 2026-12-02 09:03:37 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 34 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 33 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

34 places listed.

| by choice | places |
|---|---|
| a letter | 18 |
| mine | 7 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 8 |
| PLAIN | 1 |
| SENSE | 3 |
| SKELETON | 4 |
| STROKE | 18 |

| confidence | places |
|---|---|
| high | 25 |
| low | 8 |
| medium | 1 |

Flags (out/flags.tsv): 6.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 21 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:10:47 UTC  PLACES  places=34 pictures=6 his=0 placed_by_map=50
2026-12-02 08:13:04 UTC  CROP  P03 P03_c01.jpg scan_box=1077,170,1295,250 size=700x257
2026-12-02 08:13:04 UTC  CROP  P04 P04_c01.jpg scan_box=1117,232,1296,320 size=700x344
2026-12-02 08:13:05 UTC  CROP  P05 P05_c01.jpg scan_box=313,301,489,377 size=700x302
2026-12-02 08:13:05 UTC  CROP  P06 P06_c01.jpg scan_box=826,320,909,364 size=700x371
2026-12-02 08:13:05 UTC  CROP  P07 P07_c01.jpg scan_box=1444,291,1532,346 size=700x438
2026-12-02 08:13:05 UTC  CROP  P08 P08_c01.jpg scan_box=673,352,965,415 size=700x151
2026-12-02 08:13:05 UTC  CROP  P09 P09_c01.jpg scan_box=565,443,1020,623 size=700x277
2026-12-02 08:13:05 UTC  CROP  P10 P10_c01.jpg scan_box=181,616,266,712 size=620x700
2026-12-02 08:13:05 UTC  CROP  P11 P11_c01.jpg scan_box=787,609,1159,712 size=700x194
2026-12-02 08:13:06 UTC  CROP  P12 P12_c01.jpg scan_box=1161,627,1659,725 size=700x138
2026-12-02 08:13:06 UTC  CROP  P14 P14_c01.jpg scan_box=1084,720,1295,784 size=700x212
2026-12-02 08:13:06 UTC  CROP  P16 P16_c01.jpg scan_box=471,781,626,830 size=700x221
2026-12-02 08:13:06 UTC  CROP  P17 P17_c01.jpg scan_box=1388,770,1547,826 size=700x247
2026-12-02 08:13:06 UTC  CROP  P18 P18_c01.jpg scan_box=289,828,806,894 size=700x89
2026-12-02 08:13:06 UTC  CROP  P19 P19_c01.jpg scan_box=745,850,815,915 size=700x650
2026-12-02 08:13:06 UTC  CROP  P22 P22_c01.jpg scan_box=509,913,749,991 size=700x228
2026-12-02 08:13:07 UTC  CROP  P23 P23_c01.jpg scan_box=313,997,571,1072 size=700x203
2026-12-02 08:13:07 UTC  CROP  P26 P26_c01.jpg scan_box=1194,1049,1331,1117 size=700x347
2026-12-02 08:13:07 UTC  CROP  P27 P27_c01.jpg scan_box=1423,1062,1493,1114 size=700x520
2026-12-02 08:13:07 UTC  CROP  P28 P28_c01.jpg scan_box=1507,1053,1612,1128 size=700x500
2026-12-02 08:13:07 UTC  CROP  P29 P29_c01.jpg scan_box=659,1115,902,1198 size=700x239
2026-12-02 08:13:07 UTC  CROP  P30 P30_c01.jpg scan_box=1221,1114,1418,1194 size=700x284
2026-12-02 08:13:08 UTC  CROP  P31 P31_c01.jpg scan_box=443,1192,712,1266 size=700x193
2026-12-02 08:13:08 UTC  CROP  P32 P32_c01.jpg scan_box=219,1415,332,1513 size=700x607
2026-12-02 08:13:08 UTC  CROP  P33 P33_c01.jpg scan_box=773,1386,1294,1463 size=700x103
2026-12-02 08:13:08 UTC  CROP  P35 P35_c01.jpg scan_box=1019,1392,1299,1503 size=700x278
2026-12-02 08:13:08 UTC  CROP  P36 P36_c01.jpg scan_box=1314,1397,1628,1488 size=700x203
2026-12-02 08:13:08 UTC  CROP  P39 P39_c01.jpg scan_box=836,1547,1101,1638 size=700x240
2026-12-02 08:13:08 UTC  CROP  P41 P41_c01.jpg scan_box=822,1674,937,1734 size=700x365
2026-12-02 08:13:09 UTC  CROP  P47 P47_c01.jpg scan_box=556,1878,707,1949 size=700x329
2026-12-02 08:13:09 UTC  CROP  P48 P48_c01.jpg scan_box=1482,1891,1578,1941 size=700x365
2026-12-02 08:13:09 UTC  CROP  P49 P49_c01.jpg scan_box=320,1948,567,2022 size=700x210
2026-12-02 08:13:09 UTC  CROP  P52 P52_c01.jpg scan_box=45,1203,245,1407 size=686x700 on=G04
2026-12-02 08:14:51 UTC  READINGS  places=34 letters=68 seen_sha256=1fd395a486e4169e1ff0d6707e9983a3c901e5318279e76997777412c568c9e2
2026-12-02 08:17:02 UTC  CROP  P15 P15_c01.jpg scan_box=1413,718,1676,784 size=700x176 on=G03
2026-12-02 08:17:02 UTC  CROP  P39 P39_c02.jpg scan_box=1179,1538,1520,1608 size=700x144
2026-12-02 08:17:02 UTC  CROP  X01 X01_c01.jpg scan_box=1133,1819,1487,1867 size=700x95 on=G06
2026-12-02 08:18:41 UTC  CROP  P11 P11_c02.jpg scan_box=960,611,1135,675 size=700x256
2026-12-02 08:18:41 UTC  CROP  P30 P30_c02.jpg scan_box=1359,1109,1455,1182 size=700x532
2026-12-02 08:20:30 UTC  APPLY  places=34 changed=13 page_sha256=c9812be4e6563509e2fd079abca71800db6897cc3783a0a2e12a4accb3bc0730 answers_sha256=e20b2ddf3ca6a024d4e2dee4352c1dbce10d787c8587438252067b6453e8bf1b unknown_commands=0
2026-12-02 08:20:30 UTC  DONE  all conditions hold
2026-12-02 09:03:37 UTC  DONE  all conditions hold
```
