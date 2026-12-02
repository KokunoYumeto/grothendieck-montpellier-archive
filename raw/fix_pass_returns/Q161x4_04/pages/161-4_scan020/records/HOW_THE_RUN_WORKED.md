# How the run worked: Q161x4_04_161-4_020

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x4_04_161-4_020

Page: cote 161-4, scan 20. Written by tools/done.py from out/progress.log, 2026-12-02 09:01:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 29 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 29 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

29 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 6 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 3 |
| PLAIN | 2 |
| SENSE | 1 |
| SKELETON | 6 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 17 |
| low | 5 |
| medium | 7 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 15 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:20:42 UTC  PLACES  places=29 pictures=6 his=0 placed_by_map=35
2026-12-02 08:23:12 UTC  CROP  P02 P02_c01.jpg scan_box=542,246,800,319 size=700x198
2026-12-02 08:23:13 UTC  CROP  P05 P05_c01.jpg scan_box=466,388,604,462 size=700x375
2026-12-02 08:23:13 UTC  CROP  P06 P06_c01.jpg scan_box=297,461,443,505 size=700x211
2026-12-02 08:23:13 UTC  CROP  P07 P07_c01.jpg scan_box=453,501,553,532 size=700x217
2026-12-02 08:23:13 UTC  CROP  P08 P08_c01.jpg scan_box=544,494,794,544 size=700x140
2026-12-02 08:23:13 UTC  CROP  P10 P10_c01.jpg scan_box=304,559,433,619 size=700x326
2026-12-02 08:23:13 UTC  CROP  P12 P12_c01.jpg scan_box=981,610,1147,655 size=700x190
2026-12-02 08:23:13 UTC  CROP  P13 P13_c01.jpg scan_box=1268,601,1328,651 size=700x583
2026-12-02 08:23:14 UTC  CROP  P14 P14_c01.jpg scan_box=1449,598,1492,652 size=557x700
2026-12-02 08:23:14 UTC  CROP  P15 P15_c01.jpg scan_box=987,647,1548,697 size=700x62
2026-12-02 08:23:14 UTC  CROP  P16 P16_c01.jpg scan_box=816,694,1042,747 size=700x164
2026-12-02 08:23:14 UTC  CROP  P17 P17_c01.jpg scan_box=1339,695,1604,749 size=700x143
2026-12-02 08:23:14 UTC  CROP  P18 P18_c01.jpg scan_box=1376,757,1563,814 size=700x213
2026-12-02 08:23:14 UTC  CROP  P20 P20_c01.jpg scan_box=203,864,580,932 size=700x126
2026-12-02 08:23:15 UTC  CROP  P22 P22_c01.jpg scan_box=1160,921,1326,976 size=700x232
2026-12-02 08:23:15 UTC  CROP  P23 P23_c01.jpg scan_box=495,986,664,1047 size=700x253
2026-12-02 08:23:15 UTC  CROP  P24 P24_c01.jpg scan_box=335,1125,538,1241 size=700x400
2026-12-02 08:23:15 UTC  CROP  P25 P25_c01.jpg scan_box=583,1277,812,1361 size=700x257
2026-12-02 08:23:15 UTC  CROP  P26 P26_c01.jpg scan_box=1192,1470,1371,1570 size=700x391
2026-12-02 08:23:15 UTC  CROP  P27 P27_c01.jpg scan_box=673,1557,1021,1643 size=700x173
2026-12-02 08:23:15 UTC  CROP  P29 P29_c01.jpg scan_box=1238,1529,1697,1632 size=700x157
2026-12-02 08:23:16 UTC  CROP  P30 P30_c01.jpg scan_box=796,1853,882,1923 size=700x570
2026-12-02 08:23:16 UTC  CROP  P31 P31_c01.jpg scan_box=1190,1893,1482,1976 size=700x199
2026-12-02 08:23:16 UTC  CROP  P32 P32_c01.jpg scan_box=351,1947,608,2019 size=700x196
2026-12-02 08:23:16 UTC  CROP  P33 P33_c01.jpg scan_box=436,1907,582,1965 size=700x278
2026-12-02 08:23:16 UTC  CROP  P34 P34_c01.jpg scan_box=411,2004,554,2076 size=700x352
2026-12-02 08:23:16 UTC  CROP  P35 P35_c01.jpg scan_box=688,2023,1126,2079 size=700x89
2026-12-02 08:23:17 UTC  CROP  P36 P36_c01.jpg scan_box=28,1834,490,1919 size=700x129 on=G06
2026-12-02 08:23:17 UTC  CROP  P36 P36_c02.jpg scan_box=27,1913,393,1989 size=700x145 on=G06
2026-12-02 08:24:42 UTC  READINGS  places=29 letters=56 seen_sha256=d7a6888b97e5b6a279e7da5ae74ef02e8e089e8365675b34e6ebc8c11116d6b0
2026-12-02 08:26:52 UTC  CROP  P16 P16_c02.jpg scan_box=867,783,929,831 size=700x542
2026-12-02 08:26:52 UTC  CROP  P26 P26_c02.jpg scan_box=887,1387,1019,1474 size=700x461
2026-12-02 08:26:53 UTC  CROP  P30 P30_c02.jpg scan_box=1177,1831,1270,1894 size=700x474
2026-12-02 08:26:53 UTC  CROP  X01 X01_c01.jpg scan_box=1256,531,1423,600 size=700x289 on=G02
2026-12-02 08:26:53 UTC  CROP  X02 X02_c01.jpg scan_box=744,871,1117,967 size=700x180 on=G03
2026-12-02 08:30:58 UTC  APPLY  places=29 changed=14 page_sha256=9ea5d25225b2e0c9fae8ece36e0b26a64cddf307bed5aa4aba62fa47c5e7628b answers_sha256=a7d86c31aaae179e78addd63a44b2204df16757e676047a4ec21e0b5a2fa1b5b unknown_commands=0
2026-12-02 08:30:58 UTC  DONE  all conditions hold
2026-12-02 09:01:40 UTC  DONE  all conditions hold
```
