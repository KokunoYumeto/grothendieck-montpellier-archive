# How the run worked: Q93_23_93_066

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_23_93_066

Page: cote 93, scan 66. Written by tools/done.py from out/progress.log, 2026-12-03 08:59:23 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 9 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 2 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 4 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 15 |
| low | 4 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 11 |
| kept, without a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:47:06 UTC  PLACES  places=22 pictures=6 his=0 placed_by_map=31
2026-12-03 08:48:09 UTC  CROP  P03 P03_c01.jpg scan_box=1475,83,1624,136 size=700x249
2026-12-03 08:48:09 UTC  CROP  P04 P04_c01.jpg scan_box=370,145,586,230 size=700x275
2026-12-03 08:48:09 UTC  CROP  P05 P05_c01.jpg scan_box=1171,189,1290,264 size=700x441
2026-12-03 08:48:09 UTC  CROP  P09 P09_c01.jpg scan_box=245,458,303,524 size=615x700
2026-12-03 08:48:09 UTC  CROP  P14 P14_c01.jpg scan_box=327,593,502,691 size=700x392
2026-12-03 08:48:09 UTC  CROP  P14 P14_c02.jpg scan_box=541,602,923,693 size=700x167
2026-12-03 08:48:10 UTC  CROP  P16 P16_c01.jpg scan_box=363,749,799,817 size=700x109
2026-12-03 08:48:10 UTC  CROP  P16 P16_c02.jpg scan_box=365,816,783,884 size=700x114
2026-12-03 08:48:10 UTC  CROP  P18 P18_c01.jpg scan_box=403,944,773,1079 size=700x255
2026-12-03 08:48:10 UTC  CROP  P18 P18_c02.jpg scan_box=336,1154,458,1221 size=700x384
2026-12-03 08:48:10 UTC  CROP  P19 P19_c01.jpg scan_box=317,1244,376,1303 size=700x700
2026-12-03 08:48:10 UTC  CROP  P21 P21_c01.jpg scan_box=580,1244,785,1310 size=700x225
2026-12-03 08:48:11 UTC  CROP  P23 P23_c01.jpg scan_box=220,1335,651,1533 size=700x322
2026-12-03 08:48:11 UTC  CROP  P24 P24_c01.jpg scan_box=466,1547,794,1612 size=700x139
2026-12-03 08:48:11 UTC  CROP  P25 P25_c01.jpg scan_box=895,1525,974,1589 size=700x567
2026-12-03 08:48:11 UTC  CROP  P29 P29_c01.jpg scan_box=766,1678,840,1736 size=700x549
2026-12-03 08:48:11 UTC  CROP  P30 P30_c01.jpg scan_box=269,1760,514,1822 size=700x177
2026-12-03 08:48:11 UTC  CROP  P31 P31_c01.jpg scan_box=504,1785,760,1890 size=700x287
2026-12-03 08:48:11 UTC  CROP  P31 P31_c02.jpg scan_box=766,1759,961,1875 size=700x416
2026-12-03 08:48:12 UTC  CROP  P33 P33_c01.jpg scan_box=12,1631,284,1963 size=573x700 on=page.jpg
2026-12-03 08:50:13 UTC  READINGS  places=22 letters=44 seen_sha256=77ac187f8a9786edc2788015d84ea3d8f87b1a84fc1f9237bc6bb6f1ac73b162
2026-12-03 08:51:30 UTC  CROP  P23 P23_c02.jpg scan_box=727,1421,1050,1505 size=700x182 on=G05
2026-12-03 08:51:30 UTC  CROP  P23 P23_c03.jpg scan_box=1065,1414,1569,1510 size=700x133 on=G05
2026-12-03 08:51:31 UTC  CROP  P33 P33_c02.jpg scan_box=89,1788,238,1863 size=700x352 on=M01
2026-12-03 08:51:31 UTC  CROP  P16 P16_c03.jpg scan_box=366,818,449,891 size=700x616
2026-12-03 08:51:31 UTC  CROP  P13 P13_c01.jpg scan_box=453,524,917,597 size=700x110 on=G02
2026-12-03 08:51:31 UTC  CROP  P24 P24_c02.jpg scan_box=1201,1583,1297,1665 size=700x598 on=G05
2026-12-03 08:52:12 UTC  CROP  P24 P24_c03.jpg scan_box=375,57,463,131 size=700x589 on=G01
2026-12-03 08:52:13 UTC  CROP  P24 P24_c04.jpg scan_box=580,305,672,380 size=700x571 on=G01
2026-12-03 08:52:13 UTC  CROP  P24 P24_c05.jpg scan_box=462,1544,523,1617 size=585x700
2026-12-03 08:53:52 UTC  APPLY  places=22 changed=5 page_sha256=c504e765b4035afd8cd5da65adfa9a4dc90a92240a413abf0ea78c3c0a5edfed answers_sha256=345e72d0c6e2e935d45cd2d46d8428a73be31b0b00e0586bbbb8e780c7602869 unknown_commands=0
2026-12-03 08:53:52 UTC  DONE  all conditions hold
2026-12-03 08:59:23 UTC  DONE  all conditions hold
```
