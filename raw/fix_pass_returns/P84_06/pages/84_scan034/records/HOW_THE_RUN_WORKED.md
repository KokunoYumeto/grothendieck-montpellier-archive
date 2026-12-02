# How the run worked: P84_06_84_034

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P84_06_84_034

Page: cote 84, scan 34. Written by tools/done.py from out/progress.log, 2026-12-02 08:27:26 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 27 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 34 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

27 places listed.

| by choice | places |
|---|---|
| a letter | 20 |
| mine | 4 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 6 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 20 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 17 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:19:39 UTC  PLACES  places=27 pictures=5 his=0 placed_by_map=34
2026-12-02 08:20:54 UTC  CROP  P01 P01_c01.jpg scan_box=1042,42,1135,133 size=700x685
2026-12-02 08:20:54 UTC  CROP  P02 P02_c01.jpg scan_box=608,142,737,227 size=700x461
2026-12-02 08:20:55 UTC  CROP  P02 P02_c02.jpg scan_box=1041,152,1167,219 size=700x372
2026-12-02 08:20:55 UTC  CROP  P03 P03_c01.jpg scan_box=588,254,730,330 size=700x375
2026-12-02 08:20:55 UTC  CROP  P03 P03_c02.jpg scan_box=848,247,1165,311 size=700x141
2026-12-02 08:20:55 UTC  CROP  P04 P04_c01.jpg scan_box=700,328,804,413 size=700x572
2026-12-02 08:20:55 UTC  CROP  P04 P04_c02.jpg scan_box=889,325,1019,398 size=700x393
2026-12-02 08:20:55 UTC  CROP  P05 P05_c01.jpg scan_box=1223,321,1385,384 size=700x272
2026-12-02 08:20:56 UTC  CROP  P06 P06_c01.jpg scan_box=1529,314,1624,382 size=700x501
2026-12-02 08:20:56 UTC  CROP  P07 P07_c01.jpg scan_box=1089,364,1201,423 size=700x369
2026-12-02 08:20:56 UTC  CROP  P08 P08_c01.jpg scan_box=1193,369,1388,430 size=700x219
2026-12-02 08:20:56 UTC  CROP  P09 P09_c01.jpg scan_box=372,510,465,598 size=700x662
2026-12-02 08:20:56 UTC  CROP  P11 P11_c01.jpg scan_box=1458,449,1657,593 size=700x507
2026-12-02 08:20:56 UTC  CROP  P12 P12_c01.jpg scan_box=330,604,527,694 size=700x320
2026-12-02 08:20:56 UTC  CROP  P13 P13_c01.jpg scan_box=1162,572,1395,647 size=700x225
2026-12-02 08:20:57 UTC  CROP  P16 P16_c01.jpg scan_box=1445,657,1586,752 size=700x472
2026-12-02 08:20:57 UTC  CROP  P21 P21_c01.jpg scan_box=335,921,468,1013 size=700x484
2026-12-02 08:20:57 UTC  CROP  P22 P22_c01.jpg scan_box=588,990,871,1260 size=700x668
2026-12-02 08:20:57 UTC  CROP  P22 P22_c02.jpg scan_box=914,1096,1198,1179 size=700x205
2026-12-02 08:20:57 UTC  CROP  P22 P22_c03.jpg scan_box=1245,1257,1641,1361 size=700x184
2026-12-02 08:20:57 UTC  CROP  P23 P23_c01.jpg scan_box=672,1373,786,1469 size=700x589
2026-12-02 08:20:58 UTC  CROP  P23 P23_c02.jpg scan_box=1011,1347,1090,1434 size=636x700
2026-12-02 08:20:58 UTC  CROP  P23 P23_c03.jpg scan_box=1462,1335,1664,1476 size=700x489
2026-12-02 08:20:58 UTC  CROP  P24 P24_c01.jpg scan_box=583,1632,794,1731 size=700x328
2026-12-02 08:20:58 UTC  CROP  P25 P25_c01.jpg scan_box=995,1586,1169,1685 size=700x398
2026-12-02 08:20:58 UTC  CROP  P26 P26_c01.jpg scan_box=1370,1585,1661,1719 size=700x322
2026-12-02 08:20:58 UTC  CROP  P26 P26_c02.jpg scan_box=1481,1723,1600,1815 size=700x541
2026-12-02 08:20:58 UTC  CROP  P27 P27_c01.jpg scan_box=355,1888,541,1998 size=700x414
2026-12-02 08:20:59 UTC  CROP  P28 P28_c01.jpg scan_box=839,1863,1098,1955 size=700x249
2026-12-02 08:20:59 UTC  CROP  P30 P30_c01.jpg scan_box=351,1998,557,2081 size=700x282
2026-12-02 08:20:59 UTC  CROP  P32 P32_c01.jpg scan_box=631,2085,938,2163 size=700x178
2026-12-02 08:20:59 UTC  CROP  P32 P32_c02.jpg scan_box=1055,2072,1376,2161 size=700x194
2026-12-02 08:20:59 UTC  CROP  P34 P34_c01.jpg scan_box=1329,2137,1675,2233 size=700x194
2026-12-02 08:20:59 UTC  CROP  P35 P35_c01.jpg scan_box=1602,1561,1665,1685 size=356x700 on=G04
2026-12-02 08:23:05 UTC  READINGS  places=27 letters=52 seen_sha256=8203fa988f9f9bdfdd8e0fa4a254cf3455e8c39b35ed0da68cd07ce1f95895c0
2026-12-02 08:24:01 UTC  CROP  P32 P32_c03.jpg scan_box=1168,1960,1470,2038 size=700x181
2026-12-02 08:27:26 UTC  APPLY  places=27 changed=8 page_sha256=977bb88df64a27ec27c5c11e3f7c267b4f214abdc931720ee134f567b90a0f51 answers_sha256=556c1edb8716df987ef8dda7ad9cefdb5f38aae54366a9f705f50fa3918aff4f unknown_commands=0
2026-12-02 08:27:26 UTC  DONE  all conditions hold
```
