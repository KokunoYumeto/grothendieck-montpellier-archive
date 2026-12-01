# How the run worked: FIXA40_79_107

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA40_79_107

Page: cote 79, scan 107. Written by tools/done.py from out/progress.log, 2026-12-01 15:46:26 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 9 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| PLAIN | 2 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 6 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 15:17:13 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=10
2026-12-01 15:17:51 UTC  CROP  P01 P01_c01.jpg scan_box=545,109,1010,206 size=700x146
2026-12-01 15:17:52 UTC  CROP  P01 P01_c02.jpg scan_box=670,205,1160,304 size=700x141
2026-12-01 15:17:53 UTC  CROP  P01 P01_c03.jpg scan_box=1212,255,1438,341 size=700x266
2026-12-01 15:17:54 UTC  CROP  P01 P01_c04.jpg scan_box=628,335,943,482 size=700x327
2026-12-01 15:17:54 UTC  CROP  P01 P01_c05.jpg scan_box=1202,338,1667,443 size=700x158
2026-12-01 15:17:55 UTC  CROP  P01 P01_c06.jpg scan_box=677,535,993,632 size=700x215
2026-12-01 15:17:57 UTC  CROP  P01 P01_c07.jpg scan_box=1362,551,1433,641 size=552x700
2026-12-01 15:17:58 UTC  CROP  P02 P02_c01.jpg scan_box=582,1119,948,1235 size=700x222
2026-12-01 15:18:00 UTC  CROP  P02 P02_c02.jpg scan_box=1166,1039,1638,1181 size=700x211
2026-12-01 15:18:02 UTC  CROP  P02 P02_c03.jpg scan_box=891,1330,1454,1427 size=700x121
2026-12-01 15:18:04 UTC  CROP  P03 P03_c01.jpg scan_box=1419,1416,1567,1490 size=700x350
2026-12-01 15:18:05 UTC  CROP  P04 P04_c01.jpg scan_box=783,1610,895,1701 size=700x569
2026-12-01 15:18:06 UTC  CROP  P05 P05_c01.jpg scan_box=1178,1597,1412,1689 size=700x275
2026-12-01 15:18:06 UTC  CROP  P06 P06_c01.jpg scan_box=789,1683,891,1773 size=700x618
2026-12-01 15:18:07 UTC  CROP  P07 P07_c01.jpg scan_box=1057,1712,1442,1804 size=700x167
2026-12-01 15:18:07 UTC  CROP  P10 P10_c01.jpg scan_box=992,2012,1285,2118 size=700x253
2026-12-01 15:18:08 UTC  CROP  P11 P11_c01.jpg scan_box=1444,1990,1559,2084 size=700x572
2026-12-01 15:18:09 UTC  CROP  P12 P12_c01.jpg scan_box=1493,2093,1659,2164 size=700x299
2026-12-01 15:18:09 UTC  CROP  P14 P14_c01.jpg scan_box=84,1558,342,1724 size=700x450
2026-12-01 15:18:12 UTC  CROP  P14 P14_c02.jpg scan_box=305,1505,515,1657 size=700x507
2026-12-01 15:18:13 UTC  CROP  P14 P14_c03.jpg scan_box=225,1740,445,1899 size=700x506
2026-12-01 15:18:15 UTC  READINGS  places=11 letters=19 seen_sha256=ddfaeb55d91a2d2d1863bf48f87bc637b51e1f85c6f27f59fca9644183a6e745
2026-12-01 15:18:28 UTC  CROP  P01 P01_c08.jpg scan_box=1253,583,1399,653 size=700x336
2026-12-01 15:18:29 UTC  CROP  P01 P01_c09.jpg scan_box=1254,529,1371,583 size=700x323
2026-12-01 15:18:29 UTC  CROP  P01 P01_c10.jpg scan_box=547,436,730,514 size=700x298
2026-12-01 15:18:30 UTC  CROP  P11 P11_c02.jpg scan_box=1268,2005,1650,2075 size=700x128
2026-12-01 15:18:30 UTC  CROP  P12 P12_c02.jpg scan_box=282,2222,624,2317 size=700x194
2026-12-01 15:18:31 UTC  CROP  P14 P14_c04.jpg scan_box=69,1854,287,1986 size=700x424
2026-12-01 15:18:32 UTC  CROP  P14 P14_c05.jpg scan_box=48,1731,377,1942 size=700x449
2026-12-01 15:18:41 UTC  CROP  P14 P14_c06.jpg scan_box=175,1819,366,1939 size=700x440
2026-12-01 15:18:42 UTC  CROP  P01 P01_c11.jpg scan_box=1023,502,1451,584 size=700x134
2026-12-01 15:19:34 UTC  APPLY  places=11 changed=8 page_sha256=281d8e114f13c9460468d5649d116e443a5a5f1d9ea603c1c6209e0dd2250821 answers_sha256=897abf5572c93f0fea505d4f3a003486bb4b0d88ad34c1060685a9447d5965e2 unknown_commands=0
2026-12-01 15:19:48 UTC  DONE  all conditions hold
2026-12-01 15:46:26 UTC  DONE  all conditions hold
```
