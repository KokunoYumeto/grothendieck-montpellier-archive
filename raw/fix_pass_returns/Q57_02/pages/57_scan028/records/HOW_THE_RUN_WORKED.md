# How the run worked: Q57_02_57_028

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_02_57_028

Page: cote 57, scan 28. Written by tools/done.py from out/progress.log, 2026-12-03 14:44:27 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 5 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 4 |
| SENSE | 2 |
| SKELETON | 5 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 12 |
| low | 3 |
| medium | 8 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 14 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:28:08 UTC  PLACES  places=23 pictures=6 his=0 placed_by_map=28
2026-12-03 14:29:19 UTC  CROP  P03 P03_c01.jpg scan_box=331,498,683,553 size=700x109
2026-12-03 14:29:19 UTC  CROP  P05 P05_c01.jpg scan_box=336,551,627,630 size=700x190
2026-12-03 14:29:19 UTC  CROP  P08 P08_c01.jpg scan_box=1457,634,1670,714 size=700x263
2026-12-03 14:29:19 UTC  CROP  P09 P09_c01.jpg scan_box=355,762,538,834 size=700x275
2026-12-03 14:29:19 UTC  CROP  P10 P10_c01.jpg scan_box=998,789,1409,864 size=700x128
2026-12-03 14:29:20 UTC  CROP  P11 P11_c01.jpg scan_box=702,856,911,913 size=700x191
2026-12-03 14:29:20 UTC  CROP  P12 P12_c01.jpg scan_box=1187,930,1298,1004 size=700x467 on=G04
2026-12-03 14:29:20 UTC  CROP  P13 P13_c01.jpg scan_box=890,1108,997,1194 size=700x563
2026-12-03 14:29:20 UTC  CROP  P14 P14_c01.jpg scan_box=1105,1108,1223,1175 size=700x397
2026-12-03 14:29:20 UTC  CROP  P16 P16_c01.jpg scan_box=816,1201,1164,1276 size=700x151
2026-12-03 14:29:20 UTC  CROP  P17 P17_c01.jpg scan_box=1202,1168,1337,1268 size=700x519
2026-12-03 14:29:20 UTC  CROP  P18 P18_c01.jpg scan_box=954,1315,1116,1380 size=700x281
2026-12-03 14:29:21 UTC  CROP  P20 P20_c01.jpg scan_box=887,1395,1018,1459 size=700x342
2026-12-03 14:29:21 UTC  CROP  P21 P21_c01.jpg scan_box=1092,1699,1308,1775 size=700x246
2026-12-03 14:29:21 UTC  CROP  P22 P22_c01.jpg scan_box=667,1760,1165,1846 size=700x121
2026-12-03 14:29:21 UTC  CROP  P23 P23_c01.jpg scan_box=489,1916,1194,2009 size=700x92 on=G06
2026-12-03 14:29:21 UTC  CROP  P23 P23_c02.jpg scan_box=440,2021,1100,2145 size=700x132 on=G06
2026-12-03 14:29:21 UTC  CROP  P24 P24_c01.jpg scan_box=1363,1990,1576,2068 size=700x256
2026-12-03 14:29:22 UTC  CROP  P25 P25_c01.jpg scan_box=928,2080,1328,2156 size=700x133 on=G06
2026-12-03 14:29:22 UTC  CROP  P26 P26_c01.jpg scan_box=1325,2073,1647,2148 size=700x163
2026-12-03 14:29:22 UTC  CROP  P27 P27_c01.jpg scan_box=895,2140,1174,2193 size=700x133
2026-12-03 14:29:22 UTC  CROP  P28 P28_c01.jpg scan_box=414,2173,835,2217 size=700x73
2026-12-03 14:29:22 UTC  CROP  P29 P29_c01.jpg scan_box=138,1310,253,1418 size=700x657 on=page.jpg
2026-12-03 14:30:19 UTC  CROP  P21 P21_c02.jpg scan_box=414,1701,751,1788 size=700x181
2026-12-03 14:30:20 UTC  CROP  P23 P23_c03.jpg scan_box=811,1949,995,2006 size=700x217 on=G06
2026-12-03 14:31:25 UTC  READINGS  places=23 letters=45 seen_sha256=32d687eeeb3c5566f8340f04680b3df05ca48588995f97fbf8c4c889cf57e979
2026-12-03 14:32:22 UTC  CROP  P21 P21_c03.jpg scan_box=1108,1716,1189,1789 size=700x631
2026-12-03 14:39:19 UTC  APPLY  places=23 changed=8 page_sha256=ca2b993b452e9e7f6c63fbf8150bfb9f6c39b863fd884c86adb0779a6dbd7983 answers_sha256=2ce688d39cf5d7a06f450f98c1b373d54db1ce9b6499d8c76859e6bd54ca93eb unknown_commands=0
2026-12-03 14:39:19 UTC  DONE  all conditions hold
2026-12-03 14:44:27 UTC  DONE  all conditions hold
```
