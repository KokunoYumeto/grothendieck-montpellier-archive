# How the run worked: Q1_43_1_040

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q1_43_1_040

Page: cote 1, scan 40. Written by tools/done.py from out/progress.log, 2026-12-02 09:01:27 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 32 place pictures, 9 `_his` pictures |
| step 2, cut with crop.py | 32 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

32 places listed.

| by choice | places |
|---|---|
| a letter | 16 |
| mine | 3 |
| open | 13 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 1 |
| SKELETON | 6 |
| STROKE | 17 |

| confidence | places |
|---|---|
| high | 18 |
| low | 2 |
| medium | 12 |

Flags (out/flags.tsv): 5.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| changed, without a close-up | 1 |
| kept, on a close-up | 20 |
| kept, without a close-up | 3 |

Changed without a close-up: P34 (none (G06 x0.95)).

## The log

```
2026-12-02 08:25:57 UTC  PLACES  places=32 pictures=7 his=9 placed_by_map=36
2026-12-02 08:26:52 UTC  CROP  P01 P01_c01.jpg scan_box=359,42,656,117 size=700x177
2026-12-02 08:26:52 UTC  CROP  P02 P02_c01.jpg scan_box=744,52,1116,126 size=700x139
2026-12-02 08:26:52 UTC  CROP  P03 P03_c01.jpg scan_box=1176,52,1432,133 size=700x221
2026-12-02 08:26:52 UTC  CROP  P04 P04_c01.jpg scan_box=782,142,1109,215 size=700x156
2026-12-02 08:26:52 UTC  CROP  P05 P05_c01.jpg scan_box=334,173,537,235 size=700x214
2026-12-02 08:26:52 UTC  CROP  P07 P07_c01.jpg scan_box=786,199,1032,267 size=700x193
2026-12-02 08:26:53 UTC  CROP  P10 P10_c01.jpg scan_box=704,269,837,331 size=700x326
2026-12-02 08:26:53 UTC  CROP  P11 P11_c01.jpg scan_box=865,299,1174,384 size=700x193
2026-12-02 08:26:53 UTC  CROP  P12 P12_c01.jpg scan_box=1132,362,1447,435 size=700x162
2026-12-02 08:26:53 UTC  CROP  P14 P14_c01.jpg scan_box=1100,414,1734,487 size=700x81
2026-12-02 08:26:53 UTC  CROP  P16 P16_c01.jpg scan_box=1008,450,1498,534 size=700x120
2026-12-02 08:26:53 UTC  CROP  P17 P17_c01.jpg scan_box=309,468,627,555 size=700x192
2026-12-02 08:26:54 UTC  CROP  P18 P18_c01.jpg scan_box=776,649,1338,741 size=700x115
2026-12-02 08:26:54 UTC  CROP  P18 P18_c02.jpg scan_box=1262,651,1726,835 size=700x278
2026-12-02 08:26:54 UTC  CROP  P19 P19_c01.jpg scan_box=316,857,852,979 size=700x159
2026-12-02 08:26:54 UTC  CROP  P19 P19_c02.jpg scan_box=1072,847,1705,999 size=700x168
2026-12-02 08:26:54 UTC  CROP  P20 P20_c01.jpg scan_box=315,1178,992,1305 size=700x131
2026-12-02 08:26:54 UTC  CROP  P20 P20_c02.jpg scan_box=544,1380,1388,1513 size=700x110
2026-12-02 08:26:54 UTC  CROP  P21 P21_c01.jpg scan_box=424,1533,623,1615 size=700x288
2026-12-02 08:26:55 UTC  CROP  P22 P22_c01.jpg scan_box=1033,1559,1396,1656 size=700x187
2026-12-02 08:26:55 UTC  CROP  P24 P24_c01.jpg scan_box=801,1633,1064,1740 size=700x285
2026-12-02 08:26:55 UTC  CROP  P25 P25_c01.jpg scan_box=1456,1695,1569,1751 size=700x347
2026-12-02 08:26:55 UTC  CROP  P26 P26_c01.jpg scan_box=613,1728,1082,1849 size=700x181
2026-12-02 08:26:55 UTC  CROP  P26 P26_c02.jpg scan_box=1183,1742,1440,1854 size=700x305
2026-12-02 08:26:55 UTC  CROP  P28 P28_c01.jpg scan_box=939,1843,1600,1921 size=700x83
2026-12-02 08:26:56 UTC  CROP  P29 P29_c01.jpg scan_box=1280,1900,1504,1982 size=700x256
2026-12-02 08:26:56 UTC  CROP  P31 P31_c01.jpg scan_box=1140,2171,1455,2253 size=700x182
2026-12-02 08:26:56 UTC  CROP  P33 P33_c01.jpg scan_box=1088,2321,1210,2423 size=700x585
2026-12-02 08:26:56 UTC  CROP  P36 P36_c01.jpg scan_box=553,2478,678,2528 size=700x280
2026-12-02 08:26:56 UTC  CROP  P37 P37_c01.jpg scan_box=34,312,484,548 size=700x367 on=page.jpg
2026-12-02 08:26:56 UTC  CROP  P38 P38_c01.jpg scan_box=47,526,287,942 size=404x700 on=page.jpg
2026-12-02 08:26:57 UTC  CROP  P39 P39_c01.jpg scan_box=42,925,364,1683 size=297x700 on=page.jpg
2026-12-02 08:28:37 UTC  READINGS  places=32 letters=64 seen_sha256=1de6da48d526376e166e7fe02d457cd191cba8e15de259bb1e1728dcb73a046f
2026-12-02 08:30:10 UTC  CROP  P37 P37_c02.jpg scan_box=69,179,355,373 size=700x475 on=G01
2026-12-02 08:30:11 UTC  CROP  P38 P38_c02.jpg scan_box=76,338,347,584 size=700x635 on=G01
2026-12-02 08:30:11 UTC  CROP  P11 P11_c02.jpg scan_box=1457,313,1696,392 size=700x231
2026-12-02 08:30:11 UTC  CROP  P39 P39_c02.jpg scan_box=269,908,424,1563 size=166x700 on=page.jpg
2026-12-02 08:32:23 UTC  APPLY  places=32 changed=9 page_sha256=2fe86f08cfbbdea658c80221f7b1133b3fec9895a36bb1cc8c3dfe217336fb58 answers_sha256=a33b777af1cf427e5a6ac312903d667ecaf647885fd3af0c6f25c0261bbfdd10 unknown_commands=0
2026-12-02 08:32:23 UTC  DONE  all conditions hold
2026-12-02 09:01:27 UTC  DONE  all conditions hold
```
