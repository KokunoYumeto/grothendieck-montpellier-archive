# How the run worked: Q158_06_158_033

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q158_06_158_033

Page: cote 158, scan 33. Written by tools/done.py from out/progress.log, 2026-12-02 12:35:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 16 |
| mine | 1 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 14 |
| PAGE | 2 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 17 |
| low | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 18 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:18:34 UTC  PLACES  places=20 pictures=5 his=0 placed_by_map=26
2026-12-02 12:20:51 UTC  CROP  P02 P02_c01.jpg scan_box=1350,54,1565,147 size=700x303
2026-12-02 12:20:51 UTC  CROP  P03 P03_c01.jpg scan_box=520,401,587,500 size=474x700
2026-12-02 12:20:51 UTC  CROP  P04 P04_c01.jpg scan_box=1041,368,1180,456 size=700x443
2026-12-02 12:20:52 UTC  CROP  P05 P05_c01.jpg scan_box=276,522,524,626 size=700x294
2026-12-02 12:20:52 UTC  CROP  P06 P06_c01.jpg scan_box=1264,454,1556,578 size=700x297
2026-12-02 12:20:52 UTC  CROP  P06 P06_c02.jpg scan_box=546,580,744,647 size=700x237
2026-12-02 12:20:52 UTC  CROP  P07 P07_c01.jpg scan_box=1362,532,1641,677 size=700x364
2026-12-02 12:20:52 UTC  CROP  P11 P11_c01.jpg scan_box=1393,1026,1551,1122 size=700x425 on=G03
2026-12-02 12:20:53 UTC  CROP  P12 P12_c01.jpg scan_box=562,1287,715,1397 size=700x503
2026-12-02 12:20:53 UTC  CROP  P13 P13_c01.jpg scan_box=693,1529,955,1652 size=700x329
2026-12-02 12:20:53 UTC  CROP  P14 P14_c01.jpg scan_box=1149,1594,1528,1711 size=700x216
2026-12-02 12:20:53 UTC  CROP  P16 P16_c01.jpg scan_box=1024,2158,1610,2211 size=700x63 on=G05
2026-12-02 12:20:53 UTC  CROP  P17 P17_c01.jpg scan_box=1108,2111,1532,2163 size=700x86
2026-12-02 12:20:54 UTC  CROP  P18 P18_c01.jpg scan_box=1137,1994,1512,2044 size=700x93
2026-12-02 12:20:54 UTC  CROP  P19 P19_c01.jpg scan_box=1224,1956,1428,2006 size=700x172
2026-12-02 12:20:54 UTC  CROP  P20 P20_c01.jpg scan_box=1152,1844,1482,1898 size=700x115
2026-12-02 12:20:54 UTC  CROP  P21 P21_c01.jpg scan_box=1140,1769,1606,1835 size=700x99
2026-12-02 12:20:54 UTC  CROP  P22 P22_c01.jpg scan_box=662,2156,870,2220 size=700x215 on=G05
2026-12-02 12:20:55 UTC  CROP  P23 P23_c01.jpg scan_box=346,1988,759,2047 size=700x100
2026-12-02 12:20:55 UTC  CROP  P24 P24_c01.jpg scan_box=239,1964,868,2013 size=700x55
2026-12-02 12:20:55 UTC  CROP  P25 P25_c01.jpg scan_box=239,1930,868,1982 size=700x58
2026-12-02 12:20:55 UTC  CROP  P26 P26_c01.jpg scan_box=770,1775,875,1839 size=700x427 on=G04
2026-12-02 12:22:28 UTC  READINGS  places=20 letters=39 seen_sha256=d8c159f53fca57fb3429d31a275d56e604b987a97b9b123a2f438a461dcffcb1
2026-12-02 12:24:27 UTC  APPLY  places=20 changed=2 page_sha256=13f978282538865625cf2f9863d5b8961261a01aad1933dd18ccb4dddda352a8 answers_sha256=cb4a6071a6675c4affad18423c42f8fc7ba50ad5e2df644de489e3071c5a9a12 unknown_commands=0
2026-12-02 12:24:27 UTC  DONE  all conditions hold
2026-12-02 12:35:08 UTC  DONE  all conditions hold
```
