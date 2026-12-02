# How the run worked: Q62_03_62_068

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q62_03_62_068

Page: cote 62, scan 68. Written by tools/done.py from out/progress.log, 2026-12-02 12:02:21 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 30 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 35 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

30 places listed.

| by choice | places |
|---|---|
| a letter | 23 |
| mine | 4 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 4 |
| PLAIN | 3 |
| SENSE | 3 |
| SKELETON | 2 |
| STROKE | 14 |

| confidence | places |
|---|---|
| high | 22 |
| low | 2 |
| medium | 6 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 24 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:37:12 UTC  PLACES  places=30 pictures=7 his=0 placed_by_map=35
2026-12-02 11:38:32 UTC  CROP  P01 P01_c01.jpg scan_box=465,76,831,175 size=700x189
2026-12-02 11:38:33 UTC  CROP  P02 P02_c01.jpg scan_box=622,132,955,240 size=700x227
2026-12-02 11:38:33 UTC  CROP  P02 P02_c02.jpg scan_box=986,126,1354,235 size=700x207
2026-12-02 11:38:33 UTC  CROP  P03 P03_c01.jpg scan_box=190,252,523,356 size=700x219
2026-12-02 11:38:33 UTC  CROP  P04 P04_c01.jpg scan_box=680,432,1085,538 size=700x183
2026-12-02 11:38:33 UTC  CROP  P04 P04_c02.jpg scan_box=717,535,1094,637 size=700x189
2026-12-02 11:38:34 UTC  CROP  P08 P08_c01.jpg scan_box=202,732,427,816 size=700x261
2026-12-02 11:38:34 UTC  CROP  P09 P09_c01.jpg scan_box=646,731,1127,816 size=700x124
2026-12-02 11:38:34 UTC  CROP  P10 P10_c01.jpg scan_box=1401,736,1682,815 size=700x197
2026-12-02 11:38:34 UTC  CROP  P11 P11_c01.jpg scan_box=215,916,319,999 size=700x559
2026-12-02 11:38:34 UTC  CROP  P12 P12_c01.jpg scan_box=1180,926,1291,990 size=700x404
2026-12-02 11:38:34 UTC  CROP  P13 P13_c01.jpg scan_box=957,1013,1105,1094 size=700x383
2026-12-02 11:38:35 UTC  CROP  P14 P14_c01.jpg scan_box=1518,1017,1649,1093 size=700x406
2026-12-02 11:38:35 UTC  CROP  P15 P15_c01.jpg scan_box=184,1101,261,1158 size=700x518
2026-12-02 11:38:35 UTC  CROP  P16 P16_c01.jpg scan_box=372,1094,607,1167 size=700x217
2026-12-02 11:38:35 UTC  CROP  P17 P17_c01.jpg scan_box=1242,1090,1366,1179 size=700x502
2026-12-02 11:38:35 UTC  CROP  P18 P18_c01.jpg scan_box=840,1167,1052,1255 size=700x291
2026-12-02 11:38:35 UTC  CROP  P19 P19_c01.jpg scan_box=944,1190,1041,1268 size=700x563
2026-12-02 11:38:36 UTC  CROP  P20 P20_c01.jpg scan_box=1011,1259,1278,1408 size=700x391
2026-12-02 11:38:36 UTC  CROP  P21 P21_c01.jpg scan_box=823,1388,905,1466 size=700x666
2026-12-02 11:38:36 UTC  CROP  P22 P22_c01.jpg scan_box=1157,1399,1327,1468 size=700x284
2026-12-02 11:38:36 UTC  CROP  P24 P24_c01.jpg scan_box=720,1482,999,1542 size=700x151
2026-12-02 11:38:36 UTC  CROP  P25 P25_c01.jpg scan_box=1271,1492,1547,1565 size=700x185
2026-12-02 11:38:37 UTC  CROP  P26 P26_c01.jpg scan_box=176,1513,338,1578 size=700x281
2026-12-02 11:38:37 UTC  CROP  P27 P27_c01.jpg scan_box=682,1719,909,1830 size=700x342
2026-12-02 11:38:37 UTC  CROP  P29 P29_c01.jpg scan_box=756,1817,990,1937 size=700x359
2026-12-02 11:38:37 UTC  CROP  P30 P30_c01.jpg scan_box=761,1934,980,2011 size=700x246
2026-12-02 11:38:37 UTC  CROP  P31 P31_c01.jpg scan_box=1036,1937,1166,2009 size=700x388
2026-12-02 11:38:37 UTC  CROP  P32 P32_c01.jpg scan_box=1205,1920,1570,2022 size=700x196
2026-12-02 11:38:38 UTC  CROP  P33 P33_c01.jpg scan_box=738,2010,840,2076 size=700x453
2026-12-02 11:38:38 UTC  CROP  P34 P34_c01.jpg scan_box=189,2067,525,2158 size=700x190
2026-12-02 11:38:38 UTC  CROP  P35 P35_c01.jpg scan_box=690,2068,1115,2154 size=700x142
2026-12-02 11:39:41 UTC  CROP  P09 P09_c02.jpg scan_box=837,738,1116,801 size=700x158
2026-12-02 11:39:41 UTC  CROP  P10 P10_c02.jpg scan_box=1447,748,1675,804 size=700x172
2026-12-02 11:39:41 UTC  CROP  P20 P20_c02.jpg scan_box=1119,1337,1246,1401 size=700x353
2026-12-02 11:41:16 UTC  READINGS  places=30 letters=60 seen_sha256=036d6b9fd3ff78d395572ed1ed1914e0c6ae567ac6f40163bbdcd30690ccf003
2026-12-02 11:45:05 UTC  APPLY  places=30 changed=6 page_sha256=70e96ba6e94d1d089471ffcf1505d9f84a4726aeaf8b5f99c0aec6302aa9e096 answers_sha256=217b5f1433cb3aff5874c5e290f7dfd34639e4a17d17b2b995f97e47070176e2 unknown_commands=0
2026-12-02 11:45:05 UTC  DONE  all conditions hold
2026-12-02 12:02:21 UTC  DONE  all conditions hold
```
