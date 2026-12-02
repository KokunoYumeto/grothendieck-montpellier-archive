# How the run worked: Q161x2_12_161-2_098

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x2_12_161-2_098

Page: cote 161-2, scan 98. Written by tools/done.py from out/progress.log, 2026-12-02 09:03:47 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 28 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 3 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 3 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 12 |
| low | 4 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 15 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:19:17 UTC  PLACES  places=22 pictures=8 his=0 placed_by_map=27
2026-12-02 08:20:35 UTC  CROP  P01 P01_c01.jpg scan_box=1134,123,1207,202 size=647x700
2026-12-02 08:20:35 UTC  CROP  P02 P02_c01.jpg scan_box=1259,124,1329,200 size=645x700
2026-12-02 08:20:35 UTC  CROP  P03 P03_c01.jpg scan_box=1171,265,1357,338 size=700x275
2026-12-02 08:20:35 UTC  CROP  P05 P05_c01.jpg scan_box=1107,327,1181,398 size=700x672
2026-12-02 08:20:35 UTC  CROP  P06 P06_c01.jpg scan_box=1525,335,1600,403 size=700x635
2026-12-02 08:20:35 UTC  CROP  P07 P07_c01.jpg scan_box=529,383,669,434 size=700x255
2026-12-02 08:20:36 UTC  CROP  P08 P08_c01.jpg scan_box=1195,414,1468,535 size=700x310
2026-12-02 08:20:36 UTC  CROP  P08 P08_c02.jpg scan_box=693,433,1001,520 size=700x198
2026-12-02 08:20:36 UTC  CROP  P09 P09_c01.jpg scan_box=1308,707,1373,778 size=641x700
2026-12-02 08:20:36 UTC  CROP  P10 P10_c01.jpg scan_box=662,801,1195,870 size=700x91
2026-12-02 08:20:36 UTC  CROP  P11 P11_c01.jpg scan_box=363,886,422,941 size=700x653
2026-12-02 08:20:36 UTC  CROP  P12 P12_c01.jpg scan_box=594,878,841,957 size=700x224
2026-12-02 08:20:37 UTC  CROP  P13 P13_c01.jpg scan_box=893,879,974,940 size=700x527
2026-12-02 08:20:37 UTC  CROP  P16 P16_c01.jpg scan_box=601,1081,695,1161 size=700x596
2026-12-02 08:20:37 UTC  CROP  P19 P19_c01.jpg scan_box=1029,1268,1238,1339 size=700x238
2026-12-02 08:20:37 UTC  CROP  P19 P19_c02.jpg scan_box=1267,1217,1493,1300 size=700x257
2026-12-02 08:20:37 UTC  CROP  P20 P20_c01.jpg scan_box=923,1401,1140,1485 size=700x271
2026-12-02 08:20:37 UTC  CROP  P21 P21_c01.jpg scan_box=340,1505,898,1566 size=700x77
2026-12-02 08:20:38 UTC  CROP  P22 P22_c01.jpg scan_box=568,1633,652,1711 size=700x650
2026-12-02 08:20:38 UTC  CROP  P23 P23_c01.jpg scan_box=1288,1715,1414,1795 size=700x444
2026-12-02 08:20:38 UTC  CROP  P24 P24_c01.jpg scan_box=675,1778,990,1840 size=700x138
2026-12-02 08:20:38 UTC  CROP  P25 P25_c01.jpg scan_box=608,1831,861,1907 size=700x210
2026-12-02 08:20:38 UTC  CROP  P26 P26_c01.jpg scan_box=864,1936,978,2035 size=700x608
2026-12-02 08:20:39 UTC  CROP  P26 P26_c02.jpg scan_box=1387,1904,1647,2042 size=700x372
2026-12-02 08:20:39 UTC  CROP  P27 P27_c01.jpg scan_box=664,2119,753,2206 size=700x684
2026-12-02 08:21:28 UTC  CROP  P11 P11_c02.jpg scan_box=472,883,527,946 size=611x700
2026-12-02 08:21:56 UTC  CROP  P11 P11_c03.jpg scan_box=389,883,453,942 size=700x645
2026-12-02 08:21:56 UTC  CROP  P08 P08_c03.jpg scan_box=1529,506,1661,619 size=700x599 on=page.jpg
2026-12-02 08:22:48 UTC  READINGS  places=22 letters=43 seen_sha256=5deacf54af980c0a632d2f3180605d64bb0eff99d42854c401cba071790181fd
2026-12-02 08:26:41 UTC  APPLY  places=22 changed=7 page_sha256=4efbf788bd83abdd3ef756c5e9e955e41b0d00c4f54c884cd944b46fa2a8cbe1 answers_sha256=5382ce90481273ae8f7cfe7ba73b63840bd3e1fc818a90a990781237f5e1ab83 unknown_commands=0
2026-12-02 08:26:41 UTC  DONE  all conditions hold
2026-12-02 09:01:14 UTC  APPLY  places=22 changed=7 page_sha256=4efbf788bd83abdd3ef756c5e9e955e41b0d00c4f54c884cd944b46fa2a8cbe1 answers_sha256=5382ce90481273ae8f7cfe7ba73b63840bd3e1fc818a90a990781237f5e1ab83 unknown_commands=0
2026-12-02 09:01:14 UTC  DONE  all conditions hold
2026-12-02 09:03:47 UTC  DONE  all conditions hold
```
