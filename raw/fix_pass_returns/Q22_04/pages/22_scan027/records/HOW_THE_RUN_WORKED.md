# How the run worked: Q22_04_22_027

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q22_04_22_027

Page: cote 22, scan 27. Written by tools/done.py from out/progress.log, 2026-12-02 09:53:42 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 26 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 30 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

26 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 4 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| PLAIN | 1 |
| SKELETON | 5 |
| STROKE | 13 |

| confidence | places |
|---|---|
| high | 15 |
| low | 6 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 11 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:33:02 UTC  PLACES  places=26 pictures=5 his=0 placed_by_map=29
2026-12-02 09:35:07 UTC  CROP  P01 P01_c01.jpg scan_box=452,200,758,361 size=700x368
2026-12-02 09:35:08 UTC  CROP  P01 P01_c02.jpg scan_box=355,333,792,442 size=700x175
2026-12-02 09:35:08 UTC  CROP  P02 P02_c01.jpg scan_box=751,487,878,569 size=700x452
2026-12-02 09:35:08 UTC  CROP  P03 P03_c01.jpg scan_box=571,541,875,663 size=700x281
2026-12-02 09:35:08 UTC  CROP  P05 P05_c01.jpg scan_box=1263,528,1437,651 size=700x495
2026-12-02 09:35:08 UTC  CROP  P06 P06_c01.jpg scan_box=1464,568,1592,658 size=700x492
2026-12-02 09:35:08 UTC  CROP  P11 P11_c01.jpg scan_box=280,875,642,1005 size=700x251 on=G02
2026-12-02 09:35:09 UTC  CROP  P13 P13_c01.jpg scan_box=1439,849,1654,961 size=700x365
2026-12-02 09:35:09 UTC  CROP  P14 P14_c01.jpg scan_box=315,981,497,1086 size=700x404
2026-12-02 09:35:09 UTC  CROP  P15 P15_c01.jpg scan_box=949,989,1161,1074 size=700x281
2026-12-02 09:35:09 UTC  CROP  P16 P16_c01.jpg scan_box=986,1126,1167,1217 size=700x352
2026-12-02 09:35:09 UTC  CROP  P17 P17_c01.jpg scan_box=1260,1135,1653,1249 size=700x203
2026-12-02 09:35:09 UTC  CROP  P19 P19_c01.jpg scan_box=1418,1234,1629,1346 size=700x372
2026-12-02 09:35:09 UTC  CROP  P21 P21_c01.jpg scan_box=1106,1270,1500,1347 size=700x137
2026-12-02 09:35:10 UTC  CROP  P22 P22_c01.jpg scan_box=655,1417,1161,1515 size=700x136
2026-12-02 09:35:10 UTC  CROP  P23 P23_c01.jpg scan_box=1412,1459,1678,1604 size=700x382 on=G04
2026-12-02 09:35:10 UTC  CROP  P24 P24_c01.jpg scan_box=1176,1610,1670,1692 size=700x116
2026-12-02 09:35:10 UTC  CROP  P25 P25_c01.jpg scan_box=1190,1698,1599,1779 size=700x139
2026-12-02 09:35:10 UTC  CROP  P26 P26_c01.jpg scan_box=469,1767,635,1889 size=700x514
2026-12-02 09:35:10 UTC  CROP  P27 P27_c01.jpg scan_box=768,1764,1180,1904 size=700x238
2026-12-02 09:35:10 UTC  CROP  P27 P27_c02.jpg scan_box=1315,1758,1637,1858 size=700x217
2026-12-02 09:35:11 UTC  CROP  P28 P28_c01.jpg scan_box=582,1917,1035,2005 size=700x136
2026-12-02 09:35:11 UTC  CROP  P28 P28_c02.jpg scan_box=1134,1853,1668,1948 size=700x125
2026-12-02 09:35:11 UTC  CROP  P29 P29_c01.jpg scan_box=1055,1959,1677,2053 size=700x106
2026-12-02 09:35:11 UTC  CROP  P30 P30_c01.jpg scan_box=667,2058,1010,2136 size=700x159
2026-12-02 09:35:11 UTC  CROP  P31 P31_c01.jpg scan_box=30,1162,607,1283 size=700x147
2026-12-02 09:35:12 UTC  CROP  P32 P32_c01.jpg scan_box=52,1416,322,1827 size=460x700
2026-12-02 09:35:12 UTC  CROP  P34 P34_c01.jpg scan_box=1157,2030,1665,2144 size=700x157
2026-12-02 09:36:47 UTC  CROP  P32 P32_c02.jpg scan_box=119,1317,492,1896 size=451x700
2026-12-02 09:36:47 UTC  CROP  P25 P25_c02.jpg scan_box=478,1700,930,1785 size=700x132
2026-12-02 09:39:16 UTC  READINGS  places=26 letters=51 seen_sha256=0a2caddf3b8aba81f1868b61ae7b41bb5bce7349b7311ebebad2a3bc7ffbca21
2026-12-02 09:42:04 UTC  CROP  P34 P34_c02.jpg scan_box=1311,2075,1412,2134 size=700x409
2026-12-02 09:49:25 UTC  APPLY  places=26 changed=14 page_sha256=b4bd63d371681ee102dc21ac64ccc445fc164af4f2e977080dbfbc69aa5860d0 answers_sha256=7eb6e0f71c701cc61eeb1b942d33f8274dbe8e38307d0a0bb16d0a8342cb6122 unknown_commands=0
2026-12-02 09:49:25 UTC  DONE  all conditions hold
2026-12-02 09:52:47 UTC  DONE  all conditions hold
2026-12-02 09:53:42 UTC  DONE  all conditions hold
```
