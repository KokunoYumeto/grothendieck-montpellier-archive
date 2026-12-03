# How the run worked: Q76_01_76_007

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q76_01_76_007

Page: cote 76, scan 7. Written by tools/done.py from out/progress.log, 2026-12-03 09:09:33 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 29 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 32 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

29 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 5 |
| open | 12 |

| decided by | places |
|---|---|
| INK | 11 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 14 |

| confidence | places |
|---|---|
| high | 29 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| changed, without a close-up | 1 |
| kept, on a close-up | 13 |

Changed without a close-up: P01 (none (G01 x1.00)).

## The log

```
2026-12-03 08:59:45 UTC  PLACES  places=29 pictures=8 his=0 placed_by_map=37
2026-12-03 09:00:48 UTC  CROP  P02 P02_c01.jpg scan_box=634,65,724,119 size=700x420
2026-12-03 09:00:48 UTC  CROP  P03 P03_c01.jpg scan_box=897,33,1490,143 size=700x130 on=page.jpg
2026-12-03 09:00:48 UTC  CROP  P05 P05_c01.jpg scan_box=548,116,755,184 size=700x230
2026-12-03 09:00:48 UTC  CROP  P06 P06_c01.jpg scan_box=816,129,989,185 size=700x227
2026-12-03 09:00:48 UTC  CROP  P07 P07_c01.jpg scan_box=629,188,943,251 size=700x140
2026-12-03 09:00:49 UTC  CROP  P08 P08_c01.jpg scan_box=1199,164,1400,257 size=700x324
2026-12-03 09:00:49 UTC  CROP  P09 P09_c01.jpg scan_box=535,252,635,316 size=700x448
2026-12-03 09:00:49 UTC  CROP  P10 P10_c01.jpg scan_box=987,393,1129,451 size=700x286
2026-12-03 09:00:49 UTC  CROP  P12 P12_c01.jpg scan_box=1218,513,1446,589 size=700x233
2026-12-03 09:00:49 UTC  CROP  P13 P13_c01.jpg scan_box=479,636,591,716 size=700x500
2026-12-03 09:00:49 UTC  CROP  P14 P14_c01.jpg scan_box=273,724,708,801 size=700x124 on=G04
2026-12-03 09:00:49 UTC  CROP  P16 P16_c01.jpg scan_box=533,927,730,998 size=700x252
2026-12-03 09:00:50 UTC  CROP  P21 P21_c01.jpg scan_box=1339,1060,1444,1130 size=700x467
2026-12-03 09:00:50 UTC  CROP  P22 P22_c01.jpg scan_box=618,1236,919,1306 size=700x163 on=G05
2026-12-03 09:00:50 UTC  CROP  P23 P23_c01.jpg scan_box=618,1281,965,1394 size=700x228
2026-12-03 09:00:50 UTC  CROP  P23 P23_c02.jpg scan_box=936,1281,1272,1386 size=700x219
2026-12-03 09:00:50 UTC  CROP  P24 P24_c01.jpg scan_box=286,1394,378,1452 size=700x441
2026-12-03 09:00:50 UTC  CROP  P25 P25_c01.jpg scan_box=936,1612,1201,1704 size=700x243
2026-12-03 09:00:50 UTC  CROP  P27 P27_c01.jpg scan_box=979,1737,1493,1832 size=700x129
2026-12-03 09:00:51 UTC  CROP  P28 P28_c01.jpg scan_box=1217,1843,1391,1914 size=700x286
2026-12-03 09:00:51 UTC  CROP  P29 P29_c01.jpg scan_box=325,1913,395,1981 size=700x680
2026-12-03 09:00:51 UTC  CROP  P30 P30_c01.jpg scan_box=546,1900,912,1972 size=700x138
2026-12-03 09:00:51 UTC  CROP  P30 P30_c02.jpg scan_box=944,1888,1304,1973 size=700x165
2026-12-03 09:00:51 UTC  CROP  P31 P31_c01.jpg scan_box=887,1963,1049,2045 size=700x354
2026-12-03 09:00:51 UTC  CROP  P32 P32_c01.jpg scan_box=527,2151,670,2212 size=700x299
2026-12-03 09:00:51 UTC  CROP  P33 P33_c01.jpg scan_box=661,2153,818,2214 size=700x272
2026-12-03 09:00:52 UTC  CROP  P34 P34_c01.jpg scan_box=810,2155,964,2212 size=700x259
2026-12-03 09:00:52 UTC  CROP  P35 P35_c01.jpg scan_box=986,2156,1373,2212 size=700x101
2026-12-03 09:00:52 UTC  CROP  P36 P36_c01.jpg scan_box=1129,2098,1501,2212 size=700x215 on=page.jpg
2026-12-03 09:00:52 UTC  CROP  P37 P37_c01.jpg scan_box=121,2149,640,2220 size=700x96 on=page.jpg
2026-12-03 09:01:49 UTC  CROP  P37 P37_c02.jpg scan_box=1240,2164,1505,2216 size=700x137 on=page.jpg
2026-12-03 09:01:50 UTC  CROP  P03 P03_c02.jpg scan_box=1041,58,1505,147 size=700x134 on=page.jpg
2026-12-03 09:02:21 UTC  READINGS  places=29 letters=58 seen_sha256=61413c1da930901522f605ef6623c4e36de9603115b23a1889e9e5d2a495823f
2026-12-03 09:08:33 UTC  APPLY  places=29 changed=16 page_sha256=336312cde4e18f9fc5750fc0c10343871ec8d10cdc2f02a0b609d7afb711f67e answers_sha256=acd4779aac523aada342c208662407870b447ed381db59f9f0e2d51042e72057 unknown_commands=0
2026-12-03 09:08:33 UTC  DONE  all conditions hold
2026-12-03 09:09:33 UTC  DONE  all conditions hold
```
