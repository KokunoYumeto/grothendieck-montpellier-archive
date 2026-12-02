# How the run worked: Q98_01_98_011

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q98_01_98_011

Page: cote 98, scan 11. Written by tools/done.py from out/progress.log, 2026-12-02 10:11:21 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 35 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 40 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

35 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 13 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 12 |
| PAGE | 3 |
| SENSE | 4 |
| SKELETON | 5 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 23 |
| low | 5 |
| medium | 7 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 25 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:54:01 UTC  PLACES  places=35 pictures=6 his=0 placed_by_map=39
2026-12-02 09:56:32 UTC  CROP  P01 P01_c01.jpg scan_box=798,71,1298,146 size=700x105
2026-12-02 09:56:32 UTC  CROP  P02 P02_c01.jpg scan_box=590,125,1248,222 size=700x103
2026-12-02 09:56:32 UTC  CROP  P03 P03_c01.jpg scan_box=206,257,716,326 size=700x95
2026-12-02 09:56:32 UTC  CROP  P04 P04_c01.jpg scan_box=717,212,1269,282 size=700x89
2026-12-02 09:56:32 UTC  CROP  P05 P05_c01.jpg scan_box=694,320,888,387 size=700x242
2026-12-02 09:56:32 UTC  CROP  P08 P08_c01.jpg scan_box=973,510,1320,595 size=700x171
2026-12-02 09:56:32 UTC  CROP  P10 P10_c01.jpg scan_box=1302,597,1724,678 size=700x134
2026-12-02 09:56:33 UTC  CROP  P11 P11_c01.jpg scan_box=355,672,671,734 size=700x137
2026-12-02 09:56:33 UTC  CROP  P12 P12_c01.jpg scan_box=864,658,1171,723 size=700x148
2026-12-02 09:56:33 UTC  CROP  P13 P13_c01.jpg scan_box=1174,652,1731,745 size=700x117
2026-12-02 09:56:33 UTC  CROP  P14 P14_c01.jpg scan_box=973,712,1713,805 size=700x88
2026-12-02 09:56:33 UTC  CROP  P14 P14_c02.jpg scan_box=218,818,571,870 size=700x103
2026-12-02 09:56:33 UTC  CROP  P15 P15_c01.jpg scan_box=867,763,1242,857 size=700x175
2026-12-02 09:56:33 UTC  CROP  P16 P16_c01.jpg scan_box=1378,770,1733,849 size=700x156
2026-12-02 09:56:34 UTC  CROP  P18 P18_c01.jpg scan_box=1055,825,1632,902 size=700x93
2026-12-02 09:56:34 UTC  CROP  P19 P19_c01.jpg scan_box=343,943,570,1006 size=700x194
2026-12-02 09:57:32 UTC  CROP  P20 P20_c01.jpg scan_box=366,1086,734,1158 size=700x137
2026-12-02 09:57:32 UTC  CROP  P21 P21_c01.jpg scan_box=466,1245,883,1318 size=700x123
2026-12-02 09:57:32 UTC  CROP  P22 P22_c01.jpg scan_box=1157,1204,1417,1276 size=700x194
2026-12-02 09:57:33 UTC  CROP  P23 P23_c01.jpg scan_box=1553,1196,1689,1281 size=700x438
2026-12-02 09:57:33 UTC  CROP  P24 P24_c01.jpg scan_box=959,1271,1281,1365 size=700x204
2026-12-02 09:57:33 UTC  CROP  P25 P25_c01.jpg scan_box=1269,1292,1343,1357 size=700x615
2026-12-02 09:57:33 UTC  CROP  P26 P26_c01.jpg scan_box=1442,1295,1680,1364 size=700x203
2026-12-02 09:57:33 UTC  CROP  P27 P27_c01.jpg scan_box=345,1370,934,1469 size=700x118
2026-12-02 09:57:33 UTC  CROP  P29 P29_c01.jpg scan_box=1022,1432,1380,1513 size=700x158
2026-12-02 09:57:33 UTC  CROP  P30 P30_c01.jpg scan_box=693,1536,1119,1659 size=700x202
2026-12-02 09:57:34 UTC  CROP  P32 P32_c01.jpg scan_box=632,1703,764,1759 size=700x297
2026-12-02 09:57:34 UTC  CROP  P33 P33_c01.jpg scan_box=1327,1672,1541,1742 size=700x229
2026-12-02 09:57:34 UTC  CROP  P34 P34_c01.jpg scan_box=1488,1596,1724,1752 size=700x463
2026-12-02 09:57:34 UTC  CROP  P35 P35_c01.jpg scan_box=1570,1687,1732,1755 size=700x294
2026-12-02 09:57:34 UTC  CROP  P36 P36_c01.jpg scan_box=1138,1746,1450,1849 size=700x231
2026-12-02 09:57:34 UTC  CROP  P36 P36_c02.jpg scan_box=1490,1740,1715,1837 size=700x302
2026-12-02 09:57:34 UTC  CROP  P37 P37_c01.jpg scan_box=308,1843,734,1942 size=700x163
2026-12-02 09:57:35 UTC  CROP  P38 P38_c01.jpg scan_box=492,2017,809,2106 size=700x197
2026-12-02 09:57:35 UTC  CROP  P39 P39_c01.jpg scan_box=501,2096,645,2159 size=700x306
2026-12-02 09:57:35 UTC  CROP  P11 P11_c02.jpg scan_box=353,708,675,777 size=700x150
2026-12-02 09:57:35 UTC  CROP  P14 P14_c03.jpg scan_box=1362,724,1719,798 size=700x145
2026-12-02 09:59:12 UTC  CROP  P13 P13_c02.jpg scan_box=1336,687,1735,767 size=700x140
2026-12-02 09:59:12 UTC  CROP  P17 P17_c01.jpg scan_box=232,806,570,909 size=700x213 on=G03
2026-12-02 09:59:12 UTC  CROP  P40 P40_c01.jpg scan_box=1663,721,1759,869 size=454x700 on=page.jpg
2026-12-02 10:01:02 UTC  READINGS  places=35 letters=68 seen_sha256=fbe64a9beb7a6d83d9bc553f21dfe411ca46daeaae760a87e4caf96e6c5986b5
2026-12-02 10:06:30 UTC  APPLY  places=35 changed=25 page_sha256=40a6933e48c53c1f583cc38f0e6557f3b6b269ffbe42a23e2a1d5071fa94179f answers_sha256=717c2501071e7820da6dacabbb8611a1dcbfd68203cc58f22dfe8b31340617d6 unknown_commands=0
2026-12-02 10:06:30 UTC  DONE  all conditions hold
2026-12-02 10:11:21 UTC  DONE  all conditions hold
```
