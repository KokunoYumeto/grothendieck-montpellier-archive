# How the run worked: FIXA60_83_030

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA60_83_030

Page: cote 83, scan 30. Written by tools/done.py from out/progress.log, 2026-12-01 15:43:25 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 28 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 1 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SKELETON | 2 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 15 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## The log

```
2026-12-01 15:36:08 UTC  PLACES  places=17 pictures=5 his=0 placed_by_map=15
2026-12-01 15:36:45 UTC  CROP  P01 P01_c01.jpg scan_box=581,364,859,467 size=700x259
2026-12-01 15:36:45 UTC  CROP  P02 P02_c01.jpg scan_box=1507,450,1673,539 size=700x375
2026-12-01 15:36:45 UTC  CROP  P04 P04_c01.jpg scan_box=1140,565,1286,666 size=700x484
2026-12-01 15:36:45 UTC  CROP  P05 P05_c01.jpg scan_box=836,684,1063,772 size=700x271
2026-12-01 15:36:45 UTC  CROP  P06 P06_c01.jpg scan_box=1532,683,1636,773 size=700x606
2026-12-01 15:36:45 UTC  CROP  P08 P08_c01.jpg scan_box=493,928,692,1070 size=700x499
2026-12-01 15:36:45 UTC  CROP  P08 P08_c02.jpg scan_box=767,931,1029,1063 size=700x353
2026-12-01 15:36:45 UTC  CROP  P08 P08_c03.jpg scan_box=1022,934,1303,1052 size=700x294
2026-12-01 15:36:45 UTC  CROP  P09 P09_c01.jpg scan_box=618,1134,890,1218 size=700x216
2026-12-01 15:36:45 UTC  CROP  P09 P09_c02.jpg scan_box=1067,1132,1313,1209 size=700x219
2026-12-01 15:36:45 UTC  CROP  P10 P10_c01.jpg scan_box=720,1246,805,1306 size=700x494
2026-12-01 15:36:45 UTC  CROP  P11 P11_c01.jpg scan_box=454,1329,559,1396 size=700x447
2026-12-01 15:36:45 UTC  CROP  P12 P12_c01.jpg scan_box=629,1400,896,1488 size=700x231
2026-12-01 15:36:45 UTC  CROP  P12 P12_c02.jpg scan_box=1095,1410,1255,1474 size=700x280
2026-12-01 15:36:45 UTC  CROP  P13 P13_c01.jpg scan_box=529,1647,761,1764 size=700x353
2026-12-01 15:36:45 UTC  CROP  P14 P14_c01.jpg scan_box=915,1741,1033,1821 size=700x475
2026-12-01 15:36:45 UTC  CROP  P16 P16_c01.jpg scan_box=555,1929,679,1996 size=700x378
2026-12-01 15:36:45 UTC  CROP  P17 P17_c01.jpg scan_box=1011,1894,1186,1989 size=700x380
2026-12-01 15:36:46 UTC  CROP  P19 P19_c01.jpg scan_box=878,2083,1032,2163 size=700x364
2026-12-01 15:37:25 UTC  CROP  P21 P21_c01.jpg scan_box=11,426,430,892 size=629x700 on=page.jpg
2026-12-01 15:37:25 UTC  CROP  P21 P21_c02.jpg scan_box=3,792,259,1386 size=302x700 on=page.jpg
2026-12-01 15:37:25 UTC  CROP  P22 P22_c01.jpg scan_box=23,1903,363,2306 size=591x700 on=page.jpg
2026-12-01 15:38:05 UTC  CROP  P21 P21_c03.jpg scan_box=3,493,407,1378 size=320x700 on=page.jpg
2026-12-01 15:38:05 UTC  CROP  P21 P21_c04.jpg scan_box=35,641,426,960 size=700x571 on=page.jpg
2026-12-01 15:38:05 UTC  CROP  P21 P21_c05.jpg scan_box=15,860,299,1175 size=631x700 on=page.jpg
2026-12-01 15:38:05 UTC  CROP  P17 P17_c02.jpg scan_box=493,281,598,372 size=700x607 on=G01
2026-12-01 15:38:05 UTC  CROP  P09 P09_c03.jpg scan_box=602,1134,724,1229 size=700x545 on=G02
2026-12-01 15:38:05 UTC  CROP  P05 P05_c02.jpg scan_box=895,697,1031,761 size=700x329 on=G01
2026-12-01 15:38:55 UTC  READINGS  places=17 letters=26 seen_sha256=d53e011ef5ff784b104e5e4a11708366f50931a53e58e0931762190e5f78b8f1
2026-12-01 15:40:44 UTC  APPLY  places=17 changed=1 page_sha256=421daa7cc902ebb2f3e19d66ccbd980e736b6b28f0d7e6bf98a1d95a784ffcc6 answers_sha256=3b1d687e288539ed056a417c08f0e5213c22e7ef767db86af19dc22634c3be9d unknown_commands=0
2026-12-01 15:40:46 UTC  DONE  all conditions hold
2026-12-01 15:41:16 UTC  DONE  all conditions hold
2026-12-01 15:43:24 UTC  DONE  all conditions hold
```
