# How the run worked: Q51_01_51_007

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q51_01_51_007

Page: cote 51, scan 7. Written by tools/done.py from out/progress.log, 2026-12-02 11:56:22 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 9 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 14 |
| medium | 7 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| changed, without a close-up | 2 |
| kept, on a close-up | 9 |

Changed without a close-up: P09 (none (G02 x0.80)), P26 (none (G04 x1.00)).

## The log

```
2026-12-02 11:42:43 UTC  PLACES  places=21 pictures=6 his=0 placed_by_map=35
2026-12-02 11:44:43 UTC  CROP  P02 P02_c01.jpg scan_box=684,234,1050,376 size=700x272
2026-12-02 11:44:43 UTC  CROP  P03 P03_c01.jpg scan_box=309,348,501,439 size=700x332
2026-12-02 11:44:43 UTC  CROP  P04 P04_c01.jpg scan_box=646,572,1288,670 size=700x107
2026-12-02 11:44:43 UTC  CROP  P06 P06_c01.jpg scan_box=1005,689,1119,770 size=700x497
2026-12-02 11:44:44 UTC  CROP  P10 P10_c01.jpg scan_box=299,1045,601,1163 size=700x274
2026-12-02 11:44:44 UTC  CROP  P12 P12_c01.jpg scan_box=1026,1043,1512,1143 size=700x144
2026-12-02 11:44:44 UTC  CROP  P13 P13_c01.jpg scan_box=911,1153,1386,1290 size=700x202
2026-12-02 11:44:44 UTC  CROP  P14 P14_c01.jpg scan_box=323,1315,1060,1425 size=700x104
2026-12-02 11:44:44 UTC  CROP  P20 P20_c01.jpg scan_box=633,1497,855,1609 size=700x353
2026-12-02 11:44:45 UTC  CROP  P20 P20_c02.jpg scan_box=1148,1496,1382,1610 size=700x341
2026-12-02 11:44:45 UTC  CROP  P21 P21_c01.jpg scan_box=659,1612,1143,1706 size=700x136
2026-12-02 11:44:45 UTC  CROP  P22 P22_c01.jpg scan_box=1221,1627,1429,1706 size=700x266
2026-12-02 11:44:45 UTC  CROP  P24 P24_c01.jpg scan_box=389,1809,828,1892 size=700x132
2026-12-02 11:44:45 UTC  CROP  P27 P27_c01.jpg scan_box=840,1923,1140,1989 size=700x154
2026-12-02 11:44:45 UTC  CROP  P28 P28_c01.jpg scan_box=1248,1883,1322,1969 size=602x700
2026-12-02 11:44:46 UTC  CROP  P29 P29_c01.jpg scan_box=1451,1937,1497,1981 size=700x670
2026-12-02 11:44:46 UTC  CROP  P30 P30_c01.jpg scan_box=1405,1879,1587,1978 size=700x381
2026-12-02 11:44:46 UTC  CROP  P31 P31_c01.jpg scan_box=542,1948,989,2044 size=700x150
2026-12-02 11:44:46 UTC  CROP  P32 P32_c01.jpg scan_box=836,1986,936,2049 size=700x441
2026-12-02 11:44:46 UTC  CROP  P33 P33_c01.jpg scan_box=1169,1982,1283,2047 size=700x399
2026-12-02 11:44:47 UTC  CROP  P35 P35_c01.jpg scan_box=250,2084,839,2137 size=700x63
2026-12-02 11:44:47 UTC  CROP  P36 P36_c01.jpg scan_box=36,287,286,508 size=700x619 on=G01
2026-12-02 11:47:42 UTC  READINGS  places=21 letters=41 seen_sha256=c52a328deb2fe45a781a91930dd1368dbfe6d34e6ff108a5d1de5e73650b78f8
2026-12-02 11:51:33 UTC  CROP  P35 P35_c02.jpg scan_box=1332,2037,1628,2101 size=700x151
2026-12-02 11:55:07 UTC  APPLY  places=21 changed=14 page_sha256=917c8dc512c29799f9807f2ed87872570a682777153f0a16912cc0f5abcc2dc0 answers_sha256=4d7861621eeb565252be586e25ea961866a8a42d61d7780f0ec0ff5332af5bd2 unknown_commands=0
2026-12-02 11:55:07 UTC  DONE  all conditions hold
2026-12-02 11:56:22 UTC  DONE  all conditions hold
```
