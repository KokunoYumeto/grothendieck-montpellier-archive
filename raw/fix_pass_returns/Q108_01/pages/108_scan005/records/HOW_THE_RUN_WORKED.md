# How the run worked: Q108_01_108_005

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q108_01_108_005

Page: cote 108, scan 5. Written by tools/done.py from out/progress.log, 2026-12-02 12:21:14 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 5 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 5 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 11 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| changed, without a close-up | 1 |
| kept, on a close-up | 6 |

Changed without a close-up: X01 (none (G05 x1.00)).

## The log

```
2026-12-02 11:57:10 UTC  PLACES  places=14 pictures=5 his=0 placed_by_map=17
2026-12-02 11:58:51 UTC  CROP  P01 P01_c01.jpg scan_box=194,130,282,221 size=677x700
2026-12-02 11:58:51 UTC  CROP  P02 P02_c01.jpg scan_box=489,412,858,562 size=700x285
2026-12-02 11:58:52 UTC  CROP  P02 P02_c02.jpg scan_box=963,399,1331,527 size=700x243
2026-12-02 11:58:52 UTC  CROP  P03 P03_c01.jpg scan_box=1406,744,1544,843 size=700x502
2026-12-02 11:58:53 UTC  CROP  P04 P04_c01.jpg scan_box=308,892,639,1059 size=700x353
2026-12-02 11:58:53 UTC  CROP  P07 P07_c01.jpg scan_box=1025,1230,1306,1336 size=700x264
2026-12-02 11:58:54 UTC  CROP  P09 P09_c01.jpg scan_box=281,1366,531,1463 size=700x272
2026-12-02 11:58:54 UTC  CROP  P10 P10_c01.jpg scan_box=448,1350,602,1465 size=700x523
2026-12-02 11:58:55 UTC  CROP  P11 P11_c01.jpg scan_box=901,1313,1186,1415 size=700x251
2026-12-02 11:58:55 UTC  CROP  P12 P12_c01.jpg scan_box=298,1434,568,1598 size=700x425
2026-12-02 11:58:56 UTC  CROP  P14 P14_c01.jpg scan_box=394,1623,550,1704 size=700x363
2026-12-02 11:58:56 UTC  CROP  P15 P15_c01.jpg scan_box=710,1556,1032,1667 size=700x241
2026-12-02 11:58:57 UTC  CROP  P15 P15_c02.jpg scan_box=1042,1553,1362,1647 size=700x206
2026-12-02 11:58:57 UTC  CROP  P16 P16_c01.jpg scan_box=720,1773,1187,1879 size=700x159
2026-12-02 11:58:58 UTC  CROP  P17 P17_c01.jpg scan_box=198,1928,499,2033 size=700x244
2026-12-02 12:00:26 UTC  READINGS  places=14 letters=28 seen_sha256=47e1938a0d661dd54d4b4e5ac03f143df6a75ddfdce8871961099975c4c2c240
2026-12-02 12:02:02 UTC  CROP  P02 P02_c03.jpg scan_box=1233,402,1325,528 size=511x700
2026-12-02 12:02:03 UTC  CROP  P05 P05_c01.jpg scan_box=707,1158,855,1252 size=700x445
2026-12-02 12:02:03 UTC  CROP  P07 P07_c02.jpg scan_box=1145,1230,1305,1324 size=700x411
2026-12-02 12:02:04 UTC  CROP  P11 P11_c02.jpg scan_box=1009,1303,1199,1401 size=700x361
2026-12-02 12:02:04 UTC  CROP  P12 P12_c02.jpg scan_box=433,1434,553,1558 size=677x700
2026-12-02 12:04:54 UTC  CROP  X02 X02_c01.jpg scan_box=1026,1772,1198,1889 size=700x476 on=G05
2026-12-02 12:06:13 UTC  APPLY  places=14 changed=10 page_sha256=2e52bc3223f1c508fef32930ac90ba151824881d47c23b9a5d08a66f4b4b75e9 answers_sha256=dc571ebcaaf6cbb3dfd710b2ff93c36b569f24c1a73d8bb8056c5cc8ef54afdb unknown_commands=0
2026-12-02 12:06:13 UTC  DONE  all conditions hold
2026-12-02 12:21:14 UTC  DONE  all conditions hold
```
