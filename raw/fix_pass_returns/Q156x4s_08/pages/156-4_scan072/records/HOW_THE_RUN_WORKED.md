# How the run worked: Q156x4s_08_156-4_072

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x4s_08_156-4_072

Page: cote 156-4, scan 72. Written by tools/done.py from out/progress.log, 2026-12-02 16:06:29 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| mine | 13 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 10 |
| low | 1 |
| medium | 8 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 20 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:56:05 UTC  PLACES  places=19 pictures=7 his=0 placed_by_map=1
2026-12-02 15:57:54 UTC  CROP  P02 P02_c01.jpg scan_box=820,549,996,661 size=700x445 on=page.jpg
2026-12-02 15:57:54 UTC  CROP  P03 P03_c01.jpg scan_box=1426,553,1637,665 size=700x372 on=page.jpg
2026-12-02 15:57:54 UTC  CROP  P04 P04_c01.jpg scan_box=897,667,1221,768 size=700x218 on=G02
2026-12-02 15:57:55 UTC  CROP  P07 P07_c01.jpg scan_box=474,992,1008,1124 size=700x173 on=page.jpg
2026-12-02 15:57:55 UTC  CROP  P07 P07_c02.jpg scan_box=944,984,1589,1112 size=700x139 on=page.jpg
2026-12-02 15:57:55 UTC  CROP  P09 P09_c01.jpg scan_box=548,1323,888,1406 size=700x171 on=G04
2026-12-02 15:57:55 UTC  CROP  P10 P10_c01.jpg scan_box=920,1266,1475,1376 size=700x139 on=G04
2026-12-02 15:57:55 UTC  CROP  P13 P13_c01.jpg scan_box=1049,1404,1285,1469 size=700x193
2026-12-02 15:57:55 UTC  CROP  P15 P15_c01.jpg scan_box=1046,1458,1136,1518 size=700x467
2026-12-02 15:57:56 UTC  CROP  P18 P18_c01.jpg scan_box=1239,1859,1617,1950 size=700x169
2026-12-02 15:57:56 UTC  CROP  P20 P20_c01.jpg scan_box=1361,1989,1570,2043 size=700x181 on=G06
2026-12-02 15:57:56 UTC  CROP  P22 P22_c01.jpg scan_box=1465,2041,1655,2108 size=700x247 on=G06
2026-12-02 15:57:56 UTC  CROP  P25 P25_c01.jpg scan_box=1409,2085,1580,2135 size=700x205 on=G06
2026-12-02 15:57:56 UTC  CROP  P26 P26_c01.jpg scan_box=1212,2121,1439,2184 size=700x194 on=G06
2026-12-02 15:57:57 UTC  CROP  P27 P27_c01.jpg scan_box=1212,2162,1615,2218 size=700x97 on=G06
2026-12-02 15:57:57 UTC  CROP  P28 P28_c01.jpg scan_box=826,2246,938,2313 size=700x419
2026-12-02 15:57:57 UTC  CROP  P30 P30_c01.jpg scan_box=1214,2290,1378,2353 size=700x269
2026-12-02 15:57:57 UTC  CROP  P32 P32_c01.jpg scan_box=1470,2282,1670,2354 size=700x252
2026-12-02 15:57:57 UTC  CROP  P34 P34_c01.jpg scan_box=3,2131,402,2347 size=700x379 on=page.jpg
2026-12-02 15:59:25 UTC  CROP  P07 P07_c03.jpg scan_box=732,1016,837,1088 size=700x480 on=page.jpg
2026-12-02 15:59:25 UTC  CROP  X01 X01_c01.jpg scan_box=838,912,925,956 size=700x354 on=G02
2026-12-02 15:59:25 UTC  CROP  X02 X02_c01.jpg scan_box=1522,1400,1665,1443 size=700x210 on=G04
2026-12-02 15:59:25 UTC  CROP  P33 P33_c01.jpg scan_box=19,908,458,1427 size=592x700 on=page.jpg
2026-12-02 16:00:11 UTC  READINGS  places=19 letters=20 seen_sha256=3e65363f08721ddd64a7780c6f139183d974d08ffc724dd9c31c6b7b2e2074b6
2026-12-02 16:03:08 UTC  CROP  X03 X03_c01.jpg scan_box=1139,247,1402,359 size=700x298 on=page.jpg
2026-12-02 16:03:08 UTC  CROP  X04 X04_c01.jpg scan_box=937,2277,1330,2356 size=700x141 on=G06
2026-12-02 16:06:29 UTC  APPLY  places=19 changed=20 page_sha256=766e5a3d9b69101c96d0577e012108a74d4c15459f3cca8e9755de8526caddae answers_sha256=7d446d53958714b31d7f7a9fe910a1bc8f0559a10fda557399e2e0675ecb9d9a unknown_commands=0
2026-12-02 16:06:29 UTC  DONE  all conditions hold
```
