# How the run worked: Q46_02_46_062

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q46_02_46_062

Page: cote 46, scan 62. Written by tools/done.py from out/progress.log, 2026-12-03 12:19:35 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 29 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 7 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 7 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 19 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 12 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:10:20 UTC  PLACES  places=23 pictures=4 his=0 placed_by_map=34
2026-12-03 12:11:56 UTC  CROP  P03 P03_c01.jpg scan_box=1146,178,1373,261 size=700x256
2026-12-03 12:11:56 UTC  CROP  P05 P05_c01.jpg scan_box=378,238,686,333 size=700x216
2026-12-03 12:11:56 UTC  CROP  P06 P06_c01.jpg scan_box=719,274,847,348 size=700x405
2026-12-03 12:11:56 UTC  CROP  P08 P08_c01.jpg scan_box=1117,220,1536,306 size=700x144
2026-12-03 12:11:56 UTC  CROP  P10 P10_c01.jpg scan_box=826,373,1150,459 size=700x186
2026-12-03 12:11:57 UTC  CROP  P10 P10_c02.jpg scan_box=1148,378,1427,460 size=700x206
2026-12-03 12:11:57 UTC  CROP  P11 P11_c01.jpg scan_box=1498,392,1709,471 size=700x262
2026-12-03 12:11:57 UTC  CROP  P13 P13_c01.jpg scan_box=332,609,770,704 size=700x152
2026-12-03 12:11:57 UTC  CROP  P13 P13_c02.jpg scan_box=940,612,1400,709 size=700x148
2026-12-03 12:11:57 UTC  CROP  P16 P16_c01.jpg scan_box=292,831,610,945 size=700x251
2026-12-03 12:11:57 UTC  CROP  P17 P17_c01.jpg scan_box=324,967,538,1055 size=700x288
2026-12-03 12:11:58 UTC  CROP  P18 P18_c01.jpg scan_box=689,944,1429,1053 size=700x103
2026-12-03 12:11:58 UTC  CROP  P19 P19_c01.jpg scan_box=497,1068,712,1157 size=700x290
2026-12-03 12:11:58 UTC  CROP  P20 P20_c01.jpg scan_box=829,1064,1219,1151 size=700x156
2026-12-03 12:11:58 UTC  CROP  P22 P22_c01.jpg scan_box=1397,1165,1622,1251 size=700x268
2026-12-03 12:12:31 UTC  CROP  P24 P24_c01.jpg scan_box=570,1358,876,1438 size=700x183
2026-12-03 12:12:31 UTC  CROP  P24 P24_c02.jpg scan_box=881,1347,1196,1442 size=700x211
2026-12-03 12:12:31 UTC  CROP  P24 P24_c03.jpg scan_box=1192,1365,1630,1461 size=700x153
2026-12-03 12:12:31 UTC  CROP  P26 P26_c01.jpg scan_box=1049,1456,1313,1541 size=700x225
2026-12-03 12:12:31 UTC  CROP  P26 P26_c02.jpg scan_box=1308,1456,1652,1543 size=700x177
2026-12-03 12:12:31 UTC  CROP  P27 P27_c01.jpg scan_box=1065,1543,1350,1643 size=700x246
2026-12-03 12:12:32 UTC  CROP  P28 P28_c01.jpg scan_box=593,1653,682,1725 size=700x566
2026-12-03 12:12:32 UTC  CROP  P29 P29_c01.jpg scan_box=622,1754,945,1825 size=700x154
2026-12-03 12:12:32 UTC  CROP  P29 P29_c02.jpg scan_box=936,1740,1167,1835 size=700x288
2026-12-03 12:12:32 UTC  CROP  P29 P29_c03.jpg scan_box=1202,1753,1745,1845 size=700x119
2026-12-03 12:12:32 UTC  CROP  P30 P30_c01.jpg scan_box=467,1843,542,1913 size=700x653
2026-12-03 12:12:32 UTC  CROP  P33 P33_c01.jpg scan_box=986,1931,1407,2009 size=700x130
2026-12-03 12:12:32 UTC  CROP  P33 P33_c02.jpg scan_box=1403,1931,1695,2011 size=700x192
2026-12-03 12:12:33 UTC  CROP  P34 P34_c01.jpg scan_box=328,2117,649,2208 size=700x198
2026-12-03 12:13:28 UTC  READINGS  places=23 letters=45 seen_sha256=7a8c0a84eb56e1913ed205c49072ba3856997ab9e589546d31bb89d4b88a2500
2026-12-03 12:15:37 UTC  CROP  X01 X01_c01.jpg scan_box=397,1936,917,2011 size=700x101 on=G04
2026-12-03 12:19:11 UTC  APPLY  places=23 changed=9 page_sha256=e06db0135d37a0c8768e270c75d6563d2af4e050a447f62148aa2a06d245dd79 answers_sha256=f79557bd8f3dd0f689e7de45d7757e1f1faf6e15c1a6dc86f2b7cc14096e4088 unknown_commands=0
2026-12-03 12:19:11 UTC  DONE  all conditions hold
2026-12-03 12:19:35 UTC  DONE  all conditions hold
```
