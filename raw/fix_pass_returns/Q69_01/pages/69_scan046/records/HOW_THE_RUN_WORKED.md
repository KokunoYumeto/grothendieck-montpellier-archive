# How the run worked: Q69_01_69_046

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q69_01_69_046

Page: cote 69, scan 46. Written by tools/done.py from out/progress.log, 2026-12-02 09:12:31 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 28 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 28 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

28 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 8 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 6 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 13 |

| confidence | places |
|---|---|
| high | 21 |
| medium | 7 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 13 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:42:13 UTC  PLACES  places=28 pictures=4 his=0 placed_by_map=30
2026-12-02 08:43:54 UTC  CROP  P01 P01_c01.jpg scan_box=228,519,267,576 size=479x700
2026-12-02 08:43:54 UTC  CROP  P02 P02_c01.jpg scan_box=693,507,764,587 size=621x700
2026-12-02 08:43:54 UTC  CROP  P03 P03_c01.jpg scan_box=1054,512,1209,610 size=700x443
2026-12-02 08:43:55 UTC  CROP  P04 P04_c01.jpg scan_box=1196,454,1394,597 size=700x506
2026-12-02 08:43:55 UTC  CROP  P05 P05_c01.jpg scan_box=1249,525,1327,634 size=501x700
2026-12-02 08:43:55 UTC  CROP  P06 P06_c01.jpg scan_box=1031,606,1220,685 size=700x293
2026-12-02 08:43:55 UTC  CROP  P07 P07_c01.jpg scan_box=513,758,767,867 size=700x300
2026-12-02 08:43:55 UTC  CROP  P07 P07_c02.jpg scan_box=362,703,474,946 size=323x700
2026-12-02 08:43:55 UTC  CROP  P08 P08_c01.jpg scan_box=785,854,1417,975 size=700x134
2026-12-02 08:43:55 UTC  CROP  P09 P09_c01.jpg scan_box=256,1130,540,1185 size=700x136 on=G02
2026-12-02 08:43:56 UTC  CROP  P10 P10_c01.jpg scan_box=602,1143,885,1223 size=700x198
2026-12-02 08:43:56 UTC  CROP  P12 P12_c01.jpg scan_box=1139,1121,1307,1195 size=700x308
2026-12-02 08:43:56 UTC  CROP  P13 P13_c01.jpg scan_box=262,1206,641,1290 size=700x155
2026-12-02 08:43:56 UTC  CROP  P13 P13_c02.jpg scan_box=759,1251,1212,1320 size=700x107
2026-12-02 08:43:56 UTC  CROP  P14 P14_c01.jpg scan_box=478,1309,802,1417 size=700x233
2026-12-02 08:43:57 UTC  CROP  P14 P14_c02.jpg scan_box=877,1338,1330,1424 size=700x133
2026-12-02 08:43:57 UTC  CROP  P16 P16_c01.jpg scan_box=1031,1451,1095,1544 size=482x700
2026-12-02 08:43:57 UTC  CROP  P18 P18_c01.jpg scan_box=679,1549,845,1601 size=700x219
2026-12-02 08:43:57 UTC  CROP  P19 P19_c01.jpg scan_box=274,1639,341,1707 size=690x700
2026-12-02 08:43:57 UTC  CROP  P20 P20_c01.jpg scan_box=890,1615,969,1719 size=532x700
2026-12-02 08:43:57 UTC  CROP  P22 P22_c01.jpg scan_box=443,1738,636,1802 size=700x232
2026-12-02 08:43:57 UTC  CROP  P23 P23_c01.jpg scan_box=449,1820,521,1912 size=548x700
2026-12-02 08:43:58 UTC  CROP  P25 P25_c01.jpg scan_box=882,1818,998,1896 size=700x471
2026-12-02 08:43:58 UTC  CROP  P26 P26_c01.jpg scan_box=979,1752,1121,1860 size=700x532
2026-12-02 08:43:58 UTC  CROP  P27 P27_c01.jpg scan_box=1135,1816,1250,1902 size=700x523
2026-12-02 08:43:58 UTC  CROP  P28 P28_c01.jpg scan_box=642,1918,783,1981 size=700x313
2026-12-02 08:43:58 UTC  CROP  P29 P29_c01.jpg scan_box=1203,1995,1405,2085 size=700x312
2026-12-02 08:43:58 UTC  CROP  P31 P31_c01.jpg scan_box=43,786,400,1017 size=700x453 on=G01
2026-12-02 08:50:52 UTC  READINGS  places=28 letters=55 seen_sha256=771aace5ac72cc0da08f13fb55b1418ae77bd62dc018e4b62f28c7ca921a8e2b
2026-12-02 08:52:11 UTC  CROP  P08 P08_c02.jpg scan_box=1024,887,1129,956 size=700x460
2026-12-02 08:52:11 UTC  CROP  P10 P10_c02.jpg scan_box=764,1157,842,1209 size=700x467
2026-12-02 08:52:12 UTC  CROP  P13 P13_c03.jpg scan_box=264,1259,762,1315 size=700x79
2026-12-02 08:52:12 UTC  CROP  X01 X01_c01.jpg scan_box=141,22,820,486 size=700x478 on=page.jpg
2026-12-02 08:52:12 UTC  CROP  X02 X02_c01.jpg scan_box=805,22,1504,486 size=700x465 on=page.jpg
2026-12-02 08:55:09 UTC  APPLY  places=28 changed=14 page_sha256=ff41da4fd3c31c96db1ea80e001a60433a3ea69dd0baa9526be05c98b95bc297 answers_sha256=2da31159c393f28eef148dadc29383f2d7930396dea907a1deabde2af9fa2631 unknown_commands=0
2026-12-02 08:55:09 UTC  DONE-NOT-YET  1 missing
2026-12-02 08:55:32 UTC  CROP  P17 P17_c01.jpg scan_box=269,1543,354,1635 size=647x700
2026-12-02 08:56:00 UTC  APPLY  places=28 changed=13 page_sha256=befc9a68838ba0765594e9091b524ae9d9af134467fc5c0a75dfd0d09712f58e answers_sha256=9e326ef5c6d2364b490917b8e8057942ef1a35115616ed2c05fa69072c095ca8 unknown_commands=0
2026-12-02 08:56:00 UTC  DONE  all conditions hold
2026-12-02 09:12:31 UTC  DONE  all conditions hold
```
