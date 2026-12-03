# How the run worked: Q9_21_9_017

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q9_21_9_017

Page: cote 9, scan 17. Written by tools/done.py from out/progress.log, 2026-12-03 08:52:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 30 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 3 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 7 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 16 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 17 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:22:36 UTC  PLACES  places=23 pictures=5 his=0 placed_by_map=34
2026-12-03 08:23:41 UTC  CROP  P01 P01_c01.jpg scan_box=883,66,1103,145 size=700x251
2026-12-03 08:23:42 UTC  CROP  P02 P02_c01.jpg scan_box=1206,78,1312,131 size=700x350
2026-12-03 08:23:42 UTC  CROP  P03 P03_c01.jpg scan_box=657,164,724,218 size=700x564
2026-12-03 08:23:42 UTC  CROP  P04 P04_c01.jpg scan_box=620,118,1009,175 size=700x103
2026-12-03 08:23:42 UTC  CROP  P04 P04_c02.jpg scan_box=999,120,1196,177 size=700x203
2026-12-03 08:23:42 UTC  CROP  P05 P05_c01.jpg scan_box=868,176,1149,239 size=700x157
2026-12-03 08:23:42 UTC  CROP  P09 P09_c01.jpg scan_box=1039,317,1428,422 size=700x189
2026-12-03 08:23:42 UTC  CROP  P10 P10_c01.jpg scan_box=1474,335,1619,395 size=700x290
2026-12-03 08:23:43 UTC  CROP  P11 P11_c01.jpg scan_box=1388,454,1624,529 size=700x222
2026-12-03 08:23:43 UTC  CROP  P12 P12_c01.jpg scan_box=1420,529,1653,600 size=700x213
2026-12-03 08:23:43 UTC  CROP  P13 P13_c01.jpg scan_box=918,616,1081,704 size=700x378
2026-12-03 08:23:43 UTC  CROP  P14 P14_c01.jpg scan_box=1337,714,1572,791 size=700x229
2026-12-03 08:24:08 UTC  CROP  P16 P16_c01.jpg scan_box=932,892,1007,974 size=640x700
2026-12-03 08:24:08 UTC  CROP  P17 P17_c01.jpg scan_box=1233,892,1401,972 size=700x333
2026-12-03 08:24:08 UTC  CROP  P18 P18_c01.jpg scan_box=279,1025,418,1100 size=700x378
2026-12-03 08:24:08 UTC  CROP  P21 P21_c01.jpg scan_box=293,1213,657,1290 size=700x148
2026-12-03 08:24:08 UTC  CROP  P22 P22_c01.jpg scan_box=1024,1191,1416,1263 size=700x129
2026-12-03 08:24:09 UTC  CROP  P23 P23_c01.jpg scan_box=834,1310,1093,1396 size=700x232
2026-12-03 08:24:09 UTC  CROP  P24 P24_c01.jpg scan_box=313,1398,691,1477 size=700x146
2026-12-03 08:24:09 UTC  CROP  P29 P29_c01.jpg scan_box=1285,1481,1539,1574 size=700x256
2026-12-03 08:24:09 UTC  CROP  P30 P30_c01.jpg scan_box=830,1704,1076,1782 size=700x222
2026-12-03 08:24:09 UTC  CROP  P31 P31_c01.jpg scan_box=301,1790,537,1957 size=700x495
2026-12-03 08:24:09 UTC  CROP  P32 P32_c01.jpg scan_box=1104,1798,1529,1906 size=700x178
2026-12-03 08:24:09 UTC  CROP  P09 P09_c02.jpg scan_box=462,349,619,423 size=700x330
2026-12-03 08:24:09 UTC  CROP  P23 P23_c02.jpg scan_box=546,1319,802,1401 size=700x224
2026-12-03 08:24:55 UTC  CROP  P04 P04_c03.jpg scan_box=620,126,799,173 size=700x184
2026-12-03 08:24:55 UTC  CROP  P06 P06_c01.jpg scan_box=1342,163,1620,230 size=700x169
2026-12-03 08:24:55 UTC  CROP  P13 P13_c02.jpg scan_box=710,616,1153,708 size=700x145
2026-12-03 08:24:55 UTC  CROP  X01 X01_c01.jpg scan_box=684,256,1016,327 size=700x150 on=G01
2026-12-03 08:24:55 UTC  CROP  X02 X02_c01.jpg scan_box=299,1729,408,1788 size=700x379 on=G05
2026-12-03 08:25:51 UTC  READINGS  places=23 letters=46 seen_sha256=1fd501cb9ab6378f0072c5ef4279e3b769f55225cefe11666c61aca5877ccff3
2026-12-03 08:26:53 UTC  CROP  P13 P13_c03.jpg scan_box=1144,603,1480,702 size=700x206
2026-12-03 08:26:53 UTC  CROP  X03 X03_c01.jpg scan_box=1080,248,1340,323 size=700x202 on=G01
2026-12-03 08:30:10 UTC  APPLY  places=23 changed=8 page_sha256=aaf1d6f99ef46c75484e94bc3c51dc3271bff54b13448426e708e0137abada64 answers_sha256=8dcd5c6b541a0761c6b00c8f5ff6efc241b417c06ebbb2b00395ad3e39aafe35 unknown_commands=0
2026-12-03 08:30:10 UTC  DONE  all conditions hold
2026-12-03 08:52:02 UTC  DONE  all conditions hold
```
