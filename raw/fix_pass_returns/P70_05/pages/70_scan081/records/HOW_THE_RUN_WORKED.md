# How the run worked: P70_05_70_081

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P70_05_70_081

Page: cote 70, scan 81. Written by tools/done.py from out/progress.log, 2026-12-02 08:30:59 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 30 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 5 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 5 |
| SKELETON | 1 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 8 |
| low | 2 |
| medium | 10 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-01 18:41:21 UTC  PLACES  places=20 pictures=5 his=0 placed_by_map=20
2026-12-01 18:42:38 UTC  CROP  P02 P02_c01.jpg scan_box=596,171,973,267 size=700x178
2026-12-01 18:42:38 UTC  CROP  P02 P02_c02.jpg scan_box=312,429,718,518 size=700x153
2026-12-01 18:42:39 UTC  CROP  P02 P02_c03.jpg scan_box=199,525,308,625 size=700x642
2026-12-01 18:42:39 UTC  CROP  P03 P03_c01.jpg scan_box=1010,283,1440,458 size=700x285
2026-12-01 18:42:39 UTC  CROP  P03 P03_c02.jpg scan_box=1023,446,1520,539 size=700x131
2026-12-01 18:42:40 UTC  CROP  P04 P04_c01.jpg scan_box=1079,496,1373,565 size=700x164
2026-12-01 18:42:40 UTC  CROP  P05 P05_c01.jpg scan_box=313,710,428,818 size=700x657
2026-12-01 18:42:40 UTC  CROP  P06 P06_c01.jpg scan_box=93,1005,470,1099 size=700x175 on=G03
2026-12-01 18:42:40 UTC  CROP  P06 P06_c02.jpg scan_box=1052,783,1414,895 size=700x217
2026-12-01 18:42:41 UTC  CROP  P07 P07_c01.jpg scan_box=1170,945,1467,1097 size=700x358 on=G03
2026-12-01 18:42:41 UTC  CROP  P08 P08_c01.jpg scan_box=315,1090,691,1282 size=700x357
2026-12-01 18:42:41 UTC  CROP  P09 P09_c01.jpg scan_box=744,1261,941,1352 size=700x323
2026-12-01 18:42:42 UTC  CROP  P09 P09_c02.jpg scan_box=808,1348,1290,1466 size=700x171
2026-12-01 18:42:42 UTC  CROP  P10 P10_c01.jpg scan_box=593,1450,967,1539 size=700x167
2026-12-01 18:42:43 UTC  CROP  P11 P11_c01.jpg scan_box=515,1543,934,1654 size=700x185
2026-12-01 18:42:44 UTC  CROP  P11 P11_c02.jpg scan_box=541,1658,901,1780 size=700x237
2026-12-01 18:42:45 UTC  CROP  P12 P12_c01.jpg scan_box=174,1546,622,1800 size=700x397 on=page.jpg
2026-12-01 18:42:46 UTC  CROP  P13 P13_c01.jpg scan_box=138,1760,400,2168 size=450x700 on=page.jpg
2026-12-01 18:42:46 UTC  CROP  P15 P15_c01.jpg scan_box=1023,1196,1389,1271 size=700x143
2026-12-01 18:42:46 UTC  CROP  P15 P15_c02.jpg scan_box=1288,1334,1718,1443 size=700x177
2026-12-01 18:42:47 UTC  CROP  P16 P16_c01.jpg scan_box=1051,1558,1248,1629 size=700x252
2026-12-01 18:42:47 UTC  CROP  P16 P16_c02.jpg scan_box=1327,1560,1696,1696 size=700x258
2026-12-01 18:42:47 UTC  CROP  P17 P17_c01.jpg scan_box=1263,1785,1711,1960 size=700x273
2026-12-01 18:42:48 UTC  CROP  P18 P18_c01.jpg scan_box=994,1998,1452,2087 size=700x136
2026-12-01 18:42:48 UTC  CROP  P19 P19_c01.jpg scan_box=393,2073,664,2223 size=700x387
2026-12-01 18:42:49 UTC  CROP  P19 P19_c02.jpg scan_box=756,2087,1087,2214 size=700x269
2026-12-01 18:42:49 UTC  CROP  P20 P20_c01.jpg scan_box=1147,2076,1513,2154 size=700x149
2026-12-01 18:42:49 UTC  CROP  P20 P20_c02.jpg scan_box=1140,2143,1708,2211 size=700x84
2026-12-01 18:42:50 UTC  CROP  P21 P21_c01.jpg scan_box=1409,91,1728,471 size=588x700 on=G01
2026-12-01 18:42:50 UTC  CROP  P22 P22_c01.jpg scan_box=1324,574,1666,723 size=700x305 on=G02
2026-12-01 18:43:59 UTC  READINGS  places=20 letters=38 seen_sha256=66ac4b1dcf8c8a3201dc4ec0e3725748c2d0f7b29a424cfe561a033f5a3b7bf3
2026-12-02 07:58:43 UTC  CROP  P03 P03_c03.jpg scan_box=1108,453,1224,564 size=700x670
2026-12-02 07:58:43 UTC  CROP  P20 P20_c03.jpg scan_box=1658,2135,1731,2236 size=506x700
2026-12-02 08:01:22 UTC  APPLY  places=20 changed=13 page_sha256=8492ec402883cc80569498169d7d9335542738bcb39ac40a28b49bae39d642ef answers_sha256=14c1230170f0e2a3b0948284fcdbb76d310d9fedaaa7eef3b232ee391e82e857 unknown_commands=0
2026-12-02 08:01:22 UTC  DONE  all conditions hold
2026-12-02 08:17:12 UTC  DONE  all conditions hold
2026-12-02 08:30:00 UTC  DONE  all conditions hold
2026-12-02 08:30:59 UTC  DONE  all conditions hold
```
