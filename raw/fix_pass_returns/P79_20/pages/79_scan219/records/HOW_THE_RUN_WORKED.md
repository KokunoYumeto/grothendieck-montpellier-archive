# How the run worked: P79_20_79_219

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_20_79_219

Page: cote 79, scan 219. Written by tools/done.py from out/progress.log, 2026-12-02 08:10:58 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 4 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 9 |
| low | 3 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| changed, without a close-up | 1 |
| kept, on a close-up | 9 |
| kept, without a close-up | 1 |

Changed without a close-up: X01 (none (G04 x0.86)).

## The log

```
2026-12-01 18:42:30 UTC  PLACES  places=18 pictures=6 his=0 placed_by_map=15
2026-12-01 18:43:25 UTC  CROP  P01 P01_c01.jpg scan_box=1075,122,1275,265 size=700x500
2026-12-01 18:43:25 UTC  CROP  P02 P02_c01.jpg scan_box=1030,446,1641,571 size=700x143
2026-12-01 18:43:26 UTC  CROP  P02 P02_c02.jpg scan_box=650,532,1320,621 size=700x93
2026-12-01 18:43:27 UTC  CROP  P02 P02_c03.jpg scan_box=1390,591,1638,713 size=700x344
2026-12-01 18:43:28 UTC  CROP  P02 P02_c04.jpg scan_box=936,694,1377,787 size=700x148
2026-12-01 18:43:29 UTC  CROP  P02 P02_c05.jpg scan_box=869,832,1576,933 size=700x100
2026-12-01 18:43:29 UTC  CROP  P03 P03_c01.jpg scan_box=505,1077,996,1175 size=700x140
2026-12-01 18:43:30 UTC  CROP  P03 P03_c02.jpg scan_box=1000,1054,1618,1163 size=700x123
2026-12-01 18:43:30 UTC  CROP  P04 P04_c01.jpg scan_box=482,1195,669,1293 size=700x367
2026-12-01 18:43:30 UTC  CROP  P05 P05_c01.jpg scan_box=1034,1174,1142,1242 size=700x441
2026-12-01 18:43:31 UTC  CROP  P06 P06_c01.jpg scan_box=626,1272,929,1352 size=700x185
2026-12-01 18:43:31 UTC  CROP  P07 P07_c01.jpg scan_box=537,1423,809,1547 size=700x319
2026-12-01 18:43:31 UTC  CROP  P07 P07_c02.jpg scan_box=899,1405,1211,1499 size=700x211
2026-12-01 18:43:32 UTC  CROP  P08 P08_c01.jpg scan_box=524,1546,710,1739 size=675x700
2026-12-01 18:43:32 UTC  CROP  P08 P08_c02.jpg scan_box=779,1542,988,1747 size=700x687
2026-12-01 18:43:33 UTC  CROP  P09 P09_c01.jpg scan_box=283,1705,541,1814 size=700x296
2026-12-01 18:43:34 UTC  CROP  P10 P10_c01.jpg scan_box=1391,1758,1508,1846 size=700x526
2026-12-01 18:43:34 UTC  CROP  P11 P11_c01.jpg scan_box=861,1840,1040,1931 size=700x356
2026-12-01 18:43:35 UTC  CROP  P13 P13_c01.jpg scan_box=544,1975,991,2109 size=700x210
2026-12-01 18:43:36 UTC  CROP  P15 P15_c01.jpg scan_box=734,2195,1058,2316 size=700x261
2026-12-01 18:43:37 UTC  CROP  P16 P16_c01.jpg scan_box=105,528,543,843 size=700x503 on=G02
2026-12-01 18:43:37 UTC  CROP  P17 P17_c01.jpg scan_box=65,847,570,1049 size=700x280 on=G02
2026-12-01 18:43:38 UTC  CROP  P18 P18_c01.jpg scan_box=1086,1531,1562,1733 size=700x297 on=G04
2026-12-01 18:43:38 UTC  CROP  P19 P19_c01.jpg scan_box=21,1782,260,1990 size=700x609
2026-12-02 08:06:13 UTC  READINGS  places=18 letters=36 seen_sha256=fc717eec6db57deb24d39ca515acaa9eeb61e22de72992194daa12c238b91249
2026-12-02 08:08:26 UTC  CROP  P02 P02_c06.jpg scan_box=947,482,1477,554 size=700x95
2026-12-02 08:10:58 UTC  APPLY  places=18 changed=9 page_sha256=34c23dc28ff55bf9e20e3ce28b1ff20d9896288dd7512b062cb98c67d6c7c62f answers_sha256=e2f3f6cb2450c6ba46b3d2e3380ca6205170d3b59065517906df7bf5d5e8529d unknown_commands=0
2026-12-02 08:10:58 UTC  DONE  all conditions hold
```
