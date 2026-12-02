# How the run worked: Q161x3_08_161-3_045

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x3_08_161-3_045

Page: cote 161-3, scan 45. Written by tools/done.py from out/progress.log, 2026-12-02 08:59:31 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 35 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 38 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

35 places listed.

| by choice | places |
|---|---|
| a letter | 20 |
| mine | 4 |
| open | 11 |

| decided by | places |
|---|---|
| INK | 9 |
| PAGE | 4 |
| SKELETON | 8 |
| STROKE | 14 |

| confidence | places |
|---|---|
| high | 21 |
| low | 6 |
| medium | 8 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 24 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:19:38 UTC  PLACES  places=35 pictures=8 his=0 placed_by_map=39
2026-12-02 08:21:37 UTC  CROP  P01 P01_c01.jpg scan_box=298,64,373,118 size=700x504
2026-12-02 08:21:37 UTC  CROP  P02 P02_c01.jpg scan_box=837,50,904,109 size=700x616
2026-12-02 08:21:37 UTC  CROP  P03 P03_c01.jpg scan_box=279,165,349,250 size=576x700
2026-12-02 08:21:37 UTC  CROP  P04 P04_c01.jpg scan_box=832,150,989,226 size=700x339
2026-12-02 08:21:37 UTC  CROP  P05 P05_c01.jpg scan_box=1263,142,1358,198 size=700x413
2026-12-02 08:21:37 UTC  CROP  P07 P07_c01.jpg scan_box=1026,218,1423,319 size=700x178
2026-12-02 08:21:37 UTC  CROP  P08 P08_c01.jpg scan_box=804,430,1221,543 size=700x190
2026-12-02 08:21:38 UTC  CROP  P09 P09_c01.jpg scan_box=1043,539,1164,619 size=700x463
2026-12-02 08:21:38 UTC  CROP  P10 P10_c01.jpg scan_box=1263,553,1442,628 size=700x293
2026-12-02 08:21:38 UTC  CROP  P11 P11_c01.jpg scan_box=1436,539,1704,622 size=700x217
2026-12-02 08:21:38 UTC  CROP  P13 P13_c01.jpg scan_box=1081,614,1305,711 size=700x303
2026-12-02 08:21:38 UTC  CROP  P14 P14_c01.jpg scan_box=1495,634,1587,710 size=700x578
2026-12-02 08:21:38 UTC  CROP  P15 P15_c01.jpg scan_box=693,727,913,801 size=700x235
2026-12-02 08:21:39 UTC  CROP  P16 P16_c01.jpg scan_box=1118,698,1321,773 size=700x259
2026-12-02 08:21:39 UTC  CROP  P17 P17_c01.jpg scan_box=1308,726,1543,783 size=700x170
2026-12-02 08:21:39 UTC  CROP  P18 P18_c01.jpg scan_box=692,788,951,861 size=700x197
2026-12-02 08:21:39 UTC  CROP  P19 P19_c01.jpg scan_box=1062,847,1281,912 size=700x208
2026-12-02 08:21:39 UTC  CROP  P20 P20_c01.jpg scan_box=718,900,897,979 size=700x309
2026-12-02 08:21:39 UTC  CROP  P21 P21_c01.jpg scan_box=422,964,777,1034 size=700x138
2026-12-02 08:21:39 UTC  CROP  P22 P22_c01.jpg scan_box=351,1054,652,1118 size=700x149
2026-12-02 08:21:40 UTC  CROP  P23 P23_c01.jpg scan_box=1394,1036,1616,1115 size=700x249
2026-12-02 08:21:40 UTC  CROP  P25 P25_c01.jpg scan_box=435,1238,652,1308 size=700x226
2026-12-02 08:21:40 UTC  CROP  P26 P26_c01.jpg scan_box=960,1232,1047,1309 size=700x620
2026-12-02 08:21:40 UTC  CROP  P29 P29_c01.jpg scan_box=1241,1352,1458,1418 size=700x213
2026-12-02 08:21:40 UTC  CROP  P30 P30_c01.jpg scan_box=297,1458,464,1538 size=700x335
2026-12-02 08:21:41 UTC  CROP  P31 P31_c01.jpg scan_box=655,1400,805,1498 size=700x457
2026-12-02 08:21:41 UTC  CROP  P32 P32_c01.jpg scan_box=936,1432,1015,1512 size=691x700
2026-12-02 08:21:41 UTC  CROP  P33 P33_c01.jpg scan_box=1350,1512,1669,1644 size=700x290
2026-12-02 08:21:41 UTC  CROP  P34 P34_c01.jpg scan_box=866,1665,1396,1792 size=700x168
2026-12-02 08:21:41 UTC  CROP  P36 P36_c01.jpg scan_box=1248,1801,1645,1920 size=700x210
2026-12-02 08:21:42 UTC  CROP  P37 P37_c01.jpg scan_box=360,1890,540,2060 size=700x661
2026-12-02 08:21:42 UTC  CROP  P38 P38_c01.jpg scan_box=1254,1906,1579,1973 size=700x144
2026-12-02 08:21:42 UTC  CROP  P39 P39_c01.jpg scan_box=1146,2004,1525,2083 size=700x146
2026-12-02 08:21:42 UTC  CROP  P40 P40_c01.jpg scan_box=69,1077,301,1243 size=700x501
2026-12-02 08:23:20 UTC  CROP  P33 P33_c02.jpg scan_box=459,1500,973,1661 size=700x219
2026-12-02 08:23:20 UTC  CROP  P37 P37_c02.jpg scan_box=1256,1787,1640,1920 size=700x242
2026-12-02 08:23:20 UTC  CROP  P38 P38_c02.jpg scan_box=1037,1919,1328,1980 size=700x147 on=G07
2026-12-02 08:23:21 UTC  CROP  P40 P40_c02.jpg scan_box=19,1063,314,1241 size=700x422 on=page.jpg
2026-12-02 08:24:35 UTC  READINGS  places=35 letters=69 seen_sha256=47fc73171f6db2c68ccb7078173221ab330bd40085eeb4fa859a712331ba1c8e
2026-12-02 08:26:13 UTC  CROP  P06 P06_c01.jpg scan_box=1516,189,1678,279 size=700x389
2026-12-02 08:26:14 UTC  CROP  P20 P20_c02.jpg scan_box=895,905,1103,974 size=700x232
2026-12-02 08:28:55 UTC  APPLY  places=35 changed=11 page_sha256=c945a4e91aaa3ac612f08be88bbc9cc05e1e9867fb8c681cfd0de815995a66e4 answers_sha256=68a08cf8b1e7e9df4b3413c7b7ac12a28dd622cb122b6426c3fec91925d999ad unknown_commands=0
2026-12-02 08:28:55 UTC  DONE  all conditions hold
2026-12-02 08:59:31 UTC  DONE  all conditions hold
```
