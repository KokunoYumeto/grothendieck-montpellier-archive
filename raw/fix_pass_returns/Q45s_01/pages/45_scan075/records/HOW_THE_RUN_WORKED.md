# How the run worked: Q45s_01_45_075

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q45s_01_45_075

Page: cote 45, scan 75. Written by tools/done.py from out/progress.log, 2026-12-02 16:10:17 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 6 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| SENSE | 4 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 13 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 13 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:53:33 UTC  PLACES  places=20 pictures=7 his=0 placed_by_map=22
2026-12-02 15:55:21 UTC  CROP  P01 P01_c01.jpg scan_box=432,309,705,365 size=700x144
2026-12-02 15:55:22 UTC  CROP  P02 P02_c01.jpg scan_box=1257,535,1484,595 size=700x185
2026-12-02 15:55:22 UTC  CROP  P03 P03_c01.jpg scan_box=269,654,314,699 size=700x700
2026-12-02 15:55:23 UTC  CROP  P05 P05_c01.jpg scan_box=1070,711,1177,761 size=700x327
2026-12-02 15:55:23 UTC  CROP  P06 P06_c01.jpg scan_box=622,752,1132,808 size=700x77
2026-12-02 15:55:23 UTC  CROP  P07 P07_c01.jpg scan_box=299,807,386,858 size=700x410
2026-12-02 15:55:24 UTC  CROP  P08 P08_c01.jpg scan_box=743,984,899,1052 size=700x305
2026-12-02 15:55:24 UTC  CROP  P09 P09_c01.jpg scan_box=1372,986,1486,1053 size=700x411
2026-12-02 15:55:25 UTC  CROP  P10 P10_c01.jpg scan_box=385,1097,497,1158 size=700x381
2026-12-02 15:55:25 UTC  CROP  P11 P11_c01.jpg scan_box=592,1095,641,1136 size=700x586
2026-12-02 15:55:25 UTC  CROP  P12 P12_c01.jpg scan_box=596,1136,951,1210 size=700x146
2026-12-02 15:55:26 UTC  CROP  P13 P13_c01.jpg scan_box=988,1136,1398,1212 size=700x130
2026-12-02 15:55:26 UTC  CROP  P14 P14_c01.jpg scan_box=1245,1191,1584,1271 size=700x165
2026-12-02 15:55:27 UTC  CROP  P15 P15_c01.jpg scan_box=359,1413,447,1461 size=700x382
2026-12-02 15:55:27 UTC  CROP  P16 P16_c01.jpg scan_box=773,1461,897,1522 size=700x344
2026-12-02 15:55:28 UTC  CROP  P17 P17_c01.jpg scan_box=205,1564,497,1621 size=700x137
2026-12-02 15:55:28 UTC  CROP  P18 P18_c01.jpg scan_box=1128,1565,1183,1635 size=550x700
2026-12-02 15:55:28 UTC  CROP  P19 P19_c01.jpg scan_box=1360,1630,1420,1692 size=677x700
2026-12-02 15:55:29 UTC  CROP  P20 P20_c01.jpg scan_box=1395,1690,1475,1740 size=700x438
2026-12-02 15:55:29 UTC  CROP  P21 P21_c01.jpg scan_box=207,1777,432,1837 size=700x187
2026-12-02 15:55:30 UTC  CROP  P22 P22_c01.jpg scan_box=1045,1789,1120,1855 size=700x616
2026-12-02 15:57:17 UTC  CROP  P13 P13_c02.jpg scan_box=1226,1137,1286,1194 size=700x665 on=G05
2026-12-02 15:58:50 UTC  READINGS  places=20 letters=35 seen_sha256=bd892f6e9599bed757594729c5e4ee707e52689aaa7adf4928fa20c5a4e7812c
2026-12-02 15:59:16 UTC  CROP  X01 X01_c01.jpg scan_box=386,985,527,1038 size=700x263 on=G04
2026-12-02 15:59:17 UTC  CROP  X02 X02_c01.jpg scan_box=1035,986,1172,1039 size=700x271 on=G04
2026-12-02 15:59:17 UTC  CROP  X03 X03_c01.jpg scan_box=1086,1250,1252,1303 size=700x223 on=G05
2026-12-02 16:10:17 UTC  APPLY  places=20 changed=10 page_sha256=1628a37eea57da9ade5ea33127eb0337fa81284537c188e7605fcd1cc2a5080f answers_sha256=144e3ac77854a8f2edd5f601372bff320f1f3e722d3ddc522b2307c2b8999246 unknown_commands=0
2026-12-02 16:10:17 UTC  DONE  all conditions hold
```
