# How the run worked: Q156x9_10_156-9_051

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x9_10_156-9_051

Page: cote 156-9, scan 51. Written by tools/done.py from out/progress.log, 2026-12-03 15:21:59 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 33 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 37 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

33 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 15 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 11 |
| PAGE | 6 |
| SKELETON | 5 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 24 |
| low | 2 |
| medium | 7 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 23 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:07:58 UTC  PLACES  places=33 pictures=5 his=0 placed_by_map=36
2026-12-03 15:10:37 UTC  CROP  P01 P01_c01.jpg scan_box=685,39,802,116 size=700x461 on=page.jpg
2026-12-03 15:10:37 UTC  CROP  P02 P02_c01.jpg scan_box=584,131,694,204 size=700x465
2026-12-03 15:10:37 UTC  CROP  P05 P05_c01.jpg scan_box=1295,346,1393,411 size=700x464
2026-12-03 15:10:38 UTC  CROP  P06 P06_c01.jpg scan_box=291,396,747,468 size=700x111
2026-12-03 15:10:38 UTC  CROP  P07 P07_c01.jpg scan_box=917,419,1126,500 size=700x271
2026-12-03 15:10:38 UTC  CROP  P07 P07_c02.jpg scan_box=408,422,825,515 size=700x156
2026-12-03 15:10:38 UTC  CROP  P08 P08_c01.jpg scan_box=1217,424,1277,494 size=600x700
2026-12-03 15:10:38 UTC  CROP  P09 P09_c01.jpg scan_box=344,530,568,601 size=700x222
2026-12-03 15:10:39 UTC  CROP  P10 P10_c01.jpg scan_box=904,507,1326,590 size=700x138
2026-12-03 15:10:39 UTC  CROP  P11 P11_c01.jpg scan_box=1512,520,1582,583 size=700x630
2026-12-03 15:10:39 UTC  CROP  P12 P12_c01.jpg scan_box=551,616,979,708 size=700x150
2026-12-03 15:10:39 UTC  CROP  P13 P13_c01.jpg scan_box=240,777,439,877 size=700x352
2026-12-03 15:10:39 UTC  CROP  P14 P14_c01.jpg scan_box=867,778,1165,860 size=700x193
2026-12-03 15:10:40 UTC  CROP  P15 P15_c01.jpg scan_box=689,892,779,962 size=700x544
2026-12-03 15:10:40 UTC  CROP  P16 P16_c01.jpg scan_box=902,876,1228,945 size=700x148
2026-12-03 15:10:40 UTC  CROP  P17 P17_c01.jpg scan_box=1235,998,1381,1074 size=700x364
2026-12-03 15:10:40 UTC  CROP  P18 P18_c01.jpg scan_box=620,1102,984,1189 size=700x167
2026-12-03 15:10:40 UTC  CROP  P18 P18_c02.jpg scan_box=1017,1092,1605,1183 size=700x108
2026-12-03 15:10:41 UTC  CROP  P19 P19_c01.jpg scan_box=286,1174,425,1239 size=700x327
2026-12-03 15:10:41 UTC  CROP  P20 P20_c01.jpg scan_box=940,1174,1299,1261 size=700x170
2026-12-03 15:10:41 UTC  CROP  P21 P21_c01.jpg scan_box=451,1372,1026,1449 size=700x94
2026-12-03 15:10:41 UTC  CROP  P22 P22_c01.jpg scan_box=275,1473,417,1551 size=700x385
2026-12-03 15:10:42 UTC  CROP  P23 P23_c01.jpg scan_box=613,1449,1009,1545 size=700x170
2026-12-03 15:10:42 UTC  CROP  P24 P24_c01.jpg scan_box=1430,1425,1516,1515 size=669x700
2026-12-03 15:10:42 UTC  CROP  P25 P25_c01.jpg scan_box=289,1552,637,1657 size=700x211
2026-12-03 15:10:42 UTC  CROP  P26 P26_c01.jpg scan_box=691,1679,776,1772 size=640x700
2026-12-03 15:10:42 UTC  CROP  P27 P27_c01.jpg scan_box=606,1771,699,1870 size=658x700
2026-12-03 15:10:43 UTC  CROP  P29 P29_c01.jpg scan_box=1265,1825,1459,1942 size=700x422
2026-12-03 15:10:43 UTC  CROP  P30 P30_c01.jpg scan_box=1466,1805,1671,1911 size=700x362
2026-12-03 15:10:43 UTC  CROP  P30 P30_c02.jpg scan_box=295,1919,941,2021 size=700x111
2026-12-03 15:10:43 UTC  CROP  P31 P31_c01.jpg scan_box=275,1994,507,2084 size=700x272
2026-12-03 15:10:44 UTC  CROP  P32 P32_c01.jpg scan_box=1532,1943,1606,2015 size=700x681
2026-12-03 15:10:44 UTC  CROP  P33 P33_c01.jpg scan_box=401,2077,568,2142 size=700x272
2026-12-03 15:10:44 UTC  CROP  P34 P34_c01.jpg scan_box=1269,2018,1640,2094 size=700x143
2026-12-03 15:10:44 UTC  CROP  P35 P35_c01.jpg scan_box=876,2081,1042,2158 size=700x325
2026-12-03 15:10:44 UTC  CROP  P35 P35_c02.jpg scan_box=1189,2069,1609,2149 size=700x133
2026-12-03 15:10:45 UTC  CROP  P36 P36_c01.jpg scan_box=1400,2187,1590,2262 size=700x276
2026-12-03 15:13:40 UTC  READINGS  places=33 letters=61 seen_sha256=3cf135682de5ca83b582881bf22ff7ac7048ef4efc18fbfbed2201dd08b91186
2026-12-03 15:16:05 UTC  CROP  P23 P23_c02.jpg scan_box=621,1459,721,1533 size=700x518
2026-12-03 15:21:07 UTC  APPLY  places=33 changed=23 page_sha256=03c50b2e369196bd2cc72486cc7d6f0512d181a78f114492c0852b7d8bf3c474 answers_sha256=1a3c48e7f14d48ac59901f61b0ab55ede3a9626a9654cc9578a7cda6dd78a39c unknown_commands=0
2026-12-03 15:21:08 UTC  DONE  all conditions hold
2026-12-03 15:21:59 UTC  DONE  all conditions hold
```
