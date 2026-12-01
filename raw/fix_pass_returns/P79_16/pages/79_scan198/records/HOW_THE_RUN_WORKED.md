# How the run worked: P79_16_79_198

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_16_79_198

Page: cote 79, scan 198. Written by tools/done.py from out/progress.log, 2026-12-01 18:40:38 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 7 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 6 |
| SENSE | 4 |
| SKELETON | 5 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 13 |
| low | 2 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 18:34:23 UTC  PLACES  places=21 pictures=5 his=0 placed_by_map=27
2026-12-01 18:35:31 UTC  CROP  P01 P01_c01.jpg scan_box=1255,81,1338,145 size=700x540
2026-12-01 18:35:31 UTC  CROP  P04 P04_c01.jpg scan_box=1276,221,1631,310 size=700x175
2026-12-01 18:35:32 UTC  CROP  P05 P05_c01.jpg scan_box=307,382,416,444 size=700x398
2026-12-01 18:35:32 UTC  CROP  P08 P08_c01.jpg scan_box=306,484,468,574 size=700x389
2026-12-01 18:35:33 UTC  CROP  P10 P10_c01.jpg scan_box=369,786,907,918 size=700x172
2026-12-01 18:35:34 UTC  CROP  P12 P12_c01.jpg scan_box=582,996,851,1087 size=700x237
2026-12-01 18:35:34 UTC  CROP  P12 P12_c02.jpg scan_box=971,1009,1291,1100 size=700x199
2026-12-01 18:35:35 UTC  CROP  P13 P13_c01.jpg scan_box=650,1156,811,1226 size=700x304 on=G03
2026-12-01 18:35:37 UTC  CROP  P14 P14_c01.jpg scan_box=887,1161,1387,1358 size=700x276
2026-12-01 18:35:37 UTC  CROP  P15 P15_c01.jpg scan_box=1440,1115,1631,1239 size=700x454
2026-12-01 18:35:38 UTC  CROP  P17 P17_c01.jpg scan_box=284,1483,391,1565 size=700x536
2026-12-01 18:35:39 UTC  CROP  P18 P18_c01.jpg scan_box=531,1464,638,1552 size=700x576
2026-12-01 18:35:39 UTC  CROP  P19 P19_c01.jpg scan_box=1427,1410,1593,1483 size=700x308
2026-12-01 18:35:39 UTC  CROP  P22 P22_c01.jpg scan_box=1285,1610,1467,1702 size=700x354
2026-12-01 18:35:40 UTC  CROP  P23 P23_c01.jpg scan_box=314,1780,601,1882 size=700x249
2026-12-01 18:35:40 UTC  CROP  P24 P24_c01.jpg scan_box=1022,1717,1136,1799 size=700x504
2026-12-01 18:35:40 UTC  CROP  P25 P25_c01.jpg scan_box=1443,1673,1661,1770 size=700x311
2026-12-01 18:35:41 UTC  CROP  P26 P26_c01.jpg scan_box=781,1900,1025,2042 size=700x407
2026-12-01 18:35:41 UTC  CROP  P26 P26_c02.jpg scan_box=1289,1843,1515,1937 size=700x291
2026-12-01 18:35:42 UTC  CROP  P27 P27_c01.jpg scan_box=328,2115,710,2231 size=700x213
2026-12-01 18:35:42 UTC  CROP  P28 P28_c01.jpg scan_box=23,653,456,1123 size=645x700 on=G02
2026-12-01 18:35:43 UTC  CROP  P29 P29_c01.jpg scan_box=36,1227,404,1582 size=700x675
2026-12-01 18:36:21 UTC  CROP  P11 P11_c01.jpg scan_box=981,755,1196,855 size=700x326
2026-12-01 18:36:22 UTC  CROP  P28 P28_c02.jpg scan_box=33,1091,167,1201 size=700x575 on=G02
2026-12-01 18:36:59 UTC  READINGS  places=21 letters=40 seen_sha256=2a81b0462618df0a6553456f1898ccc32384e0d49400e2dff9971594a9dc270e
2026-12-01 18:37:52 UTC  CROP  P10 P10_c02.jpg scan_box=376,831,499,912 size=700x461
2026-12-01 18:37:53 UTC  CROP  P25 P25_c02.jpg scan_box=1135,1719,1408,1777 size=700x149
2026-12-01 18:37:54 UTC  CROP  P29 P29_c02.jpg scan_box=37,1364,324,1580 size=700x527
2026-12-01 18:40:37 UTC  APPLY  places=21 changed=14 page_sha256=bbd73298c9479b87258912825a4a741c2df145462b2929031234b0214ff7abf1 answers_sha256=ed2bc0f1ec576a9d5e635e9ea8bd7e1b3a7da51ad36ea441f8e948e5fe7dd0a4 unknown_commands=2
2026-12-01 18:40:38 UTC  DONE  all conditions hold
```
