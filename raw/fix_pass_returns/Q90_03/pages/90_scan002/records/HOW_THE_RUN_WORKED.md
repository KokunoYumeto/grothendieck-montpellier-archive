# How the run worked: Q90_03_90_002

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q90_03_90_002

Page: cote 90, scan 2. Written by tools/done.py from out/progress.log, 2026-12-02 12:57:55 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 24 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

24 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 5 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 4 |
| SKELETON | 6 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 16 |
| low | 3 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 15 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:13:25 UTC  PLACES  places=24 pictures=4 his=0 placed_by_map=29
2026-12-02 12:15:18 UTC  CROP  P01 P01_c01.jpg scan_box=523,73,593,163 size=544x700
2026-12-02 12:15:19 UTC  CROP  P01 P01_c02.jpg scan_box=651,82,711,160 size=538x700
2026-12-02 12:15:19 UTC  CROP  P02 P02_c01.jpg scan_box=1230,317,1670,409 size=700x146 on=page.jpg
2026-12-02 12:15:19 UTC  CROP  P04 P04_c01.jpg scan_box=1215,482,1486,555 size=700x189
2026-12-02 12:15:19 UTC  CROP  P05 P05_c01.jpg scan_box=450,584,561,675 size=700x574
2026-12-02 12:15:20 UTC  CROP  P08 P08_c01.jpg scan_box=870,760,1085,831 size=700x231
2026-12-02 12:15:20 UTC  CROP  P09 P09_c01.jpg scan_box=221,875,766,963 size=700x113
2026-12-02 12:15:20 UTC  CROP  P12 P12_c01.jpg scan_box=406,1069,1266,1150 size=700x66 on=G03
2026-12-02 12:15:20 UTC  CROP  P13 P13_c01.jpg scan_box=595,1152,896,1239 size=700x202
2026-12-02 12:15:21 UTC  CROP  P13 P13_c02.jpg scan_box=860,1138,1395,1242 size=700x136
2026-12-02 12:15:21 UTC  CROP  P14 P14_c01.jpg scan_box=253,1297,435,1356 size=700x227
2026-12-02 12:15:21 UTC  CROP  P15 P15_c01.jpg scan_box=583,1266,1292,1335 size=700x68
2026-12-02 12:15:21 UTC  CROP  P16 P16_c01.jpg scan_box=323,1385,561,1449 size=700x188
2026-12-02 12:15:22 UTC  CROP  P17 P17_c01.jpg scan_box=548,1344,1089,1413 size=700x89
2026-12-02 12:15:22 UTC  CROP  P18 P18_c01.jpg scan_box=430,1424,662,1478 size=700x163
2026-12-02 12:15:22 UTC  CROP  P19 P19_c01.jpg scan_box=728,1417,855,1474 size=700x314
2026-12-02 12:15:22 UTC  CROP  P21 P21_c01.jpg scan_box=840,1474,1074,1538 size=700x191
2026-12-02 12:15:23 UTC  CROP  P24 P24_c01.jpg scan_box=1519,1473,1664,1531 size=700x280
2026-12-02 12:15:23 UTC  CROP  P25 P25_c01.jpg scan_box=1084,1517,1266,1619 size=700x392
2026-12-02 12:15:23 UTC  CROP  P26 P26_c01.jpg scan_box=1386,1557,1575,1627 size=700x259
2026-12-02 12:15:23 UTC  CROP  P27 P27_c01.jpg scan_box=301,1824,583,1906 size=700x204
2026-12-02 12:15:24 UTC  CROP  P28 P28_c01.jpg scan_box=1421,1803,1628,1852 size=700x166
2026-12-02 12:15:24 UTC  CROP  P29 P29_c01.jpg scan_box=1000,1865,1087,1904 size=700x314
2026-12-02 12:16:12 UTC  CROP  P24 P24_c02.jpg scan_box=1396,1520,1604,1575 size=700x185
2026-12-02 12:16:12 UTC  CROP  P25 P25_c02.jpg scan_box=1375,1539,1667,1631 size=700x221
2026-12-02 12:16:12 UTC  CROP  P31 P31_c01.jpg scan_box=1452,202,1601,336 size=700x630
2026-12-02 12:17:01 UTC  READINGS  places=24 letters=45 seen_sha256=e4bb514497ee4e3239615aacea31746cfe1e4079e7ef340d8dddebd19a2cdd0c
2026-12-02 12:18:24 UTC  CROP  P33 P33_c01.jpg scan_box=168,1035,237,1174 size=347x700
2026-12-02 12:18:24 UTC  CROP  P34 P34_c01.jpg scan_box=183,1303,256,1445 size=360x700
2026-12-02 12:18:24 UTC  CROP  X01 X01_c01.jpg scan_box=203,242,326,340 size=700x558 on=G01
2026-12-02 12:20:51 UTC  APPLY  places=24 changed=10 page_sha256=345ed9bddb6bef3d43788a90e447aa6e1fea2eb9a003fafcd8f65c654c1599ee answers_sha256=c8b1f4c8911ec0dece8b2f794fdc501e7d304239463c53dfdda97a39faf72ed9 unknown_commands=0
2026-12-02 12:20:51 UTC  DONE  all conditions hold
2026-12-02 12:52:35 UTC  DONE  all conditions hold
2026-12-02 12:57:55 UTC  DONE  all conditions hold
```
