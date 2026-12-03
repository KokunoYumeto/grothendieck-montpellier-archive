# How the run worked: Q57_13_57_193

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_13_57_193

Page: cote 57, scan 193. Written by tools/done.py from out/progress.log, 2026-12-03 16:00:50 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 3 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 6 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 10 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:36:06 UTC  PLACES  places=15 pictures=6 his=0 placed_by_map=18
2026-12-03 15:38:13 UTC  CROP  P01 P01_c01.jpg scan_box=1371,255,1506,335 size=700x415
2026-12-03 15:38:13 UTC  CROP  P01 P01_c02.jpg scan_box=1556,260,1652,349 size=700x649
2026-12-03 15:38:14 UTC  CROP  P02 P02_c01.jpg scan_box=1214,342,1615,448 size=700x185
2026-12-03 15:38:14 UTC  CROP  P03 P03_c01.jpg scan_box=528,487,827,561 size=700x173
2026-12-03 15:38:14 UTC  CROP  P06 P06_c01.jpg scan_box=1167,782,1469,844 size=700x144
2026-12-03 15:38:15 UTC  CROP  P06 P06_c02.jpg scan_box=1260,811,1671,868 size=700x97
2026-12-03 15:38:15 UTC  CROP  P07 P07_c01.jpg scan_box=564,1086,807,1135 size=700x141
2026-12-03 15:38:16 UTC  CROP  P09 P09_c01.jpg scan_box=502,1164,565,1237 size=604x700
2026-12-03 15:38:17 UTC  CROP  P10 P10_c01.jpg scan_box=1018,1173,1177,1245 size=700x317
2026-12-03 15:38:17 UTC  CROP  P11 P11_c01.jpg scan_box=692,1234,1046,1376 size=700x281
2026-12-03 15:38:17 UTC  CROP  P12 P12_c01.jpg scan_box=522,1386,732,1457 size=700x237
2026-12-03 15:38:18 UTC  CROP  P14 P14_c01.jpg scan_box=467,1631,585,1701 size=700x415
2026-12-03 15:38:18 UTC  CROP  P15 P15_c01.jpg scan_box=1261,1595,1503,1671 size=700x220
2026-12-03 15:38:19 UTC  CROP  P17 P17_c01.jpg scan_box=1121,1944,1379,2009 size=700x176
2026-12-03 15:38:19 UTC  CROP  P18 P18_c01.jpg scan_box=518,2090,831,2171 size=700x181
2026-12-03 15:38:19 UTC  CROP  P18 P18_c02.jpg scan_box=777,2086,1181,2164 size=700x135
2026-12-03 15:40:18 UTC  CROP  P12 P12_c02.jpg scan_box=639,1442,729,1494 size=700x404
2026-12-03 15:40:18 UTC  CROP  P05 P05_c01.jpg scan_box=793,706,1021,794 size=700x270
2026-12-03 15:41:06 UTC  READINGS  places=15 letters=30 seen_sha256=429cd2c28b2b403cb84fae528da67de52e6af6bbbd9fdf6a528f7c3edd23b628
2026-12-03 15:42:44 UTC  CROP  X01 X01_c01.jpg scan_box=1405,852,1503,918 size=700x471 on=G02
2026-12-03 15:42:45 UTC  CROP  P04 P04_c01.jpg scan_box=486,609,643,685 size=700x339
2026-12-03 15:48:12 UTC  CROP  X02 X02_c01.jpg scan_box=482,614,648,682 size=700x287 on=G01
2026-12-03 15:48:12 UTC  CROP  X03 X03_c01.jpg scan_box=1043,612,1347,683 size=700x163 on=G01
2026-12-03 15:50:08 UTC  APPLY  places=15 changed=12 page_sha256=84be7b22714f9e9b4a4e18f22884366556e7e336bc109b5f900fd74cc15c56d0 answers_sha256=4841a02aa5cfda2d32ca02fa3c77df634287f764663bedaaf02abc363aa117ba unknown_commands=0
2026-12-03 15:50:08 UTC  DONE  all conditions hold
2026-12-03 16:00:50 UTC  DONE  all conditions hold
```
