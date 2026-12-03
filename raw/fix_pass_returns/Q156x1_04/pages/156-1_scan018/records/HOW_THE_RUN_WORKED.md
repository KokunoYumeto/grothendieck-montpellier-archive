# How the run worked: Q156x1_04_156-1_018

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x1_04_156-1_018

Page: cote 156-1, scan 18. Written by tools/done.py from out/progress.log, 2026-12-03 15:06:38 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 5 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 4 |
| SKELETON | 6 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 16 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:02:08 UTC  PLACES  places=19 pictures=5 his=0 placed_by_map=19
2026-12-03 15:02:41 UTC  CROP  P01 P01_c01.jpg scan_box=176,64,433,172 size=700x294
2026-12-03 15:02:42 UTC  CROP  P02 P02_c01.jpg scan_box=648,60,746,115 size=700x393
2026-12-03 15:02:42 UTC  CROP  P03 P03_c01.jpg scan_box=732,48,810,115 size=700x601
2026-12-03 15:02:42 UTC  CROP  P04 P04_c01.jpg scan_box=801,50,994,113 size=700x228
2026-12-03 15:02:42 UTC  CROP  P05 P05_c01.jpg scan_box=1065,83,1367,163 size=700x185
2026-12-03 15:02:43 UTC  CROP  P06 P06_c01.jpg scan_box=1047,112,1474,202 size=700x148
2026-12-03 15:02:43 UTC  CROP  P07 P07_c01.jpg scan_box=874,355,1420,481 size=700x162
2026-12-03 15:02:43 UTC  CROP  P08 P08_c01.jpg scan_box=357,616,856,703 size=700x122
2026-12-03 15:02:43 UTC  CROP  P09 P09_c01.jpg scan_box=924,732,1041,814 size=700x491
2026-12-03 15:02:43 UTC  CROP  P10 P10_c01.jpg scan_box=1154,699,1463,790 size=700x206
2026-12-03 15:02:44 UTC  CROP  P11 P11_c01.jpg scan_box=1479,714,1579,785 size=700x497
2026-12-03 15:02:44 UTC  CROP  P12 P12_c01.jpg scan_box=935,845,1127,919 size=700x270
2026-12-03 15:02:44 UTC  CROP  P13 P13_c01.jpg scan_box=1298,1053,1637,1161 size=700x223
2026-12-03 15:02:44 UTC  CROP  P14 P14_c01.jpg scan_box=1045,1140,1137,1214 size=700x563
2026-12-03 15:02:45 UTC  CROP  P15 P15_c01.jpg scan_box=1165,1125,1623,1212 size=700x133
2026-12-03 15:02:45 UTC  CROP  P16 P16_c01.jpg scan_box=371,1628,562,1708 size=700x293
2026-12-03 15:02:45 UTC  CROP  P16 P16_c02.jpg scan_box=820,1505,1105,1595 size=700x221
2026-12-03 15:02:45 UTC  CROP  P17 P17_c01.jpg scan_box=712,2077,894,2171 size=700x362
2026-12-03 15:02:46 UTC  CROP  P18 P18_c01.jpg scan_box=279,2198,513,2270 size=700x215
2026-12-03 15:02:46 UTC  CROP  P19 P19_c01.jpg scan_box=573,2229,706,2322 size=700x489
2026-12-03 15:02:46 UTC  CROP  P19 P19_c02.jpg scan_box=1049,2217,1179,2309 size=700x495
2026-12-03 15:04:22 UTC  READINGS  places=19 letters=37 seen_sha256=5f4316a73f9bf9362a82a5ad9fe886fad7c2a6698a652083fd05ed3780dcde6d
2026-12-03 15:05:29 UTC  CROP  P19 P19_c03.jpg scan_box=721,2202,1019,2296 size=700x221
2026-12-03 15:06:38 UTC  APPLY  places=19 changed=9 page_sha256=42aac91fd22eeee07ee2612c3f35c72947871f1c14fc5df3c3f74e48096982a0 answers_sha256=47ba1a2b6e06610684ec0eed26b21d8c731f8ed3e865ff3c0a01d3fe8777e356 unknown_commands=0
2026-12-03 15:06:38 UTC  DONE  all conditions hold
```
