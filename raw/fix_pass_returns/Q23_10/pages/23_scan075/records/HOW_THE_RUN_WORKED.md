# How the run worked: Q23_10_23_075

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q23_10_23_075

Page: cote 23, scan 75. Written by tools/done.py from out/progress.log, 2026-12-02 12:21:50 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 28 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 30 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

28 places listed.

| by choice | places |
|---|---|
| a letter | 17 |
| mine | 4 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 3 |
| SENSE | 5 |
| SKELETON | 5 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 18 |
| low | 5 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 18 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:41:53 UTC  PLACES  places=28 pictures=5 his=0 placed_by_map=43
2026-12-02 11:43:34 UTC  CROP  P01 P01_c01.jpg scan_box=454,108,522,182 size=643x700
2026-12-02 11:43:34 UTC  CROP  P03 P03_c01.jpg scan_box=357,250,444,309 size=700x475
2026-12-02 11:43:35 UTC  CROP  P04 P04_c01.jpg scan_box=1199,225,1310,314 size=700x561
2026-12-02 11:43:35 UTC  CROP  P06 P06_c01.jpg scan_box=247,418,613,520 size=700x195
2026-12-02 11:43:35 UTC  CROP  P07 P07_c01.jpg scan_box=797,417,986,493 size=700x281
2026-12-02 11:43:35 UTC  CROP  P08 P08_c01.jpg scan_box=414,528,510,601 size=700x532
2026-12-02 11:43:35 UTC  CROP  P09 P09_c01.jpg scan_box=787,503,869,601 size=586x700
2026-12-02 11:43:36 UTC  CROP  P10 P10_c01.jpg scan_box=1229,507,1436,579 size=700x243
2026-12-02 11:43:36 UTC  CROP  P11 P11_c01.jpg scan_box=1254,569,1502,637 size=700x192
2026-12-02 11:43:36 UTC  CROP  P12 P12_c01.jpg scan_box=548,621,729,745 size=700x480
2026-12-02 11:44:41 UTC  CROP  P16 P16_c01.jpg scan_box=457,947,859,1081 size=700x233
2026-12-02 11:44:41 UTC  CROP  P17 P17_c01.jpg scan_box=1170,970,1251,1040 size=700x605
2026-12-02 11:44:42 UTC  CROP  P18 P18_c01.jpg scan_box=1263,1060,1371,1125 size=700x421
2026-12-02 11:44:42 UTC  CROP  P19 P19_c01.jpg scan_box=1417,1046,1500,1122 size=700x641
2026-12-02 11:44:42 UTC  CROP  P20 P20_c01.jpg scan_box=252,1122,953,1249 size=700x127
2026-12-02 11:44:42 UTC  CROP  P21 P21_c01.jpg scan_box=977,1143,1309,1248 size=700x221
2026-12-02 11:44:42 UTC  CROP  P22 P22_c01.jpg scan_box=384,1264,605,1347 size=700x263
2026-12-02 11:44:43 UTC  CROP  P24 P24_c01.jpg scan_box=433,1364,539,1439 size=700x495
2026-12-02 11:44:43 UTC  CROP  P26 P26_c01.jpg scan_box=688,1335,1041,1438 size=700x204
2026-12-02 11:44:43 UTC  CROP  P30 P30_c01.jpg scan_box=913,1425,1113,1505 size=700x280
2026-12-02 11:44:43 UTC  CROP  P31 P31_c01.jpg scan_box=1081,1476,1363,1555 size=700x196
2026-12-02 11:44:43 UTC  CROP  P32 P32_c01.jpg scan_box=558,1545,1139,1646 size=700x122
2026-12-02 11:44:44 UTC  CROP  P33 P33_c01.jpg scan_box=1005,1569,1339,1657 size=700x184
2026-12-02 11:44:44 UTC  CROP  P34 P34_c01.jpg scan_box=1323,1557,1554,1656 size=700x300
2026-12-02 11:44:44 UTC  CROP  P38 P38_c01.jpg scan_box=358,1870,499,1934 size=700x318
2026-12-02 11:44:44 UTC  CROP  P39 P39_c01.jpg scan_box=522,1862,748,1935 size=700x226
2026-12-02 11:44:44 UTC  CROP  P40 P40_c01.jpg scan_box=1056,1849,1194,1916 size=700x340
2026-12-02 11:44:45 UTC  CROP  P44 P44_c01.jpg scan_box=7,739,336,1194 size=506x700 on=page.jpg
2026-12-02 11:46:21 UTC  CROP  P22 P22_c02.jpg scan_box=499,1253,648,1342 size=700x418
2026-12-02 11:46:21 UTC  CROP  P38 P38_c02.jpg scan_box=358,1882,495,1975 size=700x475
2026-12-02 11:47:17 UTC  READINGS  places=28 letters=54 seen_sha256=8e8308b445cc39800e6eeede0d116f9a0c8adfe74581ccc72e349a032d41d31f
2026-12-02 11:49:16 UTC  CROP  X01 X01_c01.jpg scan_box=1350,570,1489,631 size=700x307 on=G01
2026-12-02 11:51:00 UTC  APPLY  places=28 changed=11 page_sha256=d562296f29ef3afa2a1725337457dfd7aa3cc0dd71a58e7485622448cab8cf58 answers_sha256=aefe801268b275e266a0b8cdd0058728328a9f843ccb35bfb5b03e74de7ad71b unknown_commands=0
2026-12-02 11:51:01 UTC  DONE  all conditions hold
2026-12-02 12:17:25 UTC  DONE  all conditions hold
2026-12-02 12:21:50 UTC  DONE  all conditions hold
```
