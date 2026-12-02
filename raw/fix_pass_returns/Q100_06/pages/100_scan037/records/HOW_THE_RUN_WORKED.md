# How the run worked: Q100_06_100_037

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q100_06_100_037

Page: cote 100, scan 37. Written by tools/done.py from out/progress.log, 2026-12-02 09:19:55 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 26 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 31 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

26 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 8 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 5 |
| STROKE | 15 |

| confidence | places |
|---|---|
| high | 20 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 17 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:49:25 UTC  PLACES  places=26 pictures=4 his=0 placed_by_map=38
2026-12-02 08:51:06 UTC  CROP  P01 P01_c01.jpg scan_box=1340,84,1481,167 size=700x412
2026-12-02 08:51:06 UTC  CROP  P02 P02_c01.jpg scan_box=367,172,697,238 size=700x140
2026-12-02 08:51:06 UTC  CROP  P06 P06_c01.jpg scan_box=265,258,423,351 size=700x412
2026-12-02 08:51:06 UTC  CROP  P08 P08_c01.jpg scan_box=434,351,508,401 size=700x473
2026-12-02 08:51:06 UTC  CROP  P10 P10_c01.jpg scan_box=757,431,877,487 size=700x327
2026-12-02 08:51:07 UTC  CROP  P11 P11_c01.jpg scan_box=934,413,1151,490 size=700x248
2026-12-02 08:51:07 UTC  CROP  P12 P12_c01.jpg scan_box=341,493,433,575 size=700x624
2026-12-02 08:51:07 UTC  CROP  P17 P17_c01.jpg scan_box=408,663,602,728 size=700x235
2026-12-02 08:51:07 UTC  CROP  P18 P18_c01.jpg scan_box=834,659,1350,770 size=700x151
2026-12-02 08:51:07 UTC  CROP  P18 P18_c02.jpg scan_box=1399,644,1714,768 size=700x276
2026-12-02 08:51:07 UTC  CROP  P19 P19_c01.jpg scan_box=261,874,365,937 size=700x424
2026-12-02 08:51:08 UTC  CROP  P20 P20_c01.jpg scan_box=369,927,456,999 size=700x579
2026-12-02 08:51:08 UTC  CROP  P21 P21_c01.jpg scan_box=1578,912,1712,989 size=700x402
2026-12-02 08:51:08 UTC  CROP  P22 P22_c01.jpg scan_box=585,1007,1112,1113 size=700x141
2026-12-02 08:51:08 UTC  CROP  P22 P22_c02.jpg scan_box=1222,988,1667,1117 size=700x203
2026-12-02 08:51:08 UTC  CROP  P24 P24_c01.jpg scan_box=914,1253,1462,1397 size=700x184
2026-12-02 08:51:08 UTC  CROP  P24 P24_c02.jpg scan_box=1457,1299,1710,1393 size=700x260
2026-12-02 08:51:09 UTC  CROP  P25 P25_c01.jpg scan_box=275,1453,562,1542 size=700x217
2026-12-02 08:51:09 UTC  CROP  P26 P26_c01.jpg scan_box=724,1402,1202,1488 size=700x126
2026-12-02 08:51:09 UTC  CROP  P27 P27_c01.jpg scan_box=1426,1414,1546,1470 size=700x327
2026-12-02 08:51:09 UTC  CROP  P28 P28_c01.jpg scan_box=756,1502,1040,1583 size=700x200
2026-12-02 08:51:09 UTC  CROP  P29 P29_c01.jpg scan_box=284,1638,422,1715 size=700x391
2026-12-02 08:51:10 UTC  CROP  P32 P32_c01.jpg scan_box=452,1762,762,1839 size=700x174
2026-12-02 08:51:10 UTC  CROP  P33 P33_c01.jpg scan_box=1329,1736,1664,1832 size=700x201
2026-12-02 08:51:10 UTC  CROP  P34 P34_c01.jpg scan_box=1177,1845,1438,1914 size=700x185
2026-12-02 08:51:10 UTC  CROP  P35 P35_c01.jpg scan_box=1133,1935,1242,2007 size=700x462
2026-12-02 08:51:10 UTC  CROP  P36 P36_c01.jpg scan_box=681,2027,792,2087 size=700x378
2026-12-02 08:51:10 UTC  CROP  P37 P37_c01.jpg scan_box=493,2099,667,2191 size=700x370
2026-12-02 08:51:11 UTC  CROP  P38 P38_c01.jpg scan_box=1389,2035,1568,2134 size=700x387
2026-12-02 08:52:48 UTC  CROP  P37 P37_c02.jpg scan_box=666,2061,873,2152 size=700x308
2026-12-02 08:52:48 UTC  CROP  P11 P11_c02.jpg scan_box=466,421,653,506 size=700x318
2026-12-02 08:54:14 UTC  READINGS  places=26 letters=52 seen_sha256=c6dc7e4fbdf99fd55061f803e3479a9cb4fcf73839d6bfd0a2eafb86eeade192
2026-12-02 08:56:50 UTC  CROP  X01 X01_c01.jpg scan_box=1223,552,1312,644 size=677x700 on=G02
2026-12-02 08:58:28 UTC  APPLY  places=26 changed=17 page_sha256=9d9e9b6e5bc4e5652cb6f46cb10594075af542258d6972bef2135c70d579c83c answers_sha256=c291b9c7e24c922cf9f35c9c6441787708ff625a6262cd1729fce1311cda3d87 unknown_commands=0
2026-12-02 08:58:28 UTC  DONE  all conditions hold
2026-12-02 09:19:55 UTC  DONE  all conditions hold
```
