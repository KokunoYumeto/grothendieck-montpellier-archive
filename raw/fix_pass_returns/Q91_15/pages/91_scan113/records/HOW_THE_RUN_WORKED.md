# How the run worked: Q91_15_91_113

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q91_15_91_113

Page: cote 91, scan 113. Written by tools/done.py from out/progress.log, 2026-12-02 09:45:58 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 25 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

25 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 10 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 4 |
| SKELETON | 8 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 19 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 16 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:26:32 UTC  PLACES  places=25 pictures=6 his=0 placed_by_map=32
2026-12-02 09:28:19 UTC  CROP  P01 P01_c01.jpg scan_box=883,80,1406,172 size=700x123
2026-12-02 09:28:20 UTC  CROP  P02 P02_c01.jpg scan_box=273,171,344,221 size=700x493
2026-12-02 09:28:20 UTC  CROP  P03 P03_c01.jpg scan_box=508,169,775,213 size=700x115
2026-12-02 09:28:20 UTC  CROP  P04 P04_c01.jpg scan_box=962,157,1354,255 size=700x175
2026-12-02 09:28:20 UTC  CROP  P06 P06_c01.jpg scan_box=459,199,1017,272 size=700x92
2026-12-02 09:28:20 UTC  CROP  P07 P07_c01.jpg scan_box=744,316,812,372 size=700x576
2026-12-02 09:28:21 UTC  CROP  P08 P08_c01.jpg scan_box=1493,255,1680,397 size=700x532 on=page.jpg
2026-12-02 09:28:21 UTC  CROP  P12 P12_c01.jpg scan_box=1040,576,1548,643 size=700x92
2026-12-02 09:28:21 UTC  CROP  P13 P13_c01.jpg scan_box=1217,750,1519,813 size=700x146
2026-12-02 09:28:21 UTC  CROP  P15 P15_c01.jpg scan_box=645,847,805,922 size=700x328
2026-12-02 09:28:21 UTC  CROP  P16 P16_c01.jpg scan_box=862,849,1068,919 size=700x238
2026-12-02 09:28:21 UTC  CROP  P17 P17_c01.jpg scan_box=910,914,1278,1009 size=700x181
2026-12-02 09:28:21 UTC  CROP  P18 P18_c01.jpg scan_box=799,1024,921,1086 size=700x356
2026-12-02 09:28:22 UTC  CROP  P20 P20_c01.jpg scan_box=1357,1021,1466,1081 size=700x385
2026-12-02 09:28:22 UTC  CROP  P21 P21_c01.jpg scan_box=442,1079,1089,1156 size=700x83
2026-12-02 09:28:22 UTC  CROP  P22 P22_c01.jpg scan_box=351,1199,503,1264 size=700x299 on=G04
2026-12-02 09:28:22 UTC  CROP  P25 P25_c01.jpg scan_box=900,1334,1267,1406 size=700x137
2026-12-02 09:28:22 UTC  CROP  P26 P26_c01.jpg scan_box=875,1396,1307,1458 size=700x100
2026-12-02 09:28:22 UTC  CROP  P27 P27_c01.jpg scan_box=511,1436,752,1567 size=700x380
2026-12-02 09:28:23 UTC  CROP  P28 P28_c01.jpg scan_box=875,1580,1021,1659 size=700x379
2026-12-02 09:28:23 UTC  CROP  P29 P29_c01.jpg scan_box=1087,1767,1164,1838 size=700x645
2026-12-02 09:28:23 UTC  CROP  P30 P30_c01.jpg scan_box=397,1855,962,1951 size=700x119 on=page.jpg
2026-12-02 09:28:23 UTC  CROP  P31 P31_c01.jpg scan_box=1327,1850,1498,1920 size=700x287
2026-12-02 09:28:23 UTC  CROP  P32 P32_c01.jpg scan_box=911,1988,1173,2096 size=700x289
2026-12-02 09:30:21 UTC  CROP  P05 P05_c01.jpg scan_box=1435,166,1552,230 size=700x383
2026-12-02 09:30:21 UTC  CROP  P26 P26_c02.jpg scan_box=1154,1400,1284,1461 size=700x328
2026-12-02 09:30:21 UTC  CROP  P32 P32_c02.jpg scan_box=670,2014,906,2086 size=700x214
2026-12-02 09:31:27 UTC  READINGS  places=25 letters=48 seen_sha256=bffb4d1e70fd715cce5a39f72e339196ab30e4d311f299485c4dbb005ee69d3b
2026-12-02 09:33:36 UTC  CROP  P04 P04_c02.jpg scan_box=1255,160,1410,222 size=700x280
2026-12-02 09:33:36 UTC  CROP  P21 P21_c02.jpg scan_box=442,1092,574,1160 size=700x361
2026-12-02 09:33:37 UTC  CROP  P27 P27_c02.jpg scan_box=367,1530,553,1597 size=700x252
2026-12-02 09:36:30 UTC  APPLY  places=25 changed=16 page_sha256=c1beb9b7ee5b06095f213c6a7390f5ed669559a5d9039805cc25d546c8d7bbd5 answers_sha256=f22d4e989832ddb54245c132f7649f62fb063cc68e1276c3c0832757a0739a9c unknown_commands=0
2026-12-02 09:36:30 UTC  DONE  all conditions hold
2026-12-02 09:45:58 UTC  DONE  all conditions hold
```
