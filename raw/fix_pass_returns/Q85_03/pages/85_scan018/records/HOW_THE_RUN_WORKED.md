# How the run worked: Q85_03_85_018

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q85_03_85_018

Page: cote 85, scan 18. Written by tools/done.py from out/progress.log, 2026-12-02 08:52:12 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 31 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 31 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

31 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 2 |
| open | 15 |

| decided by | places |
|---|---|
| INK | 14 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 16 |
| low | 5 |
| medium | 10 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 20 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:36:58 UTC  PLACES  places=31 pictures=6 his=0 placed_by_map=40
2026-12-02 08:38:39 UTC  CROP  P01 P01_c01.jpg scan_box=384,77,481,139 size=700x447
2026-12-02 08:38:39 UTC  CROP  P02 P02_c01.jpg scan_box=460,37,589,133 size=700x521
2026-12-02 08:38:40 UTC  CROP  P03 P03_c01.jpg scan_box=720,164,979,256 size=700x249
2026-12-02 08:38:40 UTC  CROP  P04 P04_c01.jpg scan_box=725,244,982,351 size=700x291
2026-12-02 08:38:40 UTC  CROP  P06 P06_c01.jpg scan_box=281,319,617,409 size=700x188
2026-12-02 08:38:40 UTC  CROP  P07 P07_c01.jpg scan_box=950,362,1033,411 size=700x413
2026-12-02 08:38:40 UTC  CROP  P09 P09_c01.jpg scan_box=1375,343,1455,426 size=675x700
2026-12-02 08:38:40 UTC  CROP  P10 P10_c01.jpg scan_box=1255,470,1348,526 size=700x422
2026-12-02 08:38:41 UTC  CROP  P11 P11_c01.jpg scan_box=546,517,918,674 size=700x295
2026-12-02 08:38:41 UTC  CROP  P12 P12_c01.jpg scan_box=390,584,621,695 size=700x336
2026-12-02 08:38:41 UTC  CROP  P13 P13_c01.jpg scan_box=551,645,615,717 size=622x700
2026-12-02 08:38:41 UTC  CROP  P16 P16_c01.jpg scan_box=324,790,813,847 size=700x82
2026-12-02 08:38:41 UTC  CROP  P17 P17_c01.jpg scan_box=689,872,926,962 size=700x266
2026-12-02 08:38:41 UTC  CROP  P18 P18_c01.jpg scan_box=505,985,793,1090 size=700x255
2026-12-02 08:38:42 UTC  CROP  P19 P19_c01.jpg scan_box=827,981,949,1068 size=700x499
2026-12-02 08:38:42 UTC  CROP  P20 P20_c01.jpg scan_box=973,992,1109,1082 size=700x463
2026-12-02 08:38:42 UTC  CROP  P21 P21_c01.jpg scan_box=1306,1012,1504,1064 size=700x184
2026-12-02 08:38:42 UTC  CROP  P22 P22_c01.jpg scan_box=275,1048,880,1111 size=700x73
2026-12-02 08:38:42 UTC  CROP  P24 P24_c01.jpg scan_box=297,1198,466,1275 size=700x319
2026-12-02 08:38:42 UTC  CROP  P25 P25_c01.jpg scan_box=767,1248,1084,1324 size=700x168
2026-12-02 08:38:43 UTC  CROP  P28 P28_c01.jpg scan_box=641,1431,1166,1547 size=700x155
2026-12-02 08:38:43 UTC  CROP  P29 P29_c01.jpg scan_box=679,1532,1039,1627 size=700x185
2026-12-02 08:38:43 UTC  CROP  P31 P31_c01.jpg scan_box=936,1615,1418,1715 size=700x145
2026-12-02 08:38:43 UTC  CROP  P32 P32_c01.jpg scan_box=536,1704,795,1801 size=700x262
2026-12-02 08:38:43 UTC  CROP  P34 P34_c01.jpg scan_box=608,1756,1013,1866 size=700x190
2026-12-02 08:38:44 UTC  CROP  P35 P35_c01.jpg scan_box=991,1771,1645,1849 size=700x83
2026-12-02 08:38:44 UTC  CROP  P36 P36_c01.jpg scan_box=1099,1829,1664,1904 size=700x93
2026-12-02 08:38:44 UTC  CROP  P39 P39_c01.jpg scan_box=355,2178,639,2270 size=700x227
2026-12-02 08:38:44 UTC  CROP  P40 P40_c01.jpg scan_box=679,2193,872,2254 size=700x221
2026-12-02 08:38:45 UTC  CROP  P41 P41_c01.jpg scan_box=31,838,331,1393 size=378x700 on=page.jpg
2026-12-02 08:38:45 UTC  CROP  P42 P42_c01.jpg scan_box=51,1197,375,1656 size=494x700 on=page.jpg
2026-12-02 08:44:19 UTC  READINGS  places=31 letters=61 seen_sha256=4098d0f377bcd5ae22f3ef1d0a50c6b2d1a58e11d5158cf427de522348953f27
2026-12-02 08:45:56 UTC  CROP  P37 P37_c01.jpg scan_box=1069,1874,1257,1940 size=700x246 on=G05
2026-12-02 08:45:56 UTC  CROP  P18 P18_c02.jpg scan_box=661,979,795,1070 size=700x475 on=G03
2026-12-02 08:46:36 UTC  CROP  P25 P25_c02.jpg scan_box=556,1249,747,1319 size=700x257 on=G03
2026-12-02 08:52:05 UTC  APPLY  places=31 changed=11 page_sha256=440ebfb36684fbf063fb82a503dd253d5c9fe208c27d3b30b62a2d8d34012a71 answers_sha256=a482e8e309fe1c4cc03ac37dc48499879c3a9248a41307b8ccf721d6e673d3f7 unknown_commands=0
2026-12-02 08:52:05 UTC  DONE  all conditions hold
2026-12-02 08:52:12 UTC  DONE  all conditions hold
```
