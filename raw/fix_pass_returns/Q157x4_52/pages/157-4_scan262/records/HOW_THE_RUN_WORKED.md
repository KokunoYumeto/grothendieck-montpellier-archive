# How the run worked: Q157x4_52_157-4_262

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_52_157-4_262

Page: cote 157-4, scan 262. Written by tools/done.py from out/progress.log, 2026-12-03 15:22:33 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| mine | 13 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 10 |
| PAGE | 1 |
| SENSE | 5 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 9 |
| low | 8 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:07:34 UTC  PLACES  places=21 pictures=3 his=0 placed_by_map=36
2026-12-03 15:08:41 UTC  CROP  P03 P03_c01.jpg scan_box=570,282,878,364 size=700x186
2026-12-03 15:08:41 UTC  CROP  P07 P07_c01.jpg scan_box=818,323,1497,401 size=700x80
2026-12-03 15:08:42 UTC  CROP  P08 P08_c01.jpg scan_box=934,476,1054,559 size=700x484
2026-12-03 15:08:42 UTC  CROP  P10 P10_c01.jpg scan_box=984,509,1141,600 size=700x406
2026-12-03 15:08:43 UTC  CROP  P12 P12_c01.jpg scan_box=596,656,952,748 size=700x181
2026-12-03 15:08:43 UTC  CROP  P13 P13_c01.jpg scan_box=231,753,653,853 size=700x166
2026-12-03 15:08:44 UTC  CROP  P15 P15_c01.jpg scan_box=795,727,1059,803 size=700x202
2026-12-03 15:08:44 UTC  CROP  P16 P16_c01.jpg scan_box=251,930,484,1017 size=700x261
2026-12-03 15:08:45 UTC  CROP  P18 P18_c01.jpg scan_box=701,1055,1242,1148 size=700x120
2026-12-03 15:08:45 UTC  CROP  P18 P18_c02.jpg scan_box=1056,981,1630,1088 size=700x130
2026-12-03 15:08:46 UTC  CROP  P20 P20_c01.jpg scan_box=256,1284,500,1392 size=700x310
2026-12-03 15:08:47 UTC  CROP  P21 P21_c01.jpg scan_box=443,1309,514,1400 size=546x700
2026-12-03 15:08:47 UTC  CROP  P22 P22_c01.jpg scan_box=524,1280,751,1391 size=700x342
2026-12-03 15:08:48 UTC  CROP  P23 P23_c01.jpg scan_box=1100,1163,1634,1299 size=700x178
2026-12-03 15:08:48 UTC  CROP  P25 P25_c01.jpg scan_box=264,1470,840,1589 size=700x145
2026-12-03 15:08:48 UTC  CROP  P28 P28_c01.jpg scan_box=806,1546,998,1650 size=700x379
2026-12-03 15:08:49 UTC  CROP  P29 P29_c01.jpg scan_box=652,1584,1361,1738 size=700x152
2026-12-03 15:08:49 UTC  CROP  P30 P30_c01.jpg scan_box=767,1695,1063,1800 size=700x248
2026-12-03 15:08:50 UTC  CROP  P32 P32_c01.jpg scan_box=1481,1695,1646,1791 size=700x407 on=G03
2026-12-03 15:08:50 UTC  CROP  P33 P33_c01.jpg scan_box=277,1961,343,2056 size=486x700 on=G03
2026-12-03 15:08:51 UTC  CROP  P35 P35_c01.jpg scan_box=1039,1916,1368,2010 size=700x200 on=G03
2026-12-03 15:08:51 UTC  CROP  P36 P36_c01.jpg scan_box=647,2211,1057,2332 size=700x207
2026-12-03 15:08:52 UTC  CROP  P36 P36_c02.jpg scan_box=962,2181,1346,2283 size=700x186
2026-12-03 15:10:29 UTC  CROP  P30 P30_c02.jpg scan_box=919,1695,1189,1793 size=700x254
2026-12-03 15:10:58 UTC  READINGS  places=21 letters=21 seen_sha256=75d848bfda7fe9772a01b2c54dda682ac7342d2c3d028fb2a85fa1eedb728cf6
2026-12-03 15:12:12 UTC  CROP  P23 P23_c02.jpg scan_box=1444,1158,1606,1261 size=700x445
2026-12-03 15:14:03 UTC  APPLY  places=21 changed=15 page_sha256=c7d18f8566394e45a17177ca33b96c09f610374b51f97ef5d5665cf4670b73f9 answers_sha256=73e2a6a1c3f2ddc04bc747fa3add76fffcd384f1d014fdb7eb84b7660bc0a451 unknown_commands=0
2026-12-03 15:14:04 UTC  DONE  all conditions hold
2026-12-03 15:22:33 UTC  DONE  all conditions hold
```
