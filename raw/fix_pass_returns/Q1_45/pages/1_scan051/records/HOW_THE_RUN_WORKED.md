# How the run worked: Q1_45_1_051

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q1_45_1_051

Page: cote 1, scan 51. Written by tools/done.py from out/progress.log, 2026-12-02 08:55:15 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 28 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

28 places listed.

| by choice | places |
|---|---|
| a letter | 20 |
| mine | 1 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 4 |
| SKELETON | 6 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 21 |
| low | 6 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 22 |
| kept, without a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:10:34 UTC  PLACES  places=28 pictures=5 his=0 placed_by_map=33
2026-12-02 08:12:24 UTC  CROP  P01 P01_c01.jpg scan_box=445,130,551,222 size=700x608
2026-12-02 08:12:24 UTC  CROP  P02 P02_c01.jpg scan_box=590,158,731,218 size=700x298
2026-12-02 08:12:24 UTC  CROP  P03 P03_c01.jpg scan_box=1304,146,1679,235 size=700x166
2026-12-02 08:12:24 UTC  CROP  P05 P05_c01.jpg scan_box=1285,250,1389,304 size=700x363
2026-12-02 08:12:24 UTC  CROP  P06 P06_c01.jpg scan_box=714,397,788,481 size=617x700
2026-12-02 08:12:24 UTC  CROP  P07 P07_c01.jpg scan_box=411,624,580,681 size=700x236
2026-12-02 08:12:24 UTC  CROP  P08 P08_c01.jpg scan_box=861,702,931,775 size=671x700
2026-12-02 08:12:25 UTC  CROP  P09 P09_c01.jpg scan_box=1253,798,1523,870 size=700x187
2026-12-02 08:12:25 UTC  CROP  P10 P10_c01.jpg scan_box=513,840,934,912 size=700x120
2026-12-02 08:12:25 UTC  CROP  P11 P11_c01.jpg scan_box=630,885,801,951 size=700x270
2026-12-02 08:12:25 UTC  CROP  P12 P12_c01.jpg scan_box=1340,880,1655,958 size=700x173
2026-12-02 08:12:25 UTC  CROP  P13 P13_c01.jpg scan_box=1388,970,1637,1035 size=700x183
2026-12-02 08:12:25 UTC  CROP  P14 P14_c01.jpg scan_box=1303,1086,1408,1143 size=700x380
2026-12-02 08:12:25 UTC  CROP  P15 P15_c01.jpg scan_box=1258,1138,1587,1222 size=700x179
2026-12-02 08:12:26 UTC  CROP  P16 P16_c01.jpg scan_box=681,1271,752,1352 size=614x700
2026-12-02 08:12:26 UTC  CROP  P17 P17_c01.jpg scan_box=815,1341,1089,1404 size=700x161
2026-12-02 08:12:26 UTC  CROP  P18 P18_c01.jpg scan_box=1245,1361,1422,1433 size=700x285
2026-12-02 08:12:26 UTC  CROP  P19 P19_c01.jpg scan_box=1221,1425,1610,1499 size=700x133
2026-12-02 08:12:26 UTC  CROP  P26 P26_c01.jpg scan_box=299,1552,677,1648 size=700x178
2026-12-02 08:12:26 UTC  CROP  P29 P29_c01.jpg scan_box=976,1757,1270,1814 size=700x136
2026-12-02 08:12:26 UTC  CROP  P30 P30_c01.jpg scan_box=1050,1810,1225,1888 size=700x312
2026-12-02 08:12:27 UTC  CROP  P31 P31_c01.jpg scan_box=661,1891,831,1939 size=700x198
2026-12-02 08:12:27 UTC  CROP  P33 P33_c01.jpg scan_box=669,1992,940,2087 size=700x245
2026-12-02 08:13:02 UTC  CROP  P06 P06_c02.jpg scan_box=582,399,723,497 size=700x487
2026-12-02 08:13:02 UTC  CROP  P13 P13_c02.jpg scan_box=1044,948,1368,1035 size=700x188
2026-12-02 08:13:02 UTC  CROP  P23 P23_c01.jpg scan_box=1119,1485,1217,1548 size=700x450
2026-12-02 08:13:52 UTC  READINGS  places=28 letters=56 seen_sha256=8a14ac16f625d9e6dc4f18d1a4e5b31f9fcf001ec0b80ab17bca30c9141f0544
2026-12-02 08:16:23 UTC  APPLY  places=28 changed=2 page_sha256=643a7ff7e33f42a542aaa276527467c43df2eaacaee85b7de0c4fb2bd36f3084 answers_sha256=d7e51f6941707019ece0d506f92a2c9337e2ed860205d9c538653d735e2ddb84 unknown_commands=0
2026-12-02 08:16:23 UTC  DONE  all conditions hold
2026-12-02 08:55:15 UTC  DONE  all conditions hold
```
