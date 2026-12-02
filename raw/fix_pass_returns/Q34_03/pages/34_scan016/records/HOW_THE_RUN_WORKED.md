# How the run worked: Q34_03_34_016

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q34_03_34_016

Page: cote 34, scan 16. Written by tools/done.py from out/progress.log, 2026-12-02 12:13:41 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 29 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 32 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

29 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 9 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 2 |
| SKELETON | 3 |
| STROKE | 16 |

| confidence | places |
|---|---|
| high | 23 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 17 |
| changed, without a close-up | 1 |
| kept, on a close-up | 13 |
| kept, without a close-up | 1 |

Changed without a close-up: P21 (none (G04 x0.73)).

## The log

```
2026-12-02 11:55:17 UTC  PLACES  places=29 pictures=5 his=0 placed_by_map=41
2026-12-02 11:57:36 UTC  CROP  P01 P01_c01.jpg scan_box=220,34,335,110 size=700x463
2026-12-02 11:57:36 UTC  CROP  P03 P03_c01.jpg scan_box=457,118,590,175 size=700x300
2026-12-02 11:57:37 UTC  CROP  P09 P09_c01.jpg scan_box=264,417,527,482 size=700x173
2026-12-02 11:57:37 UTC  CROP  P10 P10_c01.jpg scan_box=525,378,697,462 size=700x342
2026-12-02 11:57:38 UTC  CROP  P11 P11_c01.jpg scan_box=1182,380,1278,444 size=700x467
2026-12-02 11:57:38 UTC  CROP  P12 P12_c01.jpg scan_box=1269,351,1524,416 size=700x178
2026-12-02 11:57:39 UTC  CROP  P14 P14_c01.jpg scan_box=582,522,777,589 size=700x241
2026-12-02 11:57:39 UTC  CROP  P15 P15_c01.jpg scan_box=257,608,602,673 size=700x132
2026-12-02 11:57:40 UTC  CROP  P16 P16_c01.jpg scan_box=280,670,435,737 size=700x303
2026-12-02 11:57:40 UTC  CROP  P16 P16_c02.jpg scan_box=586,675,907,740 size=700x142
2026-12-02 11:57:41 UTC  CROP  P18 P18_c01.jpg scan_box=817,800,1042,907 size=700x333
2026-12-02 11:57:41 UTC  CROP  P19 P19_c01.jpg scan_box=884,853,990,915 size=700x409
2026-12-02 11:57:42 UTC  CROP  P20 P20_c01.jpg scan_box=732,931,918,1062 size=700x493
2026-12-02 11:57:42 UTC  CROP  P20 P20_c02.jpg scan_box=246,1008,405,1099 size=700x401
2026-12-02 11:57:43 UTC  CROP  P22 P22_c01.jpg scan_box=1476,1026,1661,1102 size=700x288
2026-12-02 11:57:43 UTC  CROP  P24 P24_c01.jpg scan_box=776,1168,894,1258 size=700x534
2026-12-02 11:57:44 UTC  CROP  P25 P25_c01.jpg scan_box=1349,1083,1654,1199 size=700x266
2026-12-02 11:57:44 UTC  CROP  P26 P26_c01.jpg scan_box=299,1304,449,1412 size=700x504
2026-12-02 11:57:45 UTC  CROP  P28 P28_c01.jpg scan_box=1104,1211,1426,1321 size=700x239
2026-12-02 11:57:45 UTC  CROP  P29 P29_c01.jpg scan_box=806,1303,1011,1388 size=700x290
2026-12-02 11:57:46 UTC  CROP  P30 P30_c01.jpg scan_box=1064,1292,1255,1377 size=700x312
2026-12-02 11:57:46 UTC  CROP  P31 P31_c01.jpg scan_box=1279,1297,1397,1369 size=700x427
2026-12-02 11:57:47 UTC  CROP  P32 P32_c01.jpg scan_box=603,1514,1168,1618 size=700x129 on=G05
2026-12-02 11:57:47 UTC  CROP  P33 P33_c01.jpg scan_box=684,1561,1277,1660 size=700x117
2026-12-02 11:57:48 UTC  CROP  P34 P34_c01.jpg scan_box=1327,1609,1422,1665 size=700x413
2026-12-02 11:57:48 UTC  CROP  P35 P35_c01.jpg scan_box=253,1708,774,1868 size=700x215
2026-12-02 11:57:49 UTC  CROP  P37 P37_c01.jpg scan_box=1211,1743,1653,1836 size=700x147
2026-12-02 11:57:49 UTC  CROP  P38 P38_c01.jpg scan_box=523,1869,982,1987 size=700x180
2026-12-02 11:57:50 UTC  CROP  P39 P39_c01.jpg scan_box=1402,1954,1581,2053 size=700x387
2026-12-02 11:57:50 UTC  CROP  P41 P41_c01.jpg scan_box=961,2024,1144,2090 size=700x252
2026-12-02 12:00:22 UTC  CROP  P34 P34_c02.jpg scan_box=1349,1584,1429,1666 size=683x700
2026-12-02 12:00:22 UTC  CROP  X01 X01_c01.jpg scan_box=321,2049,446,2130 size=700x454 on=G05
2026-12-02 12:01:23 UTC  READINGS  places=29 letters=56 seen_sha256=c633bee25bc3ae044814c0c8c405fc76b4579116d99c6766677004c80e106ad8
2026-12-02 12:05:20 UTC  CROP  X02 X02_c01.jpg scan_box=733,794,1047,912 size=700x263 on=G03
2026-12-02 12:11:14 UTC  APPLY  places=29 changed=18 page_sha256=2955bf8032a2eb1d168275e6264bc621572b8ab4a04f7bf7a2af3c3f503af7ed answers_sha256=a9fce8502827c9fb7398bd164dac9c2644d978d86290042e396977aed6f64392 unknown_commands=0
2026-12-02 12:11:15 UTC  DONE  all conditions hold
2026-12-02 12:13:41 UTC  DONE  all conditions hold
```
