# How the run worked: Q121_08_121_063

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q121_08_121_063

Page: cote 121, scan 63. Written by tools/done.py from out/progress.log, 2026-12-02 09:03:15 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 35 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 40 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

35 places listed.

| by choice | places |
|---|---|
| a letter | 17 |
| mine | 8 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 9 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 5 |
| STROKE | 17 |

| confidence | places |
|---|---|
| high | 23 |
| low | 2 |
| medium | 10 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 21 |
| changed, without a close-up | 1 |
| kept, on a close-up | 16 |

Changed without a close-up: X01 (none (G01 x1.00)).

## The log

```
2026-12-02 08:50:07 UTC  PLACES  places=35 pictures=6 his=0 placed_by_map=54
2026-12-02 08:52:10 UTC  CROP  P01 P01_c01.jpg scan_box=888,39,966,94 size=700x494
2026-12-02 08:52:10 UTC  CROP  P02 P02_c01.jpg scan_box=1036,39,1120,98 size=700x492
2026-12-02 08:52:11 UTC  CROP  P04 P04_c01.jpg scan_box=505,296,1093,397 size=700x120
2026-12-02 08:52:11 UTC  CROP  P04 P04_c02.jpg scan_box=1171,283,1341,374 size=700x375
2026-12-02 08:52:11 UTC  CROP  P06 P06_c01.jpg scan_box=1295,381,1405,455 size=700x471
2026-12-02 08:52:11 UTC  CROP  P09 P09_c01.jpg scan_box=894,518,1244,585 size=700x134
2026-12-02 08:52:11 UTC  CROP  P11 P11_c01.jpg scan_box=628,592,935,680 size=700x201
2026-12-02 08:52:11 UTC  CROP  P11 P11_c02.jpg scan_box=868,600,1272,685 size=700x147
2026-12-02 08:52:12 UTC  CROP  P12 P12_c01.jpg scan_box=1286,588,1463,662 size=700x293
2026-12-02 08:52:12 UTC  CROP  P13 P13_c01.jpg scan_box=1075,640,1430,719 size=700x156
2026-12-02 08:52:12 UTC  CROP  P14 P14_c01.jpg scan_box=1446,640,1554,706 size=700x428
2026-12-02 08:52:12 UTC  CROP  P16 P16_c01.jpg scan_box=1155,723,1312,771 size=700x214
2026-12-02 08:52:12 UTC  CROP  P17 P17_c01.jpg scan_box=415,756,1253,817 size=700x51
2026-12-02 08:52:12 UTC  CROP  P18 P18_c01.jpg scan_box=332,803,416,878 size=700x625
2026-12-02 08:52:13 UTC  CROP  P19 P19_c01.jpg scan_box=934,795,1283,858 size=700x126
2026-12-02 08:52:13 UTC  CROP  P20 P20_c01.jpg scan_box=1398,794,1540,858 size=700x315
2026-12-02 08:52:13 UTC  CROP  P22 P22_c01.jpg scan_box=1125,871,1330,937 size=700x225
2026-12-02 08:52:13 UTC  CROP  P24 P24_c01.jpg scan_box=801,890,1599,985 size=700x83
2026-12-02 08:52:13 UTC  CROP  P27 P27_c01.jpg scan_box=736,968,1101,1048 size=700x153
2026-12-02 08:52:13 UTC  CROP  P28 P28_c01.jpg scan_box=450,1035,554,1106 size=700x478
2026-12-02 08:52:13 UTC  CROP  P29 P29_c01.jpg scan_box=535,1100,878,1170 size=700x143
2026-12-02 08:52:14 UTC  CROP  P30 P30_c01.jpg scan_box=710,1180,1070,1273 size=700x181
2026-12-02 08:52:14 UTC  CROP  P32 P32_c01.jpg scan_box=436,1250,590,1345 size=700x432
2026-12-02 08:52:14 UTC  CROP  P33 P33_c01.jpg scan_box=583,1252,1161,1315 size=700x76
2026-12-02 08:52:14 UTC  CROP  P36 P36_c01.jpg scan_box=1438,1337,1628,1413 size=700x280
2026-12-02 08:52:14 UTC  CROP  P37 P37_c01.jpg scan_box=726,1416,1182,1518 size=700x157
2026-12-02 08:52:14 UTC  CROP  P38 P38_c01.jpg scan_box=697,1478,887,1573 size=700x350
2026-12-02 08:52:15 UTC  CROP  P39 P39_c01.jpg scan_box=401,1567,1088,1660 size=700x95
2026-12-02 08:52:15 UTC  CROP  P44 P44_c01.jpg scan_box=777,1741,1125,1812 size=700x143
2026-12-02 08:52:15 UTC  CROP  P45 P45_c01.jpg scan_box=422,1828,691,1883 size=700x143
2026-12-02 08:52:15 UTC  CROP  P46 P46_c01.jpg scan_box=344,1872,1058,1973 size=700x99
2026-12-02 08:52:15 UTC  CROP  P47 P47_c01.jpg scan_box=648,1901,910,2014 size=700x302
2026-12-02 08:52:15 UTC  CROP  P48 P48_c01.jpg scan_box=846,1934,1204,2018 size=700x164
2026-12-02 08:52:15 UTC  CROP  P50 P50_c01.jpg scan_box=732,1982,1000,2082 size=700x261
2026-12-02 08:52:16 UTC  CROP  P51 P51_c01.jpg scan_box=1024,1979,1279,2053 size=700x203
2026-12-02 08:52:16 UTC  CROP  P53 P53_c01.jpg scan_box=376,2064,954,2135 size=700x86
2026-12-02 08:52:16 UTC  CROP  P54 P54_c01.jpg scan_box=809,2132,1406,2198 size=700x77
2026-12-02 08:54:29 UTC  CROP  P35 P35_c01.jpg scan_box=1225,1313,1411,1408 size=700x358 on=G04
2026-12-02 08:54:29 UTC  CROP  P17 P17_c02.jpg scan_box=937,757,1244,822 size=700x148
2026-12-02 08:54:29 UTC  CROP  P22 P22_c02.jpg scan_box=975,876,1152,942 size=700x261
2026-12-02 08:55:28 UTC  READINGS  places=35 letters=69 seen_sha256=e9e70aabf967f543c4f8341bc88ebeaf906c5b2d11a4e171b0932d4df4abb215
2026-12-02 08:58:47 UTC  CROP  X02 X02_c01.jpg scan_box=630,1318,952,1417 size=700x215 on=G04
2026-12-02 08:58:47 UTC  CROP  X03 X03_c01.jpg scan_box=1226,1550,1401,1646 size=700x384 on=G05
2026-12-02 09:00:59 UTC  APPLY  places=35 changed=22 page_sha256=79619f8338ec6bb8ae94050519ed0619fcfa3d68b660a1561e4b65f4f674178e answers_sha256=2fa9477885917c3ded78a297112ea04dbf0d5ba5171883b9e0bf37fd1314ee4a unknown_commands=0
2026-12-02 09:00:59 UTC  DONE  all conditions hold
2026-12-02 09:03:15 UTC  DONE  all conditions hold
```
