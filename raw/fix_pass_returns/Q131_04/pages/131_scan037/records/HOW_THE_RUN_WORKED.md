# How the run worked: Q131_04_131_037

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q131_04_131_037

Page: cote 131, scan 37. Written by tools/done.py from out/progress.log, 2026-12-02 09:37:05 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 28 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 30 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

28 places listed.

| by choice | places |
|---|---|
| a letter | 16 |
| mine | 6 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 13 |

| confidence | places |
|---|---|
| high | 19 |
| low | 4 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 14 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:24:03 UTC  PLACES  places=28 pictures=4 his=0 placed_by_map=36
2026-12-02 09:26:32 UTC  CROP  P01 P01_c01.jpg scan_box=982,121,1080,176 size=700x393
2026-12-02 09:26:33 UTC  CROP  P03 P03_c01.jpg scan_box=1106,193,1224,281 size=700x522
2026-12-02 09:26:33 UTC  CROP  P05 P05_c01.jpg scan_box=1337,202,1547,280 size=700x260
2026-12-02 09:26:33 UTC  CROP  P07 P07_c01.jpg scan_box=1157,278,1494,367 size=700x185
2026-12-02 09:26:33 UTC  CROP  P08 P08_c01.jpg scan_box=694,362,1054,444 size=700x159
2026-12-02 09:26:33 UTC  CROP  P09 P09_c01.jpg scan_box=785,447,1054,562 size=700x299
2026-12-02 09:26:33 UTC  CROP  P09 P09_c02.jpg scan_box=1067,456,1331,550 size=700x249
2026-12-02 09:26:34 UTC  CROP  P10 P10_c01.jpg scan_box=1305,535,1464,629 size=700x414
2026-12-02 09:26:34 UTC  CROP  P11 P11_c01.jpg scan_box=514,661,591,746 size=634x700
2026-12-02 09:26:34 UTC  CROP  P14 P14_c01.jpg scan_box=631,840,760,951 size=700x602
2026-12-02 09:26:34 UTC  CROP  P15 P15_c01.jpg scan_box=1087,977,1200,1068 size=700x564
2026-12-02 09:26:34 UTC  CROP  P17 P17_c01.jpg scan_box=1327,1078,1558,1143 size=700x197
2026-12-02 09:26:34 UTC  CROP  P18 P18_c01.jpg scan_box=1118,1187,1374,1264 size=700x211
2026-12-02 09:26:34 UTC  CROP  P19 P19_c01.jpg scan_box=282,1297,564,1390 size=700x231
2026-12-02 09:26:35 UTC  CROP  P20 P20_c01.jpg scan_box=646,1283,761,1360 size=700x469
2026-12-02 09:26:35 UTC  CROP  P22 P22_c01.jpg scan_box=793,1452,1586,1564 size=700x99
2026-12-02 09:26:35 UTC  CROP  P23 P23_c01.jpg scan_box=1096,1536,1175,1626 size=614x700
2026-12-02 09:26:35 UTC  CROP  P24 P24_c01.jpg scan_box=298,1651,652,1738 size=700x172
2026-12-02 09:26:35 UTC  CROP  P25 P25_c01.jpg scan_box=1294,1627,1457,1712 size=700x365
2026-12-02 09:26:35 UTC  CROP  P26 P26_c01.jpg scan_box=485,1744,579,1805 size=700x454
2026-12-02 09:26:35 UTC  CROP  P27 P27_c01.jpg scan_box=356,1818,676,1915 size=700x212
2026-12-02 09:26:36 UTC  CROP  P27 P27_c02.jpg scan_box=862,1776,1239,1874 size=700x182
2026-12-02 09:26:36 UTC  CROP  P29 P29_c01.jpg scan_box=920,1904,1052,1959 size=700x292
2026-12-02 09:26:36 UTC  CROP  P31 P31_c01.jpg scan_box=544,1978,618,2056 size=664x700
2026-12-02 09:26:36 UTC  CROP  P32 P32_c01.jpg scan_box=642,1975,760,2052 size=700x457
2026-12-02 09:26:36 UTC  CROP  P33 P33_c01.jpg scan_box=774,1975,1014,2061 size=700x251
2026-12-02 09:26:36 UTC  CROP  P34 P34_c01.jpg scan_box=1220,1976,1346,2047 size=700x394
2026-12-02 09:26:36 UTC  CROP  P35 P35_c01.jpg scan_box=780,2056,886,2126 size=700x462
2026-12-02 09:26:37 UTC  CROP  P35 P35_c02.jpg scan_box=1013,2052,1177,2126 size=700x316
2026-12-02 09:26:37 UTC  CROP  P36 P36_c01.jpg scan_box=1482,2021,1604,2132 size=700x637
2026-12-02 09:29:20 UTC  READINGS  places=28 letters=56 seen_sha256=0f92b00245829d3fe07d5a03cf701e9d975a9caae6dc7123b88d04e2d4510451
2026-12-02 09:31:04 UTC  CROP  X01 X01_c01.jpg scan_box=402,172,503,268 size=700x665 on=G01
2026-12-02 09:31:05 UTC  CROP  X02 X02_c01.jpg scan_box=649,1076,991,1156 size=700x164 on=G02
2026-12-02 09:33:46 UTC  APPLY  places=28 changed=15 page_sha256=28956a2d73fc5cee50990e00be8b945be9bda3316c297e1fb9742ee22f12015d answers_sha256=18d29179227127a2981f93cc1a4ce59d67766bcbef28abec6d4fcb706ec3e99c unknown_commands=0
2026-12-02 09:33:46 UTC  DONE  all conditions hold
2026-12-02 09:36:35 UTC  APPLY  places=28 changed=15 page_sha256=28956a2d73fc5cee50990e00be8b945be9bda3316c297e1fb9742ee22f12015d answers_sha256=901e856a05dd9d6d88e51b48570ff032aa4853cd3b3abc2ebe07a8f2f60f4e16 unknown_commands=0
2026-12-02 09:36:35 UTC  DONE  all conditions hold
2026-12-02 09:37:05 UTC  DONE  all conditions hold
```
