# How the run worked: Q84_09_84_132

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q84_09_84_132

Page: cote 84, scan 132. Written by tools/done.py from out/progress.log, 2026-12-03 08:35:22 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 30 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 6 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 6 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 13 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 5.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:21:35 UTC  PLACES  places=18 pictures=2 his=0 placed_by_map=18
2026-12-03 08:23:01 UTC  CROP  P01 P01_c01.jpg scan_box=560,29,882,115 size=700x187
2026-12-03 08:23:01 UTC  CROP  P01 P01_c02.jpg scan_box=198,26,478,130 size=700x260
2026-12-03 08:23:02 UTC  CROP  P02 P02_c01.jpg scan_box=583,114,799,194 size=700x259
2026-12-03 08:23:02 UTC  CROP  P02 P02_c02.jpg scan_box=1705,19,2107,130 size=700x193
2026-12-03 08:23:02 UTC  CROP  P03 P03_c01.jpg scan_box=822,223,1052,440 size=700x660
2026-12-03 08:23:02 UTC  CROP  P03 P03_c02.jpg scan_box=1019,324,1340,484 size=700x349
2026-12-03 08:23:02 UTC  CROP  P04 P04_c01.jpg scan_box=545,552,785,645 size=700x271
2026-12-03 08:23:02 UTC  CROP  P05 P05_c01.jpg scan_box=1132,543,1390,635 size=700x250
2026-12-03 08:23:02 UTC  CROP  P06 P06_c01.jpg scan_box=902,608,1206,738 size=700x299 on=G02
2026-12-03 08:23:02 UTC  CROP  P06 P06_c02.jpg scan_box=1429,612,1651,718 size=700x334 on=G02
2026-12-03 08:23:03 UTC  CROP  P07 P07_c01.jpg scan_box=680,672,942,786 size=700x305 on=G02
2026-12-03 08:23:03 UTC  CROP  P07 P07_c02.jpg scan_box=820,762,1184,908 size=700x281 on=G02
2026-12-03 08:23:03 UTC  CROP  P08 P08_c01.jpg scan_box=1719,332,2303,537 size=700x246 on=G01
2026-12-03 08:23:03 UTC  CROP  P09 P09_c01.jpg scan_box=1441,686,1885,820 size=700x211
2026-12-03 08:23:03 UTC  CROP  P10 P10_c01.jpg scan_box=327,1015,1016,1116 size=700x103
2026-12-03 08:23:03 UTC  CROP  P11 P11_c01.jpg scan_box=327,1179,1064,1306 size=700x121
2026-12-03 08:23:03 UTC  CROP  P12 P12_c01.jpg scan_box=533,1261,1068,1365 size=700x136
2026-12-03 08:23:03 UTC  CROP  P13 P13_c01.jpg scan_box=1657,856,2156,1000 size=700x202
2026-12-03 08:23:04 UTC  CROP  P13 P13_c02.jpg scan_box=1375,980,1993,1100 size=700x136
2026-12-03 08:23:04 UTC  CROP  P14 P14_c01.jpg scan_box=1980,1053,2224,1142 size=700x255
2026-12-03 08:23:04 UTC  CROP  P15 P15_c01.jpg scan_box=1138,1065,1605,1168 size=700x154
2026-12-03 08:23:04 UTC  CROP  P16 P16_c01.jpg scan_box=97,1369,222,1497 size=684x700
2026-12-03 08:23:04 UTC  CROP  P17 P17_c01.jpg scan_box=684,1305,984,1417 size=700x261
2026-12-03 08:23:04 UTC  CROP  P18 P18_c01.jpg scan_box=1024,1299,1446,1427 size=700x212
2026-12-03 08:23:04 UTC  CROP  P18 P18_c02.jpg scan_box=736,1415,1272,1649 size=700x306
2026-12-03 08:24:05 UTC  CROP  P01 P01_c03.jpg scan_box=883,44,1157,112 size=700x174
2026-12-03 08:24:05 UTC  CROP  P18 P18_c03.jpg scan_box=1074,1365,1645,1509 size=700x177
2026-12-03 08:24:05 UTC  CROP  P03 P03_c03.jpg scan_box=483,285,817,544 size=700x543
2026-12-03 08:24:06 UTC  CROP  X01 X01_c01.jpg scan_box=2052,964,2294,1252 size=588x700 on=G02
2026-12-03 08:24:06 UTC  CROP  P14 P14_c02.jpg scan_box=1786,980,1983,1090 size=700x391
2026-12-03 08:25:16 UTC  READINGS  places=18 letters=36 seen_sha256=28255aa45b2560b67e903d057456b942d91e8749f9d3619426c3a74c71331641
2026-12-03 08:32:32 UTC  CROP  P08 P08_c02.jpg scan_box=227,846,617,968 size=700x219 on=G02
2026-12-03 08:34:50 UTC  APPLY  places=18 changed=8 page_sha256=86116c87dbec96002c5ef56a74cff653a454232a7dd6566e743a1dc534a65d87 answers_sha256=dd3b317dca798d7fb69945d4a4c0668929de9ccfb0b7d7e006ce92b59138687a unknown_commands=1
2026-12-03 08:34:50 UTC  DONE  all conditions hold
2026-12-03 08:35:22 UTC  APPLY  places=18 changed=8 page_sha256=81eb144e1f010454ec7e1b680ff7c4ae14ffb263a5d7fda7607b48c350f676da answers_sha256=10fc502510281e8c10ba5a68dcdb5bcaa1fd88d07c06db77f0a8a4fb2ce1c627 unknown_commands=0
2026-12-03 08:35:22 UTC  DONE  all conditions hold
```
