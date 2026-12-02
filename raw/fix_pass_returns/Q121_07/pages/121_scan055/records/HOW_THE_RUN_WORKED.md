# How the run worked: Q121_07_121_055

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q121_07_121_055

Page: cote 121, scan 55. Written by tools/done.py from out/progress.log, 2026-12-02 09:07:26 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 26 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

26 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 10 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 3 |
| SENSE | 4 |
| SKELETON | 3 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 16 |
| low | 3 |
| medium | 7 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 16 |
| kept, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:24:22 UTC  PLACES  places=26 pictures=6 his=0 placed_by_map=30
2026-12-02 08:25:41 UTC  CROP  P02 P02_c01.jpg scan_box=696,158,835,236 size=700x393
2026-12-02 08:25:41 UTC  CROP  P05 P05_c01.jpg scan_box=570,278,652,366 size=652x700
2026-12-02 08:25:42 UTC  CROP  P07 P07_c01.jpg scan_box=1053,440,1163,508 size=700x433
2026-12-02 08:25:42 UTC  CROP  P08 P08_c01.jpg scan_box=1023,865,1494,944 size=700x117
2026-12-02 08:25:42 UTC  CROP  P09 P09_c01.jpg scan_box=288,941,642,998 size=700x113
2026-12-02 08:25:42 UTC  CROP  P10 P10_c01.jpg scan_box=911,938,1330,1004 size=700x110
2026-12-02 08:25:42 UTC  CROP  P11 P11_c01.jpg scan_box=1037,993,1273,1053 size=700x178
2026-12-02 08:25:42 UTC  CROP  P13 P13_c01.jpg scan_box=1371,1285,1548,1358 size=700x289
2026-12-02 08:25:42 UTC  CROP  P14 P14_c01.jpg scan_box=678,1343,770,1409 size=700x502
2026-12-02 08:25:42 UTC  CROP  P15 P15_c01.jpg scan_box=1436,1348,1653,1424 size=700x245
2026-12-02 08:25:43 UTC  CROP  P16 P16_c01.jpg scan_box=1216,1410,1371,1456 size=700x208
2026-12-02 08:25:43 UTC  CROP  P17 P17_c01.jpg scan_box=374,1487,447,1548 size=700x585
2026-12-02 08:25:43 UTC  CROP  P19 P19_c01.jpg scan_box=212,1612,606,1675 size=700x112
2026-12-02 08:25:43 UTC  CROP  P21 P21_c01.jpg scan_box=563,1788,988,1852 size=700x105
2026-12-02 08:25:43 UTC  CROP  P22 P22_c01.jpg scan_box=791,1956,1054,2020 size=700x170
2026-12-02 08:25:43 UTC  CROP  P22 P22_c02.jpg scan_box=1081,1958,1659,2033 size=700x91
2026-12-02 08:25:43 UTC  CROP  P22 P22_c03.jpg scan_box=1288,2050,1659,2139 size=700x168
2026-12-02 08:26:16 UTC  CROP  P23 P23_c01.jpg scan_box=283,2198,362,2261 size=700x558
2026-12-02 08:26:16 UTC  CROP  P24 P24_c01.jpg scan_box=362,2195,433,2262 size=700x661
2026-12-02 08:26:17 UTC  CROP  P25 P25_c01.jpg scan_box=868,2202,1182,2266 size=700x143
2026-12-02 08:26:17 UTC  CROP  P26 P26_c01.jpg scan_box=816,2233,1213,2280 size=700x83
2026-12-02 08:26:17 UTC  CROP  P27 P27_c01.jpg scan_box=896,2275,964,2313 size=700x391
2026-12-02 08:26:17 UTC  CROP  P28 P28_c01.jpg scan_box=957,2263,1312,2311 size=700x95
2026-12-02 08:26:17 UTC  CROP  P29 P29_c01.jpg scan_box=185,2297,495,2336 size=700x88
2026-12-02 08:26:17 UTC  CROP  P30 P30_c01.jpg scan_box=1183,2311,1294,2340 size=700x183
2026-12-02 08:26:17 UTC  CROP  P31 P31_c01.jpg scan_box=12,616,208,713 size=700x346 on=page.jpg
2026-12-02 08:27:34 UTC  READINGS  places=26 letters=51 seen_sha256=404bf6ac9340b15e8e1c9f68015a39859d1180354f04fee6a234360a7c22bfa0
2026-12-02 08:28:04 UTC  CROP  P03 P03_c01.jpg scan_box=786,173,1071,256 size=700x204
2026-12-02 08:28:04 UTC  CROP  P33 P33_c01.jpg scan_box=20,616,208,713 size=700x361 on=page.jpg
2026-12-02 08:28:04 UTC  CROP  P29 P29_c02.jpg scan_box=516,2301,1170,2341 size=700x43 on=G06
2026-12-02 08:29:58 UTC  CROP  X01 X01_c01.jpg scan_box=1044,244,1363,320 size=700x167 on=G01
2026-12-02 08:31:44 UTC  APPLY  places=26 changed=16 page_sha256=8417bf70b900f6f04b4ba4a414cf7b81d5817e2a34fc1455cbcc93f52580380c answers_sha256=51365a66e16b4adbe0f2f0d7407802b2cd1dcaaea5e0826148f90d5f8b64d6ce unknown_commands=0
2026-12-02 08:31:44 UTC  DONE  all conditions hold
2026-12-02 09:07:26 UTC  DONE  all conditions hold
```
