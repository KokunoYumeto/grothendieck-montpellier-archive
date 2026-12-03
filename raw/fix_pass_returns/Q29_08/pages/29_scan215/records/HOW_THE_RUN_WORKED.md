# How the run worked: Q29_08_29_215

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q29_08_29_215

Page: cote 29, scan 215. Written by tools/done.py from out/progress.log, 2026-12-03 14:49:43 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 26 place pictures, 4 `_his` pictures |
| step 2, cut with crop.py | 31 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

26 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 7 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 4 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 22 |
| low | 3 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 15 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:33:55 UTC  PLACES  places=26 pictures=5 his=4 placed_by_map=38
2026-12-03 14:35:30 UTC  CROP  P01 P01_c01.jpg scan_box=1212,58,1433,136 size=700x247
2026-12-03 14:35:30 UTC  CROP  P02 P02_c01.jpg scan_box=1448,75,1560,149 size=700x462
2026-12-03 14:35:30 UTC  CROP  P03 P03_c01.jpg scan_box=212,146,504,310 size=700x393
2026-12-03 14:35:30 UTC  CROP  P04 P04_c01.jpg scan_box=712,145,910,209 size=700x226
2026-12-03 14:35:30 UTC  CROP  P05 P05_c01.jpg scan_box=970,133,1239,208 size=700x195
2026-12-03 14:35:30 UTC  CROP  P06 P06_c01.jpg scan_box=1494,157,1615,213 size=700x324
2026-12-03 14:35:30 UTC  CROP  P06 P06_c02.jpg scan_box=610,195,777,243 size=700x201
2026-12-03 14:35:31 UTC  CROP  P08 P08_c01.jpg scan_box=763,319,1106,398 size=700x161
2026-12-03 14:35:31 UTC  CROP  P10 P10_c01.jpg scan_box=581,364,683,442 size=700x535
2026-12-03 14:35:31 UTC  CROP  P11 P11_c01.jpg scan_box=904,387,959,451 size=602x700
2026-12-03 14:35:31 UTC  CROP  P12 P12_c01.jpg scan_box=1024,405,1216,466 size=700x222
2026-12-03 14:35:31 UTC  CROP  P13 P13_c01.jpg scan_box=607,445,669,513 size=638x700
2026-12-03 14:35:32 UTC  CROP  P14 P14_c01.jpg scan_box=768,452,833,525 size=623x700
2026-12-03 14:35:32 UTC  CROP  P16 P16_c01.jpg scan_box=594,537,703,599 size=700x398
2026-12-03 14:35:32 UTC  CROP  P17 P17_c01.jpg scan_box=466,636,689,727 size=700x286
2026-12-03 14:35:32 UTC  CROP  P20 P20_c01.jpg scan_box=1113,725,1396,802 size=700x190
2026-12-03 14:35:32 UTC  CROP  P21 P21_c01.jpg scan_box=252,841,409,914 size=700x325
2026-12-03 14:35:32 UTC  CROP  P22 P22_c01.jpg scan_box=495,837,772,915 size=700x197
2026-12-03 14:35:33 UTC  CROP  P22 P22_c02.jpg scan_box=918,831,1160,1009 size=700x515
2026-12-03 14:35:33 UTC  CROP  P23 P23_c01.jpg scan_box=1543,832,1669,923 size=700x506
2026-12-03 14:35:33 UTC  CROP  P26 P26_c01.jpg scan_box=1084,1204,1149,1292 size=517x700
2026-12-03 14:35:33 UTC  CROP  P27 P27_c01.jpg scan_box=1021,1302,1149,1359 size=700x312
2026-12-03 14:35:33 UTC  CROP  P30 P30_c01.jpg scan_box=232,1455,554,1633 size=700x387
2026-12-03 14:35:33 UTC  CROP  P32 P32_c01.jpg scan_box=383,1836,559,1901 size=700x259
2026-12-03 14:35:33 UTC  CROP  P34 P34_c01.jpg scan_box=272,1921,599,1985 size=700x137
2026-12-03 14:35:34 UTC  CROP  P35 P35_c01.jpg scan_box=963,1922,1041,1978 size=700x503
2026-12-03 14:35:34 UTC  CROP  P37 P37_c01.jpg scan_box=867,1993,996,2063 size=700x380
2026-12-03 14:35:34 UTC  CROP  P38 P38_c01.jpg scan_box=990,1994,1173,2063 size=700x264
2026-12-03 14:36:33 UTC  CROP  P05 P05_c02.jpg scan_box=1241,149,1471,212 size=700x192
2026-12-03 14:36:33 UTC  CROP  P06 P06_c03.jpg scan_box=1049,197,1379,278 size=700x172
2026-12-03 14:36:33 UTC  CROP  P35 P35_c02.jpg scan_box=1001,1913,1112,1982 size=700x435
2026-12-03 14:37:17 UTC  READINGS  places=26 letters=51 seen_sha256=500fe6c41d7d9998038cc6c974f8df42e83da49b4e59d11c08a1df8f15cf4455
2026-12-03 14:39:34 UTC  CROP  X01 X01_c01.jpg scan_box=956,58,1136,130 size=700x280 on=G01
2026-12-03 14:42:25 UTC  APPLY  places=26 changed=12 page_sha256=6536fbd31db4c33902eed3e80ffe645c5179e0ebd4b03c96371e27df5db3cf0f answers_sha256=1be4cb6b9bb5f31db5bf2614d3e7f2cee825c7d9fb2d2d10af6bf1a201b0d82c unknown_commands=0
2026-12-03 14:42:25 UTC  DONE  all conditions hold
2026-12-03 14:49:43 UTC  DONE  all conditions hold
```
