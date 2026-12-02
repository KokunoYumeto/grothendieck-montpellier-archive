# How the run worked: Q142s_12_142_092

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q142s_12_142_092

Page: cote 142, scan 92. Written by tools/done.py from out/progress.log, 2026-12-02 15:56:39 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 26 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 30 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

26 places listed.

| by choice | places |
|---|---|
| a letter | 18 |
| mine | 3 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 2 |
| PLAIN | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 15 |

| confidence | places |
|---|---|
| high | 19 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 20 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:49:29 UTC  PLACES  places=26 pictures=6 his=0 placed_by_map=33
2026-12-02 15:51:20 UTC  CROP  P01 P01_c01.jpg scan_box=331,164,439,262 size=700x635
2026-12-02 15:51:20 UTC  CROP  P01 P01_c02.jpg scan_box=762,130,887,243 size=700x633
2026-12-02 15:51:21 UTC  CROP  P02 P02_c01.jpg scan_box=758,239,1150,485 size=700x439
2026-12-02 15:51:21 UTC  CROP  P02 P02_c02.jpg scan_box=355,469,741,594 size=700x227
2026-12-02 15:51:21 UTC  CROP  P09 P09_c01.jpg scan_box=521,844,614,922 size=700x587
2026-12-02 15:51:21 UTC  CROP  P10 P10_c01.jpg scan_box=1161,787,1266,864 size=700x513
2026-12-02 15:51:21 UTC  CROP  P11 P11_c01.jpg scan_box=1321,807,1419,877 size=700x500
2026-12-02 15:51:21 UTC  CROP  P12 P12_c01.jpg scan_box=522,905,643,999 size=700x544
2026-12-02 15:51:22 UTC  CROP  P13 P13_c01.jpg scan_box=752,1023,824,1080 size=700x554
2026-12-02 15:51:22 UTC  CROP  P14 P14_c01.jpg scan_box=909,989,1120,1069 size=700x265
2026-12-02 15:51:22 UTC  CROP  P15 P15_c01.jpg scan_box=1196,957,1659,1064 size=700x162
2026-12-02 15:51:22 UTC  CROP  P16 P16_c01.jpg scan_box=1460,1026,1555,1121 size=700x700
2026-12-02 15:51:22 UTC  CROP  P17 P17_c01.jpg scan_box=365,1161,705,1281 size=700x247
2026-12-02 15:51:22 UTC  CROP  P18 P18_c01.jpg scan_box=696,1194,807,1267 size=700x460
2026-12-02 15:51:23 UTC  CROP  P19 P19_c01.jpg scan_box=1148,1104,1339,1216 size=700x410
2026-12-02 15:51:23 UTC  CROP  P20 P20_c01.jpg scan_box=1283,1118,1539,1214 size=700x262
2026-12-02 15:51:52 UTC  CROP  P21 P21_c01.jpg scan_box=372,1304,543,1366 size=700x254
2026-12-02 15:51:52 UTC  CROP  P22 P22_c01.jpg scan_box=1324,1219,1470,1295 size=700x364
2026-12-02 15:51:52 UTC  CROP  P23 P23_c01.jpg scan_box=631,1322,1175,1432 size=700x142
2026-12-02 15:51:52 UTC  CROP  P24 P24_c01.jpg scan_box=1038,1408,1136,1474 size=700x471
2026-12-02 15:51:52 UTC  CROP  P25 P25_c01.jpg scan_box=482,1593,586,1695 size=700x687
2026-12-02 15:51:52 UTC  CROP  P26 P26_c01.jpg scan_box=890,1573,985,1662 size=700x656
2026-12-02 15:51:53 UTC  CROP  P27 P27_c01.jpg scan_box=758,1676,865,1771 size=700x621
2026-12-02 15:51:53 UTC  CROP  P28 P28_c01.jpg scan_box=933,1665,1029,1750 size=700x620
2026-12-02 15:51:53 UTC  CROP  P29 P29_c01.jpg scan_box=1304,1660,1420,1728 size=700x410
2026-12-02 15:51:53 UTC  CROP  P33 P33_c01.jpg scan_box=537,2011,956,2125 size=700x190
2026-12-02 15:51:53 UTC  CROP  P33 P33_c02.jpg scan_box=952,1986,1216,2108 size=700x323
2026-12-02 15:51:53 UTC  CROP  P33 P33_c03.jpg scan_box=1061,2054,1418,2233 size=700x351
2026-12-02 15:52:23 UTC  CROP  X01 X01_c01.jpg scan_box=804,471,1054,536 size=700x182 on=G02
2026-12-02 15:52:23 UTC  CROP  X02 X02_c01.jpg scan_box=345,1139,443,1199 size=700x429 on=G04
2026-12-02 15:53:51 UTC  READINGS  places=26 letters=49 seen_sha256=40531ffa1d0eab570bc70848b3317edd9a6cd5f665ea146c0479d6592b4f867c
2026-12-02 15:56:38 UTC  APPLY  places=26 changed=6 page_sha256=26576223fb112e4ac5289d028defb27cd9d10dc5819838343522576d33b5d56b answers_sha256=31cfc13c6e0c79b864f6e97c74501efb430634b176f0b227f20a4698c4cb2e8d unknown_commands=0
2026-12-02 15:56:39 UTC  DONE  all conditions hold
```
