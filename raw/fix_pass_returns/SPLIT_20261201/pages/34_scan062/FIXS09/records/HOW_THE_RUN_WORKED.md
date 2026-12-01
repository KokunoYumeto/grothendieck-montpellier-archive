# How the run worked: FIXS09_34_062

Model and effort: GPT-6.2 Sol at reasoning effort max (ChatGPT Work), run FIXS09_34_062

Page: cote 34, scan 62. Written by tools/done.py from out/progress.log, 2026-12-01 15:18:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 28 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 4 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 8 |
| PLAIN | 3 |
| SKELETON | 4 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 16 |
| low | 5 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 11:00:35 UTC  PLACES  places=23 pictures=6 his=0 placed_by_map=0
2026-12-01 11:02:52 UTC  CROP  P01 P01_c01.jpg scan_box=966,66,1046,123 size=700x499
2026-12-01 11:03:12 UTC  CROP  P02 P02_c01.jpg scan_box=1166,76,1536,135 size=700x112
2026-12-01 11:03:24 UTC  CROP  P03 P03_c01.jpg scan_box=477,129,555,195 size=700x592
2026-12-01 11:03:32 UTC  CROP  P04 P04_c01.jpg scan_box=1014,143,1114,196 size=700x371
2026-12-01 11:03:40 UTC  CROP  P05 P05_c01.jpg scan_box=1350,137,1539,200 size=700x233
2026-12-01 11:03:45 UTC  CROP  P06 P06_c01.jpg scan_box=225,328,421,412 size=700x300
2026-12-01 11:03:58 UTC  CROP  P07 P07_c01.jpg scan_box=188,398,616,500 size=700x167
2026-12-01 11:04:05 UTC  CROP  P08 P08_c01.jpg scan_box=1054,404,1615,509 size=700x131
2026-12-01 11:04:08 UTC  CROP  P09 P09_c01.jpg scan_box=504,546,744,617 size=700x207
2026-12-01 11:04:14 UTC  CROP  P10 P10_c01.jpg scan_box=1268,554,1624,643 size=700x175
2026-12-01 11:04:19 UTC  CROP  P11 P11_c01.jpg scan_box=1232,1296,1326,1380 size=700x626
2026-12-01 11:04:24 UTC  CROP  P12 P12_c01.jpg scan_box=632,854,716,919 size=700x542
2026-12-01 11:04:31 UTC  CROP  P13 P13_c01.jpg scan_box=237,1032,502,1111 size=700x209
2026-12-01 11:04:35 UTC  CROP  P14 P14_c01.jpg scan_box=713,927,1085,1013 size=700x162
2026-12-01 11:04:40 UTC  CROP  P14 P14_c02.jpg scan_box=1060,895,1613,1017 size=700x154
2026-12-01 11:04:48 UTC  CROP  P15 P15_c01.jpg scan_box=973,1111,1165,1171 size=700x219
2026-12-01 11:04:53 UTC  CROP  P16 P16_c01.jpg scan_box=449,1170,801,1255 size=700x169
2026-12-01 11:05:00 UTC  CROP  P16 P16_c02.jpg scan_box=253,1207,453,1268 size=700x214
2026-12-01 11:05:09 UTC  CROP  P17 P17_c01.jpg scan_box=244,1285,290,1337 size=619x700
2026-12-01 11:05:13 UTC  CROP  P18 P18_c01.jpg scan_box=256,1302,479,1383 size=700x254
2026-12-01 11:05:16 UTC  CROP  P19 P19_c01.jpg scan_box=264,1448,429,1513 size=700x276 on=G05
2026-12-01 11:05:21 UTC  CROP  P19 P19_c02.jpg scan_box=263,1489,607,1554 size=700x132 on=G05
2026-12-01 11:05:25 UTC  CROP  P20 P20_c01.jpg scan_box=495,1654,602,1730 size=700x497
2026-12-01 11:05:29 UTC  CROP  P21 P21_c01.jpg scan_box=1348,1649,1530,1702 size=700x204
2026-12-01 11:05:31 UTC  CROP  P22 P22_c01.jpg scan_box=676,1914,1054,2013 size=700x183
2026-12-01 11:05:32 UTC  CROP  P23 P23_c01.jpg scan_box=702,903,1253,1041 size=700x175 on=page.jpg
2026-12-01 11:05:33 UTC  CROP  P23 P23_c02.jpg scan_box=1245,896,1481,1026 size=700x386 on=page.jpg
2026-12-01 11:06:37 UTC  CROP  P11 P11_c02.jpg scan_box=1250,745,1338,839 size=655x700 on=G02
2026-12-01 11:07:28 UTC  READINGS  places=23 letters=39 seen_sha256=d0a921ef1202a5f85035bf641c4035af3bb6a62e9b7d1a319503578f10e86a06
2026-12-01 11:08:25 UTC  CROP  P14 P14_c03.jpg scan_box=622,1005,705,1064 size=700x498
2026-12-01 11:08:26 UTC  CROP  P05 P05_c02.jpg scan_box=1330,123,1573,201 size=700x225
2026-12-01 11:10:08 UTC  APPLY  places=23 changed=9 page_sha256=5e402439dc69ce79f410f19ca1972dcd4fb9699b28b452c61703ae7cef6d3566 answers_sha256=8c01c20577671978326eb3f962947a819244e2f8e7007a6764014bd0882fff86 unknown_commands=0
2026-12-01 11:10:08 UTC  DONE  all conditions hold
2026-12-01 15:18:08 UTC  DONE  all conditions hold
```
