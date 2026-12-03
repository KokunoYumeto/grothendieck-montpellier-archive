# How the run worked: Q156x9_03_156-9_012

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x9_03_156-9_012

Page: cote 156-9, scan 12. Written by tools/done.py from out/progress.log, 2026-12-03 12:53:57 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 27 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

27 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 7 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 5 |
| SKELETON | 5 |
| STROKE | 13 |

| confidence | places |
|---|---|
| high | 20 |
| low | 5 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 12 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:21:09 UTC  PLACES  places=27 pictures=6 his=0 placed_by_map=39
2026-12-03 12:22:58 UTC  CROP  P02 P02_c01.jpg scan_box=676,268,804,339 size=700x388
2026-12-03 12:22:58 UTC  CROP  P03 P03_c01.jpg scan_box=597,347,912,444 size=700x216
2026-12-03 12:22:59 UTC  CROP  P03 P03_c02.jpg scan_box=1134,321,1464,418 size=700x206
2026-12-03 12:22:59 UTC  CROP  P04 P04_c01.jpg scan_box=505,480,594,550 size=700x551
2026-12-03 12:23:00 UTC  CROP  P07 P07_c01.jpg scan_box=1219,533,1306,623 size=677x700
2026-12-03 12:23:00 UTC  CROP  P08 P08_c01.jpg scan_box=823,655,1049,729 size=700x229
2026-12-03 12:23:01 UTC  CROP  P09 P09_c01.jpg scan_box=1068,654,1248,727 size=700x284
2026-12-03 12:23:01 UTC  CROP  P11 P11_c01.jpg scan_box=815,740,1071,833 size=700x254
2026-12-03 12:23:01 UTC  CROP  P13 P13_c01.jpg scan_box=1105,799,1645,909 size=700x143
2026-12-03 12:23:02 UTC  CROP  P17 P17_c01.jpg scan_box=653,1197,1219,1297 size=700x124
2026-12-03 12:23:02 UTC  CROP  P18 P18_c01.jpg scan_box=302,1336,454,1425 size=700x410
2026-12-03 12:23:03 UTC  CROP  P19 P19_c01.jpg scan_box=746,1326,853,1388 size=700x406
2026-12-03 12:23:03 UTC  CROP  P21 P21_c01.jpg scan_box=605,1367,1146,1485 size=700x153
2026-12-03 12:23:03 UTC  CROP  P22 P22_c01.jpg scan_box=641,1502,955,1566 size=700x143
2026-12-03 12:23:04 UTC  CROP  P23 P23_c01.jpg scan_box=1248,1460,1502,1543 size=700x229
2026-12-03 12:23:04 UTC  CROP  P24 P24_c01.jpg scan_box=288,1547,976,1628 size=700x82
2026-12-03 12:23:05 UTC  CROP  P25 P25_c01.jpg scan_box=1044,1585,1229,1695 size=700x416
2026-12-03 12:23:05 UTC  CROP  P29 P29_c01.jpg scan_box=279,1870,438,1927 size=700x251
2026-12-03 12:23:05 UTC  CROP  P30 P30_c01.jpg scan_box=543,1802,818,1892 size=700x229
2026-12-03 12:23:06 UTC  CROP  P31 P31_c01.jpg scan_box=1049,1782,1222,1867 size=700x344
2026-12-03 12:23:06 UTC  CROP  P33 P33_c01.jpg scan_box=852,1862,1102,1949 size=700x244
2026-12-03 12:23:07 UTC  CROP  P34 P34_c01.jpg scan_box=1370,1860,1669,1945 size=700x199
2026-12-03 12:23:07 UTC  CROP  P36 P36_c01.jpg scan_box=303,2148,786,2246 size=700x142
2026-12-03 12:23:07 UTC  CROP  P37 P37_c01.jpg scan_box=571,2136,937,2271 size=700x258
2026-12-03 12:23:08 UTC  CROP  P38 P38_c01.jpg scan_box=1081,2189,1220,2269 size=700x403
2026-12-03 12:23:08 UTC  CROP  P39 P39_c01.jpg scan_box=1039,2264,1181,2343 size=700x389
2026-12-03 12:23:09 UTC  CROP  P40 P40_c01.jpg scan_box=19,638,267,1236 size=290x700 on=page.jpg
2026-12-03 12:24:42 UTC  READINGS  places=27 letters=54 seen_sha256=16740192b50926eaa51016472312ab38a6f0ce3615a34f377cb428deb0a4a796
2026-12-03 12:26:08 UTC  CROP  P02 P02_c02.jpg scan_box=729,168,1251,265 size=700x130
2026-12-03 12:26:09 UTC  CROP  P21 P21_c02.jpg scan_box=1172,1349,1552,1460 size=700x204
2026-12-03 12:26:09 UTC  CROP  P40 P40_c02.jpg scan_box=19,993,211,1236 size=553x700 on=page.jpg
2026-12-03 12:29:59 UTC  APPLY  places=27 changed=14 page_sha256=00e0a9c472e7e1d24c3d591de1f6e78a52e55e9272d0ec3f4ebbfad6383285b8 answers_sha256=4c6240e0c40e984943b4acd4491f2e3f949d21683aeacb03a772ba33cf7592f4 unknown_commands=0
2026-12-03 12:29:59 UTC  DONE  all conditions hold
2026-12-03 12:53:57 UTC  APPLY  places=27 changed=14 page_sha256=16e3902f3f44ce3113dca21280cb02c21016eb697a2dde0831c54e23af68f9b3 answers_sha256=b97c923f55a5b86ab4e82732b7bd54c097e84c35f9e20b67544dc1b5adb14897 unknown_commands=0
2026-12-03 12:53:57 UTC  DONE  all conditions hold
```
