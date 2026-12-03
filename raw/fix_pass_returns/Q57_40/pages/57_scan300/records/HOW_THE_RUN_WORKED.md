# How the run worked: Q57_40_57_300

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_40_57_300

Page: cote 57, scan 300. Written by tools/done.py from out/progress.log, 2026-12-03 15:51:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 7 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| SENSE | 2 |
| SKELETON | 7 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 9 |
| low | 3 |
| medium | 10 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 10 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:37:39 UTC  PLACES  places=22 pictures=5 his=0 placed_by_map=24
2026-12-03 15:40:04 UTC  CROP  P01 P01_c01.jpg scan_box=233,42,722,229 size=700x268 on=page.jpg
2026-12-03 15:40:04 UTC  CROP  P01 P01_c02.jpg scan_box=813,68,1217,202 size=700x232
2026-12-03 15:40:05 UTC  CROP  P02 P02_c01.jpg scan_box=302,200,523,320 size=700x380
2026-12-03 15:40:05 UTC  CROP  P03 P03_c01.jpg scan_box=293,363,783,514 size=700x216
2026-12-03 15:40:06 UTC  CROP  P05 P05_c01.jpg scan_box=980,538,1355,656 size=700x220
2026-12-03 15:40:06 UTC  CROP  P06 P06_c01.jpg scan_box=371,777,625,902 size=700x344
2026-12-03 15:40:06 UTC  CROP  P08 P08_c01.jpg scan_box=1240,799,1548,898 size=700x225
2026-12-03 15:40:07 UTC  CROP  P09 P09_c01.jpg scan_box=1019,906,1251,1005 size=700x299
2026-12-03 15:40:07 UTC  CROP  P10 P10_c01.jpg scan_box=375,1159,787,1260 size=700x172 on=G03
2026-12-03 15:40:07 UTC  CROP  P10 P10_c02.jpg scan_box=312,1347,862,1444 size=700x123
2026-12-03 15:40:08 UTC  CROP  P11 P11_c01.jpg scan_box=1029,1199,1153,1272 size=700x412 on=G03
2026-12-03 15:40:08 UTC  CROP  P13 P13_c01.jpg scan_box=997,1303,1206,1383 size=700x268
2026-12-03 15:40:08 UTC  CROP  P16 P16_c01.jpg scan_box=1380,1520,1612,1614 size=700x284
2026-12-03 15:40:09 UTC  CROP  P17 P17_c01.jpg scan_box=1391,1649,1676,1774 size=700x307
2026-12-03 15:40:09 UTC  CROP  P17 P17_c02.jpg scan_box=359,1780,637,1885 size=700x264
2026-12-03 15:40:09 UTC  CROP  P19 P19_c01.jpg scan_box=792,1995,948,2068 size=700x328
2026-12-03 15:40:10 UTC  CROP  P21 P21_c01.jpg scan_box=1152,1981,1287,2079 size=700x508
2026-12-03 15:40:10 UTC  CROP  P22 P22_c01.jpg scan_box=1248,1965,1639,2069 size=700x186
2026-12-03 15:40:10 UTC  CROP  P24 P24_c01.jpg scan_box=1337,2062,1670,2128 size=700x139
2026-12-03 15:40:11 UTC  CROP  P25 P25_c01.jpg scan_box=68,679,344,947 size=700x680 on=page.jpg
2026-12-03 15:40:11 UTC  CROP  P26 P26_c01.jpg scan_box=57,809,344,1004 size=700x476 on=page.jpg
2026-12-03 15:42:56 UTC  CROP  P12 P12_c01.jpg scan_box=1200,1180,1300,1277 size=700x679 on=G03
2026-12-03 15:42:56 UTC  CROP  P20 P20_c01.jpg scan_box=1026,1996,1116,2064 size=700x529
2026-12-03 15:42:56 UTC  CROP  P22 P22_c02.jpg scan_box=1251,1951,1609,2024 size=700x143
2026-12-03 15:42:56 UTC  CROP  P23 P23_c01.jpg scan_box=1167,2074,1336,2139 size=700x269
2026-12-03 15:43:45 UTC  READINGS  places=22 letters=41 seen_sha256=6372eec4cb0b7000b43bfc49cf992fcaeb3051163df419bf51c256542f47c1ab
2026-12-03 15:47:35 UTC  CROP  P22 P22_c03.jpg scan_box=1304,2020,1641,2080 size=700x125
2026-12-03 15:47:35 UTC  CROP  X01 X01_c01.jpg scan_box=1224,564,1360,652 size=700x453 on=G02
2026-12-03 15:47:36 UTC  CROP  X02 X02_c01.jpg scan_box=649,2003,754,2073 size=700x467 on=G05
2026-12-03 15:50:43 UTC  APPLY  places=22 changed=13 page_sha256=b505a469e431555e320286cf801c6ae6aa303a1a141cc93460ced372c675f731 answers_sha256=1473fbed5b6eaebb7c798b6715a6270113c9af7bbb0c03468facd7a806b76240 unknown_commands=0
2026-12-03 15:50:43 UTC  DONE  all conditions hold
2026-12-03 15:51:13 UTC  DONE  all conditions hold
```
