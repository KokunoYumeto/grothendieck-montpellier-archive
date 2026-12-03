# How the run worked: Q156x9_23_156-9_115

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x9_23_156-9_115

Page: cote 156-9, scan 115. Written by tools/done.py from out/progress.log, 2026-12-03 14:11:52 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 9 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 3 |
| SKELETON | 7 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 13 |
| low | 1 |
| medium | 8 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:05:22 UTC  PLACES  places=22 pictures=5 his=0 placed_by_map=23
2026-12-03 14:06:35 UTC  CROP  P01 P01_c01.jpg scan_box=603,27,731,124 size=700x530 on=page.jpg
2026-12-03 14:06:35 UTC  CROP  P02 P02_c01.jpg scan_box=860,164,1162,255 size=700x211
2026-12-03 14:06:35 UTC  CROP  P04 P04_c01.jpg scan_box=942,437,1159,532 size=700x306
2026-12-03 14:06:35 UTC  CROP  P05 P05_c01.jpg scan_box=1170,441,1494,522 size=700x175
2026-12-03 14:06:35 UTC  CROP  P06 P06_c01.jpg scan_box=676,541,945,633 size=700x239
2026-12-03 14:06:36 UTC  CROP  P07 P07_c01.jpg scan_box=546,625,1035,740 size=700x165
2026-12-03 14:06:36 UTC  CROP  P08 P08_c01.jpg scan_box=1473,615,1608,707 size=700x477
2026-12-03 14:06:36 UTC  CROP  P09 P09_c01.jpg scan_box=525,767,893,897 size=700x247
2026-12-03 14:06:36 UTC  CROP  P10 P10_c01.jpg scan_box=347,1030,528,1137 size=700x414
2026-12-03 14:06:36 UTC  CROP  P12 P12_c01.jpg scan_box=746,1086,929,1203 size=700x448
2026-12-03 14:06:36 UTC  CROP  P13 P13_c01.jpg scan_box=209,1228,880,1360 size=700x138
2026-12-03 14:06:37 UTC  CROP  P14 P14_c01.jpg scan_box=1117,1189,1199,1273 size=683x700
2026-12-03 14:06:37 UTC  CROP  P15 P15_c01.jpg scan_box=1192,1274,1382,1379 size=700x387
2026-12-03 14:06:37 UTC  CROP  P16 P16_c01.jpg scan_box=250,1384,631,1525 size=700x259
2026-12-03 14:06:37 UTC  CROP  P17 P17_c01.jpg scan_box=366,1492,786,1617 size=700x208
2026-12-03 14:06:37 UTC  CROP  P18 P18_c01.jpg scan_box=1302,1395,1497,1577 size=700x653
2026-12-03 14:06:37 UTC  CROP  P19 P19_c01.jpg scan_box=1448,1481,1637,1593 size=700x415
2026-12-03 14:06:38 UTC  CROP  P20 P20_c01.jpg scan_box=560,1604,957,1735 size=700x231
2026-12-03 14:06:38 UTC  CROP  P21 P21_c01.jpg scan_box=1161,1805,1454,1925 size=700x287
2026-12-03 14:06:38 UTC  CROP  P22 P22_c01.jpg scan_box=790,1961,1141,2051 size=700x179
2026-12-03 14:06:38 UTC  CROP  P23 P23_c01.jpg scan_box=1126,2055,1194,2128 size=652x700
2026-12-03 14:06:38 UTC  CROP  P24 P24_c01.jpg scan_box=19,1835,455,2230 size=700x634 on=page.jpg
2026-12-03 14:07:44 UTC  CROP  P05 P05_c02.jpg scan_box=1170,448,1254,522 size=700x617
2026-12-03 14:07:45 UTC  CROP  P15 P15_c02.jpg scan_box=1178,1232,1391,1368 size=700x447
2026-12-03 14:07:45 UTC  CROP  P20 P20_c02.jpg scan_box=861,1610,944,1719 size=533x700
2026-12-03 14:07:45 UTC  CROP  P24 P24_c02.jpg scan_box=299,1823,467,2015 size=612x700 on=page.jpg
2026-12-03 14:08:53 UTC  READINGS  places=22 letters=42 seen_sha256=f598ef2aaa694c8f06e7d3f98b284b0c77a2c0c22cddaca0597a05d6214324e0
2026-12-03 14:11:52 UTC  APPLY  places=22 changed=15 page_sha256=eb1021c038f824672d01a52ae6a849a855ddf66fb38422092308c3d5b89a940f answers_sha256=aac5c912fd78519ffa167364d80c3aa4d80554165c68717ed68c105894772b4d unknown_commands=0
2026-12-03 14:11:52 UTC  DONE  all conditions hold
```
