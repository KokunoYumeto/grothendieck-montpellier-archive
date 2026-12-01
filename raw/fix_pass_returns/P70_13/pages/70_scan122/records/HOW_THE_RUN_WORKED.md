# How the run worked: P70_13_70_122

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P70_13_70_122

Page: cote 70, scan 122. Written by tools/done.py from out/progress.log, 2026-12-01 18:42:41 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 6 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 7 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 17 |
| low | 4 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 18:37:22 UTC  PLACES  places=23 pictures=5 his=0 placed_by_map=31
2026-12-01 18:38:26 UTC  CROP  P07 P07_c01.jpg scan_box=284,726,448,821 size=700x405
2026-12-01 18:38:26 UTC  CROP  P08 P08_c01.jpg scan_box=577,737,805,826 size=700x273
2026-12-01 18:38:27 UTC  CROP  P09 P09_c01.jpg scan_box=230,793,870,857 size=700x70
2026-12-01 18:38:27 UTC  CROP  P10 P10_c01.jpg scan_box=666,819,782,895 size=700x459
2026-12-01 18:38:28 UTC  CROP  P11 P11_c01.jpg scan_box=1472,792,1669,888 size=700x341
2026-12-01 18:38:28 UTC  CROP  P13 P13_c01.jpg scan_box=1459,905,1570,984 size=700x498
2026-12-01 18:38:29 UTC  CROP  P14 P14_c01.jpg scan_box=727,1013,977,1132 size=700x333
2026-12-01 18:38:29 UTC  CROP  P14 P14_c02.jpg scan_box=1059,1010,1373,1112 size=700x227
2026-12-01 18:38:29 UTC  CROP  P15 P15_c01.jpg scan_box=1340,1243,1457,1337 size=700x562
2026-12-01 18:38:30 UTC  CROP  P16 P16_c01.jpg scan_box=706,1665,1001,1777 size=700x266
2026-12-01 18:38:30 UTC  CROP  P17 P17_c01.jpg scan_box=1107,1682,1251,1757 size=700x365
2026-12-01 18:38:31 UTC  CROP  P20 P20_c01.jpg scan_box=416,1887,664,1966 size=700x223
2026-12-01 18:38:31 UTC  CROP  P22 P22_c01.jpg scan_box=962,1953,1145,2063 size=700x421
2026-12-01 18:38:31 UTC  CROP  P23 P23_c01.jpg scan_box=1333,1955,1553,2062 size=700x340
2026-12-01 18:38:32 UTC  CROP  P24 P24_c01.jpg scan_box=585,2068,858,2152 size=700x215
2026-12-01 18:38:32 UTC  CROP  P25 P25_c01.jpg scan_box=836,2060,1080,2130 size=700x201
2026-12-01 18:38:32 UTC  CROP  P26 P26_c01.jpg scan_box=626,2135,689,2188 size=700x589
2026-12-01 18:38:32 UTC  CROP  P27 P27_c01.jpg scan_box=637,2102,869,2179 size=700x232
2026-12-01 18:38:33 UTC  CROP  P29 P29_c01.jpg scan_box=352,2165,534,2232 size=700x258
2026-12-01 18:38:33 UTC  CROP  P30 P30_c01.jpg scan_box=873,2153,967,2226 size=700x544
2026-12-01 18:38:34 UTC  CROP  P31 P31_c01.jpg scan_box=245,2229,456,2308 size=700x262
2026-12-01 18:38:34 UTC  CROP  P31 P31_c02.jpg scan_box=1540,2180,1664,2249 size=700x390
2026-12-01 18:38:35 UTC  CROP  P32 P32_c01.jpg scan_box=333,2279,908,2349 size=700x85
2026-12-01 18:38:35 UTC  CROP  P33 P33_c01.jpg scan_box=20,1782,224,2008 size=632x700 on=G04
2026-12-01 18:38:35 UTC  CROP  P06 P06_c01.jpg scan_box=1377,619,1574,719 size=700x355 on=G02
2026-12-01 18:40:04 UTC  READINGS  places=23 letters=43 seen_sha256=58ae87cdb1cd7aaeaae69d9996996503a2f6cdc69c5ee71c303eb6f9af1c3356
2026-12-01 18:41:06 UTC  CROP  P22 P22_c02.jpg scan_box=883,1953,1333,2062 size=700x170
2026-12-01 18:42:41 UTC  APPLY  places=23 changed=13 page_sha256=0bd3a005f92049e108109852e53010c575aa8f0db7bd3ed71e413cd60df6152e answers_sha256=63e5a4031bffed4a3949516efa3988eea180eafccc050d452d457212415e2717 unknown_commands=0
2026-12-01 18:42:41 UTC  DONE  all conditions hold
```
