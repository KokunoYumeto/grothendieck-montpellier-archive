# How the run worked: Q41_02_41_008

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q41_02_41_008

Page: cote 41, scan 8. Written by tools/done.py from out/progress.log, 2026-12-02 09:01:44 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 32 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 31 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

32 places listed.

| by choice | places |
|---|---|
| a letter | 17 |
| mine | 7 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 11 |
| PAGE | 4 |
| SKELETON | 8 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 21 |
| low | 5 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 19 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:16:45 UTC  PLACES  places=32 pictures=4 his=0 placed_by_map=35
2026-12-02 08:18:54 UTC  CROP  P02 P02_c01.jpg scan_box=1380,44,1647,117 size=700x191
2026-12-02 08:18:55 UTC  CROP  P03 P03_c01.jpg scan_box=1474,167,1656,227 size=700x231
2026-12-02 08:18:55 UTC  CROP  P04 P04_c01.jpg scan_box=738,234,1012,316 size=700x209
2026-12-02 08:18:55 UTC  CROP  P05 P05_c01.jpg scan_box=245,327,393,416 size=700x421
2026-12-02 08:18:55 UTC  CROP  P06 P06_c01.jpg scan_box=806,386,1086,464 size=700x195
2026-12-02 08:18:55 UTC  CROP  P07 P07_c01.jpg scan_box=318,490,538,582 size=700x293
2026-12-02 08:18:55 UTC  CROP  P08 P08_c01.jpg scan_box=761,491,852,556 size=700x500
2026-12-02 08:18:56 UTC  CROP  P09 P09_c01.jpg scan_box=1224,482,1348,548 size=700x373
2026-12-02 08:18:56 UTC  CROP  P10 P10_c01.jpg scan_box=496,557,883,645 size=700x159
2026-12-02 08:18:56 UTC  CROP  P11 P11_c01.jpg scan_box=1142,524,1266,594 size=700x395
2026-12-02 08:18:56 UTC  CROP  P12 P12_c01.jpg scan_box=1578,547,1662,622 size=700x625
2026-12-02 08:18:56 UTC  CROP  P13 P13_c01.jpg scan_box=927,670,1166,764 size=700x275
2026-12-02 08:18:56 UTC  CROP  P14 P14_c01.jpg scan_box=1243,658,1438,724 size=700x237
2026-12-02 08:18:57 UTC  CROP  P15 P15_c01.jpg scan_box=1120,759,1207,814 size=700x443
2026-12-02 08:18:57 UTC  CROP  P16 P16_c01.jpg scan_box=786,853,957,940 size=700x356
2026-12-02 08:18:57 UTC  CROP  P17 P17_c01.jpg scan_box=1179,795,1498,885 size=700x197
2026-12-02 08:18:57 UTC  CROP  P19 P19_c01.jpg scan_box=1157,909,1409,997 size=700x244
2026-12-02 08:18:57 UTC  CROP  P20 P20_c01.jpg scan_box=282,1011,589,1101 size=700x205
2026-12-02 08:18:57 UTC  CROP  P22 P22_c01.jpg scan_box=381,1122,507,1182 size=700x333
2026-12-02 08:18:58 UTC  CROP  P23 P23_c01.jpg scan_box=803,1116,893,1170 size=700x420
2026-12-02 08:18:58 UTC  CROP  P24 P24_c01.jpg scan_box=481,1279,677,1327 size=700x171
2026-12-02 08:18:58 UTC  CROP  P25 P25_c01.jpg scan_box=1012,1160,1531,1229 size=700x93
2026-12-02 08:18:58 UTC  CROP  P26 P26_c01.jpg scan_box=465,1348,630,1411 size=700x267
2026-12-02 08:18:58 UTC  CROP  P27 P27_c01.jpg scan_box=344,1418,424,1509 size=615x700
2026-12-02 08:18:58 UTC  CROP  P29 P29_c01.jpg scan_box=1015,1380,1201,1481 size=700x380
2026-12-02 08:18:59 UTC  CROP  P30 P30_c01.jpg scan_box=483,1520,728,1602 size=700x234
2026-12-02 08:18:59 UTC  CROP  P32 P32_c01.jpg scan_box=1536,1495,1625,1579 size=700x661
2026-12-02 08:18:59 UTC  CROP  P33 P33_c01.jpg scan_box=759,1564,1281,1667 size=700x138
2026-12-02 08:18:59 UTC  CROP  P34 P34_c01.jpg scan_box=350,1713,603,1790 size=700x213
2026-12-02 08:18:59 UTC  CROP  P35 P35_c01.jpg scan_box=642,1829,905,1912 size=700x221
2026-12-02 08:19:00 UTC  CROP  X01 X01_c01.jpg scan_box=275,883,376,947 size=700x444 on=G02
2026-12-02 08:20:04 UTC  READINGS  places=32 letters=64 seen_sha256=6732324486575b2383b84dbe5f0011ce9a0aecfc994d1d01bc397e067fdbeba6
2026-12-02 08:21:36 UTC  CROP  P35 P35_c02.jpg scan_box=958,1829,1079,1895 size=700x382
2026-12-02 08:21:36 UTC  CROP  P26 P26_c02.jpg scan_box=386,1330,437,1397 size=533x700
2026-12-02 08:21:36 UTC  CROP  P28 P28_c01.jpg scan_box=645,1403,947,1475 size=700x167
2026-12-02 08:23:51 UTC  APPLY  places=32 changed=13 page_sha256=cbddaaace62c61a45f76cdb085d886f57d7046473cbb063eeb47489f1fac585c answers_sha256=ca795111a0c067621a006c1f48265af8a51fa647f94ee8dee637b707f7528919 unknown_commands=0
2026-12-02 08:23:51 UTC  DONE  all conditions hold
2026-12-02 09:01:44 UTC  DONE  all conditions hold
```
