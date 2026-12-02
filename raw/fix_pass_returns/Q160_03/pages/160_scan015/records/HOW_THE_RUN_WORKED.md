# How the run worked: Q160_03_160_015

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q160_03_160_015

Page: cote 160, scan 15. Written by tools/done.py from out/progress.log, 2026-12-02 09:17:35 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 25 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 29 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

25 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 11 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 6 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 13 |
| low | 7 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 17 |
| kept, on a close-up | 5 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:01:50 UTC  PLACES  places=25 pictures=6 his=0 placed_by_map=28
2026-12-02 09:03:36 UTC  CROP  P01 P01_c01.jpg scan_box=439,64,517,134 size=700x628
2026-12-02 09:03:36 UTC  CROP  P02 P02_c01.jpg scan_box=820,65,902,160 size=604x700
2026-12-02 09:03:36 UTC  CROP  P06 P06_c01.jpg scan_box=668,228,873,355 size=700x434
2026-12-02 09:03:36 UTC  CROP  P06 P06_c02.jpg scan_box=890,213,1324,351 size=700x223
2026-12-02 09:03:36 UTC  CROP  P07 P07_c01.jpg scan_box=1052,335,1190,449 size=700x578
2026-12-02 09:03:37 UTC  CROP  P09 P09_c01.jpg scan_box=1106,447,1388,544 size=700x241
2026-12-02 09:03:37 UTC  CROP  P11 P11_c01.jpg scan_box=870,525,1074,631 size=700x364
2026-12-02 09:03:37 UTC  CROP  P13 P13_c01.jpg scan_box=625,762,994,876 size=700x216
2026-12-02 09:03:37 UTC  CROP  P13 P13_c02.jpg scan_box=1113,742,1303,845 size=700x379
2026-12-02 09:03:37 UTC  CROP  P14 P14_c01.jpg scan_box=796,860,1385,956 size=700x114
2026-12-02 09:03:38 UTC  CROP  P15 P15_c01.jpg scan_box=631,1007,746,1113 size=700x645
2026-12-02 09:03:38 UTC  CROP  P15 P15_c02.jpg scan_box=837,976,1185,1079 size=700x207
2026-12-02 09:03:38 UTC  CROP  P16 P16_c01.jpg scan_box=958,1147,1294,1213 size=700x138
2026-12-02 09:03:38 UTC  CROP  P16 P16_c02.jpg scan_box=1313,1138,1432,1260 size=683x700
2026-12-02 09:03:38 UTC  CROP  P17 P17_c01.jpg scan_box=312,1288,838,1369 size=700x108
2026-12-02 09:03:38 UTC  CROP  P18 P18_c01.jpg scan_box=893,1231,1187,1372 size=700x336
2026-12-02 09:03:39 UTC  CROP  P18 P18_c02.jpg scan_box=1183,1234,1419,1379 size=700x430
2026-12-02 09:03:39 UTC  CROP  P19 P19_c01.jpg scan_box=312,1359,1121,1440 size=700x70
2026-12-02 09:03:39 UTC  CROP  P20 P20_c01.jpg scan_box=655,1547,838,1616 size=700x264
2026-12-02 09:03:39 UTC  CROP  P21 P21_c01.jpg scan_box=975,1536,1217,1613 size=700x223
2026-12-02 09:03:39 UTC  CROP  P21 P21_c02.jpg scan_box=1247,1541,1485,1612 size=700x209
2026-12-02 09:03:39 UTC  CROP  P22 P22_c01.jpg scan_box=859,1734,1107,1833 size=700x279
2026-12-02 09:03:40 UTC  CROP  P23 P23_c01.jpg scan_box=349,1865,735,1965 size=700x181
2026-12-02 09:03:40 UTC  CROP  P24 P24_c01.jpg scan_box=1112,1847,1179,1964 size=401x700
2026-12-02 09:03:40 UTC  CROP  P25 P25_c01.jpg scan_box=1009,1956,1410,2095 size=700x243
2026-12-02 09:03:40 UTC  CROP  P26 P26_c01.jpg scan_box=1400,1986,1581,2103 size=700x452
2026-12-02 09:03:40 UTC  CROP  P28 P28_c01.jpg scan_box=661,2188,945,2327 size=700x343
2026-12-02 09:03:40 UTC  CROP  P28 P28_c02.jpg scan_box=946,2180,1265,2319 size=700x305
2026-12-02 09:03:41 UTC  CROP  P28 P28_c03.jpg scan_box=1273,2187,1588,2321 size=700x298
2026-12-02 09:05:19 UTC  READINGS  places=25 letters=49 seen_sha256=01ab1ec4e535968d7d196e14e1a2e51385acbb0dc1c3b1018778a4a325086839
2026-12-02 09:06:59 UTC  CROP  P08 P08_c01.jpg scan_box=1266,354,1402,440 size=700x443
2026-12-02 09:06:59 UTC  CROP  P13 P13_c03.jpg scan_box=851,734,992,834 size=700x496
2026-12-02 09:06:59 UTC  CROP  P14 P14_c02.jpg scan_box=1317,896,1629,996 size=700x224 on=G04
2026-12-02 09:10:31 UTC  APPLY  places=25 changed=17 page_sha256=adc4abd3d0d66a2bb4af6d7e866fc3f17ee12a7ab2f88da444b4a2ed0101e465 answers_sha256=6fc6819797e898ef3a40fec0091ce7d8be8e84e9a5699d1809d6aae2362fb0aa unknown_commands=0
2026-12-02 09:10:31 UTC  DONE  all conditions hold
2026-12-02 09:17:35 UTC  DONE  all conditions hold
```
