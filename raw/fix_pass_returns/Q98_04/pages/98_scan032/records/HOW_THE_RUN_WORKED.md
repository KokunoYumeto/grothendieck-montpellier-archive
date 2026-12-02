# How the run worked: Q98_04_98_032

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q98_04_98_032

Page: cote 98, scan 32. Written by tools/done.py from out/progress.log, 2026-12-02 09:07:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 33 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 32 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

33 places listed.

| by choice | places |
|---|---|
| a letter | 20 |
| mine | 11 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 5 |
| SKELETON | 7 |
| STROKE | 18 |

| confidence | places |
|---|---|
| high | 31 |
| low | 2 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 16 |
| kept, on a close-up | 20 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:50:26 UTC  PLACES  places=33 pictures=5 his=0 placed_by_map=30
2026-12-02 08:51:56 UTC  CROP  P01 P01_c01.jpg scan_box=924,73,1195,157 size=700x217
2026-12-02 08:51:56 UTC  CROP  P02 P02_c01.jpg scan_box=339,197,461,275 size=700x448
2026-12-02 08:51:56 UTC  CROP  P03 P03_c01.jpg scan_box=730,148,964,252 size=700x311
2026-12-02 08:51:56 UTC  CROP  P05 P05_c01.jpg scan_box=362,396,444,479 size=692x700
2026-12-02 08:51:56 UTC  CROP  P06 P06_c01.jpg scan_box=776,340,1186,406 size=700x113
2026-12-02 08:51:56 UTC  CROP  P07 P07_c01.jpg scan_box=912,394,1116,466 size=700x247
2026-12-02 08:51:57 UTC  CROP  P08 P08_c01.jpg scan_box=1460,384,1576,472 size=700x531
2026-12-02 08:51:57 UTC  CROP  P09 P09_c01.jpg scan_box=929,482,1270,576 size=700x193
2026-12-02 08:51:57 UTC  CROP  P10 P10_c01.jpg scan_box=712,670,1165,768 size=700x151
2026-12-02 08:51:57 UTC  CROP  P12 P12_c01.jpg scan_box=882,871,1291,957 size=700x147
2026-12-02 08:51:57 UTC  CROP  P13 P13_c01.jpg scan_box=304,1237,606,1546 size=684x700 on=page.jpg
2026-12-02 08:51:57 UTC  CROP  P14 P14_c01.jpg scan_box=620,1086,798,1147 size=700x240 on=G03
2026-12-02 08:51:57 UTC  CROP  P15 P15_c01.jpg scan_box=416,1131,530,1211 size=700x491
2026-12-02 08:51:58 UTC  CROP  P16 P16_c01.jpg scan_box=1288,1113,1518,1193 size=700x243
2026-12-02 08:51:58 UTC  CROP  P17 P17_c01.jpg scan_box=731,1181,985,1278 size=700x267
2026-12-02 08:51:58 UTC  CROP  P18 P18_c01.jpg scan_box=852,1227,1053,1305 size=700x272
2026-12-02 08:51:58 UTC  CROP  P19 P19_c01.jpg scan_box=1041,1218,1253,1303 size=700x281
2026-12-02 08:52:54 UTC  CROP  P20 P20_c01.jpg scan_box=431,1336,650,1418 size=700x262
2026-12-02 08:52:54 UTC  CROP  P22 P22_c01.jpg scan_box=1082,1312,1368,1410 size=700x240
2026-12-02 08:52:54 UTC  CROP  P23 P23_c01.jpg scan_box=830,1425,1176,1557 size=700x267
2026-12-02 08:52:54 UTC  CROP  P24 P24_c01.jpg scan_box=441,1661,525,1757 size=612x700
2026-12-02 08:52:54 UTC  CROP  P25 P25_c01.jpg scan_box=841,1668,1229,1761 size=700x168
2026-12-02 08:52:55 UTC  CROP  P26 P26_c01.jpg scan_box=1303,1649,1399,1737 size=700x642
2026-12-02 08:52:55 UTC  CROP  P27 P27_c01.jpg scan_box=1513,1645,1613,1743 size=700x686
2026-12-02 08:52:55 UTC  CROP  P28 P28_c01.jpg scan_box=1493,1760,1596,1839 size=700x537
2026-12-02 08:52:55 UTC  CROP  P29 P29_c01.jpg scan_box=1149,1964,1374,2061 size=700x302
2026-12-02 08:52:55 UTC  CROP  P30 P30_c01.jpg scan_box=770,2033,882,2136 size=700x644
2026-12-02 08:52:55 UTC  CROP  P31 P31_c01.jpg scan_box=112,277,319,469 size=700x649 on=G01
2026-12-02 08:52:55 UTC  CROP  P32 P32_c01.jpg scan_box=85,1286,354,1553 size=700x695 on=G04
2026-12-02 08:52:56 UTC  CROP  P33 P33_c01.jpg scan_box=218,1954,485,2063 size=700x286 on=G05
2026-12-02 08:53:53 UTC  CROP  P13 P13_c02.jpg scan_box=141,95,248,590 size=151x700 on=page.jpg
2026-12-02 08:53:54 UTC  CROP  P14 P14_c02.jpg scan_box=820,998,901,1083 size=667x700 on=G03
2026-12-02 08:54:28 UTC  READINGS  places=33 letters=63 seen_sha256=97fac8cec0ebe2ee768cb919704510a9b33403b70e97a453d2b4d21635176386
2026-12-02 08:56:35 UTC  CROP  X01 X01_c01.jpg scan_box=656,1088,772,1142 size=700x326 on=G03
2026-12-02 08:56:35 UTC  CROP  X02 X02_c01.jpg scan_box=909,1788,1019,1845 size=700x363 on=G05
2026-12-02 08:56:35 UTC  CROP  X03 X03_c01.jpg scan_box=489,70,746,155 size=700x232 on=G01
2026-12-02 08:56:36 UTC  CROP  P34 P34_c01.jpg scan_box=117,326,256,456 size=700x655 on=G01
2026-12-02 08:59:16 UTC  APPLY  places=33 changed=16 page_sha256=1eec1128bb58e24f38ca2dc6f351ba16f1b9f5cd5dab60fead5de79f040623be answers_sha256=9ec331ab308b0f81de36cf54cb67e13e53e4d3b9d937d4d061c0c3cd41aa0d66 unknown_commands=0
2026-12-02 08:59:16 UTC  DONE  all conditions hold
2026-12-02 09:07:40 UTC  DONE  all conditions hold
```
