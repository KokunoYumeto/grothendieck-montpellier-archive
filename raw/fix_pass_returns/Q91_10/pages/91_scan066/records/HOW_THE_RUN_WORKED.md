# How the run worked: Q91_10_91_066

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q91_10_91_066

Page: cote 91, scan 66. Written by tools/done.py from out/progress.log, 2026-12-02 12:50:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 10 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 3 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 8 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 9 |
| low | 6 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 19 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:08:58 UTC  PLACES  places=18 pictures=4 his=0 placed_by_map=30
2026-12-02 12:10:32 UTC  CROP  P03 P03_c01.jpg scan_box=653,246,889,337 size=700x270
2026-12-02 12:10:32 UTC  CROP  P04 P04_c01.jpg scan_box=347,420,478,490 size=700x374
2026-12-02 12:10:32 UTC  CROP  P06 P06_c01.jpg scan_box=353,526,522,609 size=700x344
2026-12-02 12:10:32 UTC  CROP  P07 P07_c01.jpg scan_box=932,530,1198,605 size=700x197
2026-12-02 12:10:32 UTC  CROP  P11 P11_c01.jpg scan_box=745,931,881,1053 size=700x628 on=G02
2026-12-02 12:10:33 UTC  CROP  P13 P13_c01.jpg scan_box=1315,942,1608,1069 size=700x303 on=G02
2026-12-02 12:10:33 UTC  CROP  P14 P14_c01.jpg scan_box=571,1209,921,1358 size=700x298 on=G02
2026-12-02 12:10:33 UTC  CROP  P15 P15_c01.jpg scan_box=700,1579,1118,1667 size=700x147 on=G03
2026-12-02 12:10:34 UTC  CROP  P17 P17_c01.jpg scan_box=657,1991,833,2075 size=700x334 on=G03
2026-12-02 12:10:34 UTC  CROP  P19 P19_c01.jpg scan_box=2002,87,2247,185 size=700x280 on=G01
2026-12-02 12:10:34 UTC  CROP  P20 P20_c01.jpg scan_box=2051,184,2551,284 size=700x140 on=G01
2026-12-02 12:10:34 UTC  CROP  P22 P22_c01.jpg scan_box=2099,625,2381,699 size=700x184 on=G01
2026-12-02 12:10:34 UTC  CROP  P23 P23_c01.jpg scan_box=2888,674,3443,766 size=700x116 on=G01
2026-12-02 12:10:35 UTC  CROP  P24 P24_c01.jpg scan_box=2319,808,2834,895 size=700x118 on=G02
2026-12-02 12:10:35 UTC  CROP  P25 P25_c01.jpg scan_box=2689,995,3005,1086 size=700x202 on=G02
2026-12-02 12:10:35 UTC  CROP  P25 P25_c02.jpg scan_box=3084,978,3465,1089 size=700x204 on=G02
2026-12-02 12:10:35 UTC  CROP  P26 P26_c01.jpg scan_box=2292,1232,2581,1356 size=700x300 on=G02
2026-12-02 12:10:36 UTC  CROP  P30 P30_c01.jpg scan_box=2624,1930,2824,2038 size=700x378 on=G03
2026-12-02 12:10:36 UTC  CROP  P30 P30_c02.jpg scan_box=2851,1957,3434,2083 size=700x151 on=G03
2026-12-02 12:10:36 UTC  CROP  P31 P31_c01.jpg scan_box=22,2103,162,2204 size=700x505
2026-12-02 12:11:04 UTC  CROP  P19 P19_c02.jpg scan_box=1486,1881,1786,2005 size=700x289 on=G03
2026-12-02 12:12:06 UTC  READINGS  places=18 letters=34 seen_sha256=0e2e138eaa3346f87e7320c0efaa58ac804ba8bd0fcc4fe9711d717c5b935b4b
2026-12-02 12:15:16 UTC  CROP  X01 X01_c01.jpg scan_box=569,62,701,152 size=700x477 on=G01
2026-12-02 12:15:17 UTC  CROP  X02 X02_c01.jpg scan_box=947,645,1127,759 size=700x443 on=G01
2026-12-02 12:15:17 UTC  CROP  X03 X03_c01.jpg scan_box=1060,982,1178,1062 size=700x475 on=G02
2026-12-02 12:15:17 UTC  CROP  X04 X04_c01.jpg scan_box=1141,1714,1330,1812 size=700x363 on=G03
2026-12-02 12:15:17 UTC  CROP  X05 X05_c01.jpg scan_box=1024,1850,1315,1970 size=700x289 on=G03
2026-12-02 12:15:18 UTC  CROP  X06 X06_c01.jpg scan_box=681,2110,938,2206 size=700x261 on=G04
2026-12-02 12:15:18 UTC  CROP  X07 X07_c01.jpg scan_box=2323,440,2576,545 size=700x291 on=G01
2026-12-02 12:15:18 UTC  CROP  X08 X08_c01.jpg scan_box=2414,1530,2767,1648 size=700x234 on=G03
2026-12-02 12:15:18 UTC  CROP  X09 X09_c01.jpg scan_box=2605,1721,2793,1817 size=700x357 on=G03
2026-12-02 12:15:19 UTC  CROP  X10 X10_c01.jpg scan_box=3032,1719,3194,1815 size=700x415 on=G03
2026-12-02 12:18:14 UTC  APPLY  places=18 changed=19 page_sha256=c7a800affd56036ed667d5ddaa96e64f42fc920b76f4fd48ce19dc9cce80025b answers_sha256=688de67fc476e5369cfd7c1f0d2f5be8307c06d12d804bb1493b21d21e304d20 unknown_commands=0
2026-12-02 12:18:14 UTC  DONE  all conditions hold
2026-12-02 12:50:02 UTC  DONE  all conditions hold
```
