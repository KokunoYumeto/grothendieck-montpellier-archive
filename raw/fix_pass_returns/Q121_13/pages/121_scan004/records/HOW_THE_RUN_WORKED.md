# How the run worked: Q121_13_121_004

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q121_13_121_004

Page: cote 121, scan 4. Written by tools/done.py from out/progress.log, 2026-12-02 12:15:54 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 8 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 11 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 14 |
| low | 5 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 8 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:55:01 UTC  PLACES  places=23 pictures=6 his=0 placed_by_map=32
2026-12-02 11:57:29 UTC  CROP  P01 P01_c01.jpg scan_box=132,12,415,84 size=700x178
2026-12-02 11:57:30 UTC  CROP  P03 P03_c01.jpg scan_box=147,102,310,192 size=700x387
2026-12-02 11:57:30 UTC  CROP  P04 P04_c01.jpg scan_box=225,174,331,253 size=700x522
2026-12-02 11:57:30 UTC  CROP  P05 P05_c01.jpg scan_box=751,194,912,257 size=700x274
2026-12-02 11:57:30 UTC  CROP  P06 P06_c01.jpg scan_box=236,250,337,331 size=700x561
2026-12-02 11:57:31 UTC  CROP  P07 P07_c01.jpg scan_box=173,330,239,397 size=690x700
2026-12-02 11:57:31 UTC  CROP  P08 P08_c01.jpg scan_box=261,418,477,497 size=700x256
2026-12-02 11:57:31 UTC  CROP  P10 P10_c01.jpg scan_box=200,641,719,711 size=700x94
2026-12-02 11:57:31 UTC  CROP  P12 P12_c01.jpg scan_box=1479,737,1656,815 size=700x308
2026-12-02 11:57:32 UTC  CROP  P16 P16_c01.jpg scan_box=1270,912,1404,992 size=700x418
2026-12-02 11:57:32 UTC  CROP  P17 P17_c01.jpg scan_box=312,1178,425,1255 size=700x477
2026-12-02 11:57:32 UTC  CROP  P18 P18_c01.jpg scan_box=268,1253,1087,1316 size=700x54
2026-12-02 11:57:32 UTC  CROP  P20 P20_c01.jpg scan_box=692,1292,822,1358 size=700x355
2026-12-02 11:57:33 UTC  CROP  P21 P21_c01.jpg scan_box=303,1373,954,1466 size=700x100
2026-12-02 11:57:33 UTC  CROP  P22 P22_c01.jpg scan_box=837,1471,1085,1528 size=700x161
2026-12-02 11:57:33 UTC  CROP  P23 P23_c01.jpg scan_box=1250,1443,1395,1525 size=700x396 on=G04
2026-12-02 11:57:33 UTC  CROP  P24 P24_c01.jpg scan_box=1288,1510,1497,1617 size=700x358
2026-12-02 11:57:34 UTC  CROP  P25 P25_c01.jpg scan_box=954,1598,1258,1700 size=700x235
2026-12-02 11:57:34 UTC  CROP  P27 P27_c01.jpg scan_box=1425,1638,1555,1709 size=700x382
2026-12-02 11:57:34 UTC  CROP  P29 P29_c01.jpg scan_box=352,1816,541,1902 size=700x319
2026-12-02 11:57:34 UTC  CROP  P31 P31_c01.jpg scan_box=485,1987,982,2092 size=700x148
2026-12-02 11:57:35 UTC  CROP  P33 P33_c01.jpg scan_box=19,555,224,955 size=359x700 on=page.jpg
2026-12-02 11:59:11 UTC  CROP  P02 P02_c01.jpg scan_box=404,63,692,141 size=700x190 on=G01
2026-12-02 11:59:11 UTC  CROP  P30 P30_c01.jpg scan_box=210,1928,442,2016 size=700x266 on=G06
2026-12-02 12:00:34 UTC  READINGS  places=23 letters=46 seen_sha256=ee87a59dd08329a2f05b538bebec38c9e11d6f481cfe0984f9ad5cd4a5e1aa1c
2026-12-02 12:03:53 UTC  CROP  X02 X02_c01.jpg scan_box=31,23,316,140 size=700x287 on=page.jpg
2026-12-02 12:05:35 UTC  APPLY  places=23 changed=15 page_sha256=ff3ab543f00f9a0038520154b1c89d6c60d60640e79857be67856447e9b61cab answers_sha256=9aaf68839df4c41f366f195f1639c6264844385f7256e2d5713235fc067435f2 unknown_commands=0
2026-12-02 12:05:36 UTC  DONE  all conditions hold
2026-12-02 12:15:54 UTC  DONE  all conditions hold
```
