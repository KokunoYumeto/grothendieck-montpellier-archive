# How the run worked: Q23_11_23_079

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q23_11_23_079

Page: cote 23, scan 79. Written by tools/done.py from out/progress.log, 2026-12-02 09:33:58 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 28 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 29 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

28 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 9 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 15 |

| confidence | places |
|---|---|
| high | 20 |
| low | 5 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 18 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:49:48 UTC  PLACES  places=28 pictures=4 his=0 placed_by_map=35
2026-12-02 08:51:05 UTC  CROP  P01 P01_c01.jpg scan_box=510,230,610,293 size=700x441
2026-12-02 08:51:06 UTC  CROP  P02 P02_c01.jpg scan_box=1024,232,1100,293 size=700x562
2026-12-02 08:51:06 UTC  CROP  P03 P03_c01.jpg scan_box=1247,226,1332,289 size=700x519
2026-12-02 08:51:06 UTC  CROP  P04 P04_c01.jpg scan_box=1322,227,1506,293 size=700x251
2026-12-02 08:51:07 UTC  CROP  P05 P05_c01.jpg scan_box=410,304,600,359 size=700x203
2026-12-02 08:51:07 UTC  CROP  P06 P06_c01.jpg scan_box=734,307,861,364 size=700x314
2026-12-02 08:51:07 UTC  CROP  P07 P07_c01.jpg scan_box=929,306,1128,356 size=700x176
2026-12-02 08:51:08 UTC  CROP  P09 P09_c01.jpg scan_box=608,377,705,430 size=700x382
2026-12-02 08:51:08 UTC  CROP  P10 P10_c01.jpg scan_box=1440,375,1527,426 size=700x410
2026-12-02 08:51:09 UTC  CROP  P11 P11_c01.jpg scan_box=1508,351,1734,437 size=700x266
2026-12-02 08:51:09 UTC  CROP  P12 P12_c01.jpg scan_box=897,445,1024,494 size=700x270
2026-12-02 08:51:10 UTC  CROP  P13 P13_c01.jpg scan_box=1334,445,1392,490 size=700x543
2026-12-02 08:51:10 UTC  CROP  P14 P14_c01.jpg scan_box=1395,446,1449,490 size=700x570
2026-12-02 08:51:11 UTC  CROP  P15 P15_c01.jpg scan_box=564,507,653,566 size=700x464
2026-12-02 08:51:11 UTC  CROP  P16 P16_c01.jpg scan_box=963,511,1091,568 size=700x312
2026-12-02 08:51:11 UTC  CROP  P17 P17_c01.jpg scan_box=1395,496,1492,558 size=700x447
2026-12-02 08:51:40 UTC  CROP  P20 P20_c01.jpg scan_box=858,642,993,690 size=700x249
2026-12-02 08:51:40 UTC  CROP  P21 P21_c01.jpg scan_box=1407,639,1536,689 size=700x271
2026-12-02 08:51:41 UTC  CROP  P22 P22_c01.jpg scan_box=407,712,562,762 size=700x226
2026-12-02 08:51:41 UTC  CROP  P24 P24_c01.jpg scan_box=1319,707,1407,750 size=700x342
2026-12-02 08:51:41 UTC  CROP  P25 P25_c01.jpg scan_box=1096,733,1294,831 size=700x346
2026-12-02 08:51:42 UTC  CROP  P27 P27_c01.jpg scan_box=562,1077,645,1092 size=700x127
2026-12-02 08:51:43 UTC  CROP  P28 P28_c01.jpg scan_box=1322,842,1400,894 size=700x467
2026-12-02 08:51:43 UTC  CROP  P29 P29_c01.jpg scan_box=470,913,569,962 size=700x346
2026-12-02 08:51:44 UTC  CROP  P30 P30_c01.jpg scan_box=728,904,864,961 size=700x293
2026-12-02 08:51:44 UTC  CROP  P32 P32_c01.jpg scan_box=679,978,761,1029 size=700x435
2026-12-02 08:51:44 UTC  CROP  P35 P35_c01.jpg scan_box=1115,1107,1186,1160 size=700x523
2026-12-02 08:52:12 UTC  CROP  P26 P26_c01.jpg scan_box=403,844,451,896 size=646x700
2026-12-02 08:52:12 UTC  CROP  P27 P27_c02.jpg scan_box=573,820,651,895 size=700x673
2026-12-02 08:53:10 UTC  READINGS  places=28 letters=55 seen_sha256=fcc8147fdcf9b48f84036ef33c96d81cef2313ed444c50044c9472ecbff4e6a4
2026-12-02 08:55:13 UTC  CROP  P23 P23_c01.jpg scan_box=724,711,971,756 size=700x128
2026-12-02 08:56:32 UTC  APPLY  places=28 changed=10 page_sha256=5ef521ba8e87f06e2871057726ab30c5a74f9b5b753476829630ba6524cae10c answers_sha256=acb69ef46895178d1f76c485b7dea62243ab2bd3f37ded8e61fb7a868ddebf11 unknown_commands=0
2026-12-02 08:56:32 UTC  DONE  all conditions hold
2026-12-02 09:33:58 UTC  DONE  all conditions hold
```
