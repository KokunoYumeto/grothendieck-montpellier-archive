# How the run worked: Q1_47_1_065

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q1_47_1_065

Page: cote 1, scan 65. Written by tools/done.py from out/progress.log, 2026-12-02 09:00:51 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 31 place pictures, 4 `_his` pictures |
| step 2, cut with crop.py | 36 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

31 places listed.

| by choice | places |
|---|---|
| a letter | 21 |
| mine | 1 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 9 |
| SKELETON | 8 |
| STROKE | 14 |

| confidence | places |
|---|---|
| high | 22 |
| low | 4 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 19 |
| kept, without a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:33:19 UTC  PLACES  places=31 pictures=5 his=4 placed_by_map=32
2026-12-02 08:34:43 UTC  CROP  P01 P01_c01.jpg scan_box=491,177,970,270 size=700x136
2026-12-02 08:34:44 UTC  CROP  P02 P02_c01.jpg scan_box=528,352,909,423 size=700x130
2026-12-02 08:34:44 UTC  CROP  P02 P02_c02.jpg scan_box=534,408,876,511 size=700x211
2026-12-02 08:34:44 UTC  CROP  P02 P02_c03.jpg scan_box=949,412,1244,487 size=700x178
2026-12-02 08:34:44 UTC  CROP  P03 P03_c01.jpg scan_box=268,469,640,555 size=700x162
2026-12-02 08:34:44 UTC  CROP  P04 P04_c01.jpg scan_box=308,565,849,628 size=700x82
2026-12-02 08:34:44 UTC  CROP  P04 P04_c02.jpg scan_box=638,681,1110,751 size=700x104
2026-12-02 08:34:45 UTC  CROP  P05 P05_c01.jpg scan_box=325,763,402,825 size=700x564 on=G02
2026-12-02 08:34:45 UTC  CROP  P06 P06_c01.jpg scan_box=906,756,1186,883 size=700x318 on=G02
2026-12-02 08:34:45 UTC  CROP  P06 P06_c02.jpg scan_box=1168,759,1469,939 size=700x419 on=G02
2026-12-02 08:34:45 UTC  CROP  P06 P06_c03.jpg scan_box=1412,749,1657,866 size=700x334 on=G02
2026-12-02 08:34:45 UTC  CROP  P08 P08_c01.jpg scan_box=346,1005,651,1096 size=700x209
2026-12-02 08:34:45 UTC  CROP  P08 P08_c02.jpg scan_box=896,1043,1539,1166 size=700x134
2026-12-02 08:34:46 UTC  CROP  P08 P08_c03.jpg scan_box=620,1128,997,1227 size=700x184
2026-12-02 08:34:46 UTC  CROP  P09 P09_c01.jpg scan_box=1396,1184,1488,1250 size=700x502
2026-12-02 08:34:46 UTC  CROP  P12 P12_c01.jpg scan_box=810,1399,1031,1492 size=700x295
2026-12-02 08:34:46 UTC  CROP  P13 P13_c01.jpg scan_box=336,1492,647,1580 size=700x198
2026-12-02 08:34:46 UTC  CROP  P14 P14_c01.jpg scan_box=778,1514,1092,1590 size=700x169
2026-12-02 08:34:46 UTC  CROP  P15 P15_c01.jpg scan_box=1105,1510,1326,1583 size=700x231
2026-12-02 08:34:46 UTC  CROP  P16 P16_c01.jpg scan_box=1325,1521,1456,1584 size=700x337
2026-12-02 08:34:47 UTC  CROP  P17 P17_c01.jpg scan_box=351,1609,781,1691 size=700x133
2026-12-02 08:34:47 UTC  CROP  P18 P18_c01.jpg scan_box=808,1600,1050,1678 size=700x226
2026-12-02 08:34:47 UTC  CROP  P19 P19_c01.jpg scan_box=808,1576,1448,1633 size=700x62
2026-12-02 08:34:47 UTC  CROP  P20 P20_c01.jpg scan_box=365,1702,431,1757 size=700x583
2026-12-02 08:34:47 UTC  CROP  P21 P21_c01.jpg scan_box=580,1706,989,1770 size=700x110
2026-12-02 08:34:47 UTC  CROP  P23 P23_c01.jpg scan_box=459,1784,551,1847 size=700x479
2026-12-02 08:34:47 UTC  CROP  P24 P24_c01.jpg scan_box=737,1778,861,1849 size=700x401
2026-12-02 08:34:48 UTC  CROP  P25 P25_c01.jpg scan_box=1079,1788,1171,1846 size=700x441
2026-12-02 08:34:48 UTC  CROP  P26 P26_c01.jpg scan_box=684,1854,1091,1935 size=700x139
2026-12-02 08:34:48 UTC  CROP  P26 P26_c02.jpg scan_box=1332,1845,1655,1938 size=700x202
2026-12-02 08:34:48 UTC  CROP  P29 P29_c01.jpg scan_box=958,2021,1065,2082 size=700x399
2026-12-02 08:34:48 UTC  CROP  P30 P30_c01.jpg scan_box=1120,2022,1588,2106 size=700x126
2026-12-02 08:34:48 UTC  CROP  P31 P31_c01.jpg scan_box=488,2082,614,2145 size=700x350
2026-12-02 08:34:49 UTC  CROP  P32 P32_c01.jpg scan_box=983,2086,1648,2147 size=700x64
2026-12-02 08:34:49 UTC  CROP  X01 X01_c01.jpg scan_box=209,49,830,141 size=700x104 on=page.jpg
2026-12-02 08:34:49 UTC  CROP  X01 X01_c02.jpg scan_box=810,45,1603,149 size=700x92 on=page.jpg
2026-12-02 08:37:32 UTC  READINGS  places=31 letters=62 seen_sha256=ffdd5fd750247acebff1e0e8338e3d6e61d3d7e335e835613673d10486abfa91
2026-12-02 08:50:05 UTC  CROP  X02 X02_c01.jpg scan_box=709,1771,1087,1839 size=700x126 on=G04
2026-12-02 08:50:05 UTC  CROP  X03 X03_c01.jpg scan_box=205,678,430,797 size=700x370 on=page.jpg
2026-12-02 08:57:55 UTC  APPLY-STOPPED  out/extra.tsv, row 1: that stretch lies inside a place of out/places.tsv; decide it in its row there.
2026-12-02 08:58:27 UTC  APPLY  places=31 changed=9 page_sha256=a9461d4b37346f8e4e30f9f5a5e3ff625bd770a5ad61a106b074540d7cf6b461 answers_sha256=ab68d8c3d52128286e2bd3debba5ab1e7dd62b8e3604437a98f11eb20f248c18 unknown_commands=0
2026-12-02 08:58:27 UTC  DONE  all conditions hold
2026-12-02 09:00:51 UTC  DONE  all conditions hold
```
