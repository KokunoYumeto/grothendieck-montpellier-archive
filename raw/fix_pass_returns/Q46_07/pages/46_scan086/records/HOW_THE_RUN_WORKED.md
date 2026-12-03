# How the run worked: Q46_07_46_086

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q46_07_46_086

Page: cote 46, scan 86. Written by tools/done.py from out/progress.log, 2026-12-03 14:19:22 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 6 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 4 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 12 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:14:50 UTC  PLACES  places=16 pictures=5 his=0 placed_by_map=26
2026-12-03 14:15:46 UTC  CROP  P02 P02_c01.jpg scan_box=1058,49,1162,123 size=700x498
2026-12-03 14:15:46 UTC  CROP  P03 P03_c01.jpg scan_box=726,124,851,178 size=700x302
2026-12-03 14:15:46 UTC  CROP  P04 P04_c01.jpg scan_box=500,184,763,282 size=700x261
2026-12-03 14:15:46 UTC  CROP  P04 P04_c02.jpg scan_box=1054,185,1248,336 size=700x545
2026-12-03 14:15:46 UTC  CROP  P06 P06_c01.jpg scan_box=480,329,629,374 size=700x211
2026-12-03 14:15:47 UTC  CROP  P08 P08_c01.jpg scan_box=1252,321,1444,395 size=700x270
2026-12-03 14:15:47 UTC  CROP  P11 P11_c01.jpg scan_box=1251,890,1350,953 size=700x445
2026-12-03 14:15:47 UTC  CROP  P13 P13_c01.jpg scan_box=1188,997,1565,1082 size=700x158
2026-12-03 14:15:47 UTC  CROP  P14 P14_c01.jpg scan_box=314,1136,528,1227 size=700x298
2026-12-03 14:15:47 UTC  CROP  P15 P15_c01.jpg scan_box=635,1097,929,1379 size=700x671
2026-12-03 14:15:47 UTC  CROP  P15 P15_c02.jpg scan_box=1017,1100,1374,1387 size=700x563
2026-12-03 14:15:48 UTC  CROP  P16 P16_c01.jpg scan_box=1370,1294,1473,1394 size=700x680
2026-12-03 14:15:48 UTC  CROP  P17 P17_c01.jpg scan_box=683,1428,767,1495 size=700x558
2026-12-03 14:15:48 UTC  CROP  P20 P20_c01.jpg scan_box=1309,1538,1468,1606 size=700x299
2026-12-03 14:15:48 UTC  CROP  P21 P21_c01.jpg scan_box=800,1605,1103,1691 size=700x199
2026-12-03 14:15:48 UTC  CROP  P22 P22_c01.jpg scan_box=365,1783,1097,1899 size=700x111
2026-12-03 14:15:48 UTC  CROP  P23 P23_c01.jpg scan_box=616,1864,1133,1955 size=700x123
2026-12-03 14:15:48 UTC  CROP  P24 P24_c01.jpg scan_box=972,1921,1356,2008 size=700x159
2026-12-03 14:16:56 UTC  READINGS  places=16 letters=30 seen_sha256=1d3d0e774f9b8b77dbdd90fac164b3ffb6110a2e683d26dfc48928c14a769d96
2026-12-03 14:18:00 UTC  CROP  P13 P13_c02.jpg scan_box=777,963,1070,1044 size=700x194
2026-12-03 14:18:00 UTC  CROP  P22 P22_c02.jpg scan_box=1103,1695,1645,1761 size=700x85
2026-12-03 14:18:01 UTC  CROP  P18 P18_c01.jpg scan_box=1133,1400,1406,1490 size=700x231 on=G03
2026-12-03 14:19:22 UTC  APPLY  places=16 changed=8 page_sha256=5a9e1d35cf49601a332febaec3a029e1c4bd4814c20f5570b91897f678b9cd4b answers_sha256=bd6bb9a0d2478e8c536f6b554ed2c0ba2299fbbef5ef39709324a0624cc6f902 unknown_commands=0
2026-12-03 14:19:22 UTC  DONE  all conditions hold
```
